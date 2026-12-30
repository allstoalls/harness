// The installed desktop backend runs in Electron's Node mode. Only this
// parent sees the authentication handshake. No UI or API keys travel in argv.
import {createRequire, registerHooks} from 'node:module'
import {pathToFileURL} from 'node:url'
import {createReadStream, createWriteStream, existsSync, mkdirSync, readFileSync, writeFileSync} from 'node:fs'
import {join, resolve} from 'node:path'
import {createHash} from 'node:crypto'

// This adapter runs in a separate parent process. The document never
// receives a callable for writing credentials or a copy of the handshake.
function welcomeChannel(backend) {
  return {
    async post(route, body) {
      if (route === '/read' && body === '') {
        const {loggedIn,hasApiKey,writable,themePreference,localePreference} = await backend.read()
        return {status:200,body:JSON.stringify({loggedIn,hasApiKey,writable,themePreference,localePreference})}
      }
      if (route === '/save') {
        const {ok} = await backend.save(body)
        return {status:200,body:JSON.stringify({ok:ok===true})}
      }
      return {status:404,body:''}
    }
  }
}

async function run(){
  if(process.versions.electron!=='44.7.0'||process.versions.node!=='24.21.0')
    throw Error('Expected Electron 44.7.0 in Node mode')
  const [source, library, resources, reply] = process.argv.slice(2)
  const metadata = join(resources,'desktop-host.json')
  const prepared = existsSync(metadata) ? JSON.parse(readFileSync(metadata)) : null
  const runtime = join(resources,prepared ? 'dsh' : 'app.asar/dsh')
  const host = join(runtime,'node_modules/@deepseek-ai/dsh-desktop-host')
  const base = pathToFileURL(join(host,'lib/index.js')).href
  const record = JSON.parse(readFileSync(join(source,'upstream.json')))
  const hash = bytes => createHash('sha256').update(bytes).digest('hex')
  const version = JSON.parse(readFileSync(join(host,'package.json'))).version
  if(version!==record.hostVersion)throw Error('Incompatible workspace Host protocol')
  if(prepared){
    if(prepared.commit!==record.commit || prepared.version!==version || !prepared.generated['lib/index.js'])
      throw Error('Incompatible desktop Host source')
    for(const [name,digest] of Object.entries(prepared.generated)){
      if(!/^(?:lib\/)?[\w.-]+$/.test(name) || hash(readFileSync(join(host,name)))!==digest)
        throw Error('Changed desktop Host module')
    }
  }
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
  const {PCC_CREDENTIAL_DOCUMENT, PCC_PARENT_SERVICE, ...environment} = process.env
  const welcome = PCC_PARENT_SERVICE === 'welcome'
  const bind = welcome && (await import(parent+'welcome-backend.js')).connectDesktopWelcome
  hooks.deregister()
  const {withDesktopSession, withParentService} = await import(pathToFileURL(join(library,'owned-session.mjs')))
  const {serveDocument} = await import(pathToFileURL(join(library,'document-channel.mjs')))
  const WebSocket = createRequire(base)('ws')
  const profile = join(process.env.DSH_HOME,'profiles/desktop')
  mkdirSync(join(process.env.DSH_HOME,'profiles'),{recursive:true,mode:0o700})
  mkdirSync(profile,{mode:0o700})
  createPluginProfile(profile)
  const patch=[{id:'workspace-controller',config:{documentsDirectory:join(process.env.DSH_HOME,'documents')}}]
  if(PCC_CREDENTIAL_DOCUMENT)
    patch.push({id:'credentials',config:{path:PCC_CREDENTIAL_DOCUMENT,watch:false}})
  writeFileSync(join(profile,'cordis.patch.yml'),JSON.stringify(patch)+'\n',{mode:0o600})
  const child = new DesktopHostProcess(process.execPath,runtime,profile,{
    primaryRuntime:join(resources,'runtime/primary-runtime'),
    environment:{...environment,DSH_CLIENT_VERSION:version}
  })
  const allow = (kind,path) => kind==='socket'? path==='/api/remote.mux':
    path.startsWith('/api/') && (!path.startsWith('/api/credentials/') || path==='/api/credentials/describe')
  const input=createReadStream(null,{fd:0,autoClose:false})
  const output=createWriteStream(null,{fd:Number(reply)})
  async function serve(session) {
    output.write(Buffer.from([80,67,67,1]))
    await serveDocument(session,input,output)
  }
  try{
    if (welcome) await withParentService(child,bind,backend=>serve(welcomeChannel(backend)))
    else await withDesktopSession(child,allow,serve,WebSocket)
  }finally{
    input.destroy()
    output.end()
  }
}
run().catch(()=>{process.exitCode=1})
