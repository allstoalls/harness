// The installed desktop backend runs in Electron's Node mode. Only this
// parent sees the authentication handshake. No UI or API keys travel in argv.
import {createRequire, registerHooks} from 'node:module'
import {pathToFileURL} from 'node:url'
import {createReadStream, createWriteStream, mkdirSync, readFileSync, writeFileSync} from 'node:fs'
import {join, resolve} from 'node:path'
import {createHash} from 'node:crypto'

async function run(){
  const [source, library, resources, reply] = process.argv.slice(2)
  const runtime = join(resources,'app.asar/dsh')
  const base = pathToFileURL(join(runtime,'node_modules/@deepseek-ai/dsh-desktop-host/lib/index.js')).href
  const record = JSON.parse(readFileSync(join(source,'upstream.json')))
  const hash = bytes => createHash('sha256').update(bytes).digest('hex')
  for(const [name,digest] of Object.entries(record.generated)){
    if(!/^[\w.-]+$/.test(name) || hash(readFileSync(join(source,name)))!==digest)
      throw Error('Unexpected desktop parent source')
  }
  const parent = pathToFileURL(resolve(source)+'/').href
  const hooks = registerHooks({resolve(name,context,next){
    if(context.parentURL?.startsWith(parent)&&!name.startsWith('node:')&&!name.startsWith('.')&&!name.startsWith('file:'))
      return next(name,{...context,parentURL:base})
    return next(name,context)
  }})
  const {DesktopHostProcess} = await import(parent+'host-process.js')
  const {createPluginProfile} = await import(parent+'project-manager.js')
  hooks.deregister()
  const {withDesktopSession} = await import(pathToFileURL(join(library,'owned-session.mjs')))
  const {serveDocument} = await import(pathToFileURL(join(library,'document-channel.mjs')))
  const WebSocket = createRequire(base)('ws')
  const version = JSON.parse(readFileSync(join(runtime,'node_modules/@deepseek-ai/dsh-desktop-host/package.json'))).version
  const profile = join(process.env.DSH_HOME,'profiles/desktop')
  mkdirSync(join(process.env.DSH_HOME,'profiles'),{recursive:true,mode:0o700})
  mkdirSync(profile,{mode:0o700})
  createPluginProfile(profile)
  const {PCC_CREDENTIAL_DOCUMENT, ...environment} = process.env
  if(PCC_CREDENTIAL_DOCUMENT){
    const patch=[{id:'credentials',config:{path:PCC_CREDENTIAL_DOCUMENT,watch:false}}]
    writeFileSync(join(profile,'cordis.patch.yml'),JSON.stringify(patch)+'\n',{mode:0o600})
  }
  const child = new DesktopHostProcess(process.execPath,runtime,profile,{
    primaryRuntime:join(resources,'runtime/primary-runtime'),
    environment:{...environment,DSH_CLIENT_VERSION:version}
  })
  const allow = (kind,path) => kind==='socket'? path==='/api/remote.mux':
    path.startsWith('/api/') && (!path.startsWith('/api/credentials/') || path==='/api/credentials/describe')
  const input=createReadStream(null,{fd:0,autoClose:false})
  const output=createWriteStream(null,{fd:Number(reply)})
  try{
    await withDesktopSession(child,allow,async session=>{
      output.write(Buffer.from([80,67,67,1]))
      await serveDocument(session,input,output)
    },WebSocket)
  }finally{
    input.destroy()
    output.end()
  }
}
run().catch(()=>{process.exitCode=1})
