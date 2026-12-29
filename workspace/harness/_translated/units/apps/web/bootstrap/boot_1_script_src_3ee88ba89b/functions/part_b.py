# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_boot_1_script_src_mjs_t2p_top_1____81b3883720 = False
def fn_boot_1_script_src_mjs_t2p_top_1____81b3883720(state) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_top_1____81b3883720"
    global _linked_fn_boot_1_script_src_mjs_t2p_top_1____81b3883720, unit_37e901b13eb8, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_top_1____81b3883720:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_top_1____81b3883720 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _Cell("window")
                        _stmt_stack[-1].append(value_1)
                        value_2 = _Cell(True)
                        _stmt_stack[-1].append(value_2)
                        value_3 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1, value_2)
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell("__ModuleLoader__")
                        _stmt_stack[-1].append(value_5)
                        value_6 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l1_135d58562b_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l1_135d58562b_6)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l1_135d58562b_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "load"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2_2f5406a576_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2_2f5406a576_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l1_135d58562b_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2_2f5406a576_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l3_4724bf89c3_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l3_4724bf89c3_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l3_4724bf89c3_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l1_135d58562b_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l2_2f5406a576_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_27 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_27)
                                    local_t2p_l4_683efe3e44_27 = value_27
                                    _roots.scopes[-1].append(local_t2p_l4_683efe3e44_27)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l4_683efe3e44_27
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell("id")
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = "@deepseek-ai/dsh-client-modules"
                                    value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_30, value_31, value_34)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l4_683efe3e44_27
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell("factory")
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell("factory")
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell("require=>{var module={exports:{}};var exports=module.exports;Object.defineProperty(exports,Symbol.toStringTag,{value:`Module`});const CLIENT_CHUNK_FILE=/^client\\.[A-Za-z0-9][A-Za-z0-9._-]*\\.js$/;const NO_ISOLATION=Object.freeze({script:false,style:false});const ISOLATION_FLAGS={script:Object.freeze({script:true,style:false}),style:Object.freeze({script:false,style:true}),scriptandstyle:Object.freeze({script:true,style:true})};function isClientIsolation(value){return typeof value===`string`&&Object.hasOwn(ISOLATION_FLAGS,value)}function parseClientIsolation(subject,field,value){if(value===void 0||value===null)return NO_ISOLATION;if(!isClientIsolation(value))throw new Error(`client-modules: ${subject} ${field} must be \"script\", \"style\", or \"scriptandstyle\", received ${JSON.stringify(value)}`);return ISOLATION_FLAGS[value]}function optionalStringArray(subject,field,value){if(value===void 0)return void 0;if(!Array.isArray(value)||value.some(item=>typeof item!==`string`))throw new Error(`client-modules: ${subject} ${field} must be a string array`);return value}function parseDshClient(pkgName,value){if(value===void 0)return void 0;if(typeof value!==`object`||value===null)throw new Error(`client-modules: ${pkgName} has a non-object dsh.client declaration`);const decl=value;if(typeof decl.platform!==`string`)throw new Error(`client-modules: ${pkgName} dsh.client.platform must be a string`);const inject=optionalStringArray(pkgName,`dsh.client.inject`,decl.inject);const external=optionalStringArray(pkgName,`dsh.client.external`,decl.external);if(decl.immediately!==void 0&&typeof decl.immediately!==`boolean`)throw new Error(`client-modules: ${pkgName} dsh.client.immediately must be a boolean`);return{platform:decl.platform,...inject!==void 0?{inject}:{},...external!==void 0?{external}:{},...decl.immediately!==void 0?{immediately:decl.immediately}:{}}}function exactPackageSpecifier(specifier){if(specifier.startsWith(`@`)){const parts=specifier.split(`/`);return parts.length===2&&parts.every(Boolean)?specifier:void 0}return specifier.length>0&&!specifier.includes(`/`)&&!specifier.includes(`:`)?specifier:void 0}function stripClientSuffix(spec){return spec.endsWith(`/client`)?spec.slice(0,-7):spec}function parseBootManifest(wire){if(typeof wire!==`object`||wire===null)throw new Error(`client-modules: window.__DSH_BOOT__ is missing or not an object`);const graph=wire;if(typeof graph.rev!==`string`)throw new Error(`client-modules: boot manifest rev must be a string`);const release=decodeRelease(graph.release);if(release===null)throw new Error(`client-modules: boot manifest release must carry a string version and an optional string commit`);if(!Array.isArray(graph.entries))throw new Error(`client-modules: boot manifest entries must be an array`);if(!Array.isArray(graph.batches))throw new Error(`client-modules: boot manifest batches must be an array`);const moduleFields=[];const plugins=[];const seenEntryIds=new Set;for(const value of graph.entries){if(typeof value!==`object`||value===null)throw new Error(`client-modules: boot manifest entry is not an object`);const row=value;const where=typeof row.id===`string`?`\"${row.id}\"`:JSON.stringify(row);if(typeof row.id!==`string`||typeof row.url!==`string`||typeof row.rev!==`string`)throw new Error(`client-modules: boot manifest entry ${where} must carry string id/url/rev`);if(seenEntryIds.has(row.id))throw new Error(`client-modules: duplicate graph entry \"${row.id}\"`);seenEntryIds.add(row.id);const subject=`boot manifest entry ${where}`;const inject=optionalStringArray(subject,`inject`,row.inject);const external=optionalStringArray(subject,`external`,row.external);if(row.immediately!==void 0&&typeof row.immediately!==`boolean`)throw new Error(`client-modules: boot manifest entry ${where} immediately must be a boolean`);const isolation=parseClientIsolation(subject,`isolation`,row.isolation);if(row.immediately===true&&isolation.script)throw new Error(`client-modules: boot manifest entry ${where} cannot isolate scripts of a stage-one row`);moduleFields.push({id:row.id,url:row.url,rev:row.rev,inject:inject===void 0?[]:[...inject],external:external===void 0?[]:[...external],isolation});if(row.config!==void 0&&(typeof row.config!==`object`||row.config===null||Array.isArray(row.config)))throw new Error(`client-modules: boot manifest entry ${where} config must be an object`);plugins.push({id:row.id,inject:inject===void 0?[]:[...inject],immediately:row.immediately===true,...row.config===void 0?{}:{config:row.config}})}const entryIds=new Set(moduleFields.map(row=>row.id));const scriptIsolated=new Set(moduleFields.filter(row=>row.isolation.script).map(row=>row.id));const initialUrls=new Map;const batchUrls=new Set;for(const value of graph.batches){if(typeof value!==`object`||value===null)throw new Error(`client-modules: boot manifest batch is not an object`);const batch=value;const phase=batch.phase;if(phase!==`bootstrap`&&phase!==`application`)throw new Error(`client-modules: boot manifest batch phase must be \"bootstrap\" or \"application\", received ${JSON.stringify(phase)}`);if(typeof batch.url!==`string`||typeof batch.rev!==`string`)throw new Error(`client-modules: boot manifest ${phase} batch must carry string url/rev`);if(batchUrls.has(batch.url))throw new Error(`client-modules: boot manifest carries duplicate batch URL ${JSON.stringify(batch.url)}`);batchUrls.add(batch.url);const entries=optionalStringArray(`boot manifest ${phase} batch`,`entries`,batch.entries);if(entries===void 0||entries.length===0)throw new Error(`client-modules: boot manifest ${phase} batch entries must be a non-empty string array`);for(const id of entries){if(!entryIds.has(id))throw new Error(`client-modules: boot manifest ${phase} batch names unknown entry \"${id}\"`);if(scriptIsolated.has(id))throw new Error(`client-modules: boot manifest ${phase} batch names script-isolated entry \"${id}\"`);if(initialUrls.has(id))throw new Error(`client-modules: boot manifest entry \"${id}\" belongs to more than one batch`);initialUrls.set(id,batch.url)}}const modules=moduleFields.map(row=>{if(row.isolation.script)return{...row,initialUrl:row.url};const initialUrl=initialUrls.get(row.id);if(initialUrl===void 0)throw new Error(`client-modules: boot manifest entry \"${row.id}\" belongs to no initial-load batch`);return{...row,initialUrl}});return{rev:graph.rev,...release===void 0?{}:{release},modules,plugins}}function decodeRelease(value){if(value===void 0)return void 0;const release=typeof value===`object`&&value!==null?value:void 0;const commit=release?.commit;if(release===void 0||typeof release.version!==`string`||commit!==void 0&&typeof commit!==`string`)return null;return{version:release.version,...commit===void 0?{}:{commit}}}function readRelease(wire){if(typeof wire!==`object`||wire===null)return void 0;return decodeRelease(wire.release)??void 0}const ISOLATED_REALM_PROVIDER_ROWS=[`@deepseek-ai/dsh-client-script-realm`,`@deepseek-ai/dsh-client-script-realm-iframe`];var PackageRealms=class{main;bindings;places=new Map;disposals=new Set;registry;closed=false;constructor(main,bindings){this.main=main;this.bindings=bindings}installRealmRegistry=registry=>{this.registry=registry;return()=>{if(this.registry===registry)this.registry=void 0}};registered(id){if(!this.closed&&!this.places.has(id))this.places.set(id,`main`)}async execute(row,url){if(this.closed)throw new Error(`client-modules: package Realms are disposed`);const{id}=row;let place=this.places.get(id);if(place===void 0){place=row.isolation.script?`iframe`:`main`;this.places.set(id,place)}if(place===`main`)return this.main.execute({url});await(await(place===`iframe`?this.open(id):place).ready).execute({url})}open(id){const controller=new AbortController;const{signal}=controller;const acquired=this.create({id,signal});const ready=acquired.then(async realm=>{signal.throwIfAborted();await realm.expose(this.bindings);signal.throwIfAborted();return realm});const close=()=>{controller.abort(new Error(`client-modules: package iframe closed`));const disposal=acquired.then(realm=>realm.dispose(),()=>{});this.disposals.add(disposal);disposal.then(()=>{this.disposals.delete(disposal)},error=>{console.error(`client-modules: could not dispose isolated Realm ${id}`,error)})};const frame={ready,close};this.places.set(id,frame);ready.catch(()=>{if(this.places.get(id)!==frame)return;this.places.set(id,`iframe`);close()});return frame}async create(options){const registry=this.registry;if(!registry)throw new Error(`client-modules: script isolation needs the ${ISOLATED_REALM_PROVIDER_ROWS.join(` and `)} entries, and the Realm registry is not active`);return await registry.create(`iframe`,options)}evict(id){const place=this.places.get(id);this.places.delete(id);if(typeof place===`object`)place.close()}async dispose(){this.closed=true;for(const id of this.places.keys())this.evict(id);const results=await Promise.allSettled(this.disposals);const failures=[];for(const result of results)if(result.status===`rejected`)failures.push(result.reason);if(failures.length)throw new AggregateError(failures,`client-modules: isolated Realm disposal failed`)}};function notifySubscribers(listeners,label){for(const listener of[...listeners])try{listener()}catch(error){console.error(`client-modules: ${label} subscriber failed`,error)}}function sameRelease(left,right){return left?.version===right?.version&&left?.commit===right?.commit}function describeRelease(release){return release===void 0?`none`:JSON.stringify(release)}var ReleaseChangeGate=class{page;change={getSnapshot:()=>this.snapshot,subscribe:listener=>{this.listeners.add(listener);return()=>{this.listeners.delete(listener)}}};snapshot;listeners=new Set;host;dismissed;constructor(page){this.page=page;this.host=page}get matches(){return sameRelease(this.host,this.page)}observe(release){const previous=this.host;this.host=release;if(this.matches||this.dismissed!==void 0&&sameRelease(release,this.dismissed.release)){if(this.snapshot!==void 0)this.publish(void 0)}else if(this.snapshot===void 0||!sameRelease(this.snapshot.host,release)){console.warn(`client-modules: Host release changed from ${describeRelease(previous)} to ${describeRelease(release)}; plugin updates pause until this page reloads`);this.publish({page:this.page,previous,host:release})}return this.matches}dismiss(){if(this.snapshot===void 0)return;this.dismissed={release:this.host};this.publish(void 0)}publish(snapshot){this.snapshot=snapshot;notifySubscribers(this.listeners,`release change`)}};async function tearDownEntryFiber(entry){const fiber=entry.fiber;if(fiber===void 0)return;const runtime=fiber.runtime;if(runtime!==null)entry.ctx.registry.delete(runtime.callback);while(fiber.inertia!==void 0)await fiber.inertia;delete entry.fiber}var SyncedConfigReference=class{#value;#listeners=new Set;constructor(value,attach){this.#value=value;attach({set:next=>{this.#value=next},notify:()=>{notifySubscribers(this.#listeners,`synced configuration`)}})}get=()=>this.#value;getSnapshot=()=>this.#value;subscribe=listener=>{this.#listeners.add(listener);return()=>{this.#listeners.delete(listener)}}};function sameJson(left,right){if(left===right)return true;if(typeof left!==`object`||typeof right!==`object`||left===null||right===null)return false;if(Array.isArray(left)!==Array.isArray(right))return false;const leftKeys=Object.keys(left);return leftKeys.length===Object.keys(right).length&&leftKeys.every(key=>Object.hasOwn(right,key)&&sameJson(Reflect.get(left,key),Reflect.get(right,key)))}function freeze(value){if(value!==null&&typeof value===`object`){for(const child of Object.values(value))freeze(child);Object.freeze(value)}return value}var SyncedConfigActivation=class{values;ports=new Map;refs=new Map;config;constructor(values){this.values=values;this.config=new Proxy({},{set:()=>false,defineProperty:()=>false,deleteProperty:()=>false,get:(_target,property)=>typeof property===`string`?this.ref(property):void 0,has:(_target,property)=>typeof property===`string`&&Object.hasOwn(this.values,property),ownKeys:()=>Object.keys(this.values),getOwnPropertyDescriptor:(_target,property)=>typeof property===`string`&&Object.hasOwn(this.values,property)?{configurable:true,enumerable:true,value:this.ref(property)}:void 0})}write(values){const previous=this.values;const changed=[...new Set([...Object.keys(previous),...Object.keys(values)])].filter(field=>!sameJson(previous[field],values[field]));if(changed.length===0)return;this.values=values;const ports=changed.flatMap(field=>{const port=this.ports.get(field);return port===void 0?[]:[{port,value:values[field]}]});for(const{port,value}of ports)port.set(value);for(const{port}of ports)port.notify()}ref(field){let ref=this.refs.get(field);if(ref===void 0){ref=new SyncedConfigReference(this.values[field],port=>{this.ports.set(field,port)});this.refs.set(field,ref)}return ref}};var SyncedConfigEntry=class{values;current;constructor(values){this.values=freeze(structuredClone(values))}get empty(){return Object.keys(this.values).length===0}get config(){return this.current?.config}activate(){this.current=new SyncedConfigActivation(this.values);return this.current.config}release(config){if(config===void 0||this.current?.config===config)this.current=void 0}update(values){this.values=freeze(structuredClone(values));this.current?.write(this.values)}};function failureText(error){return error instanceof Error&&error.name===`Error`?error.message:String(error)}const ACTIVE=2;const FAILED=3;function entryTargets(manifest){return JSON.stringify(manifest.modules.map(row=>[row.id,row.rev,row.inject,row.external]))}var ClientEntries=class{modules;index;state={getSnapshot:()=>this.snapshot,subscribe:listener=>{this.listeners.add(listener);return()=>{this.listeners.delete(listener)}}};snapshot={syncing:false,failures:[]};listeners=new Set;release;managed=new Map;synced=new Map;revisions=new Map;loader;queue=Promise.resolve();desired;generation=0;stopped=false;constructor(modules,index){this.modules=modules;this.index=index;this.desired=modules.manifest;this.release=new ReleaseChangeGate(modules.manifest.release)}get releaseChange(){return this.release.change}dismissRelease(){this.release.dismiss()}start(loader,manifest){if(this.loader!==void 0)throw new Error(`client-modules: entries already started`);this.loader=loader;this.desired=manifest;this.applyConfig(manifest);loader.ctx.on(`internal/config`,(fiber,next)=>{const config=next();if(fiber.entry===void 0||fiber.parent.fiber.entry===fiber.entry)return config;const id=fiber.entry.options.name;const synced=this.synced.get(id);if(synced===void 0)return config;if(fiber.runtime?.Config===void 0){if(synced.config!==void 0&&fiber.effectiveConfig===synced.config)return synced.config;const activation=synced.activate();fiber.ctx.effect(()=>()=>{synced.release(activation)},`client-modules: synced configuration activation`);return activation}if(synced.empty)return config;throw new Error(`client-modules: the Client face of ${id} exports a Config schema; synced configuration requires the Host schema alone`)},{prepend:true});loader.ctx.effect(()=>()=>{this.stopped=true;this.generation++;return this.queue},`client-modules: entry reconciliation`);return this.enqueue(async()=>{const create=async({id})=>{await this.create(loader,id).catch(error=>{loader.ctx.logger.error(error)})};if(manifest.modules.some(row=>row.isolation.script)){await Promise.all(manifest.plugins.filter(row=>ISOLATED_REALM_PROVIDER_ROWS.includes(row.id)).map(create));await loader.await()}await Promise.all(manifest.plugins.filter(row=>!this.managed.has(row.id)).map(create));await loader.await();for(const row of this.modules.manifest.modules)this.revisions.set(row.id,row.rev)})}sync(graph){if(!this.release.observe(readRelease(graph)))return Promise.resolve();const manifest=parseBootManifest(graph);if(entryTargets(manifest)!==entryTargets(this.desired))this.generation++;this.desired=manifest;if(this.loader!==void 0)this.applyConfig(manifest);const generation=this.generation;return this.enqueue(()=>this.reconcile(generation))}retry(){const generation=++this.generation;return this.enqueue(()=>this.reconcile(generation))}reload(id,rev){if(!this.release.matches)return Promise.resolve();this.desired={...this.desired,modules:this.desired.modules.map(row=>row.id===id?{...row,rev}:row)};return this.enqueue(async()=>{const desired=this.desired.modules.find(row=>row.id===id);if(this.stopped||desired===void 0)return;const entry=this.managed.get(id);if(entry===void 0){this.modules.invalidate(id,desired.rev);await this.reconcile(this.generation);return}if(this.revisions.get(id)===rev)return;this.publish({syncing:true,failures:this.snapshot.failures.filter(failure=>failure.id!==id)});await this.replace(entry,id,rev,this.generation);this.publish({syncing:false,failures:this.snapshot.failures})},id)}resolveConfigByPackage(packageName){return this.synced.get(packageName)?.config}releaseConfig(id){this.synced.get(id)?.release()}applyConfig(manifest){for(const row of manifest.plugins){const values=row.config??{};const synced=this.synced.get(row.id);if(synced===void 0)this.synced.set(row.id,new SyncedConfigEntry(values));else synced.update(values)}}publish(snapshot){this.snapshot=snapshot;notifySubscribers(this.listeners,`synchronization`)}enqueue(task,subject=`graph`){const run=this.queue.then(task);this.queue=run.then(()=>void 0,error=>{this.publish({syncing:false,failures:[...this.snapshot.failures.filter(failure=>failure.id!==subject),{id:subject,message:failureText(error)}]})});return run}current(generation){return!this.stopped&&generation===this.generation}async create(loader,id){const options={name:id};const entryId=loader.ensureId(options);try{await loader.create(options)}finally{this.managed.set(id,loader.resolve(entryId))}}async replace(entry,id,rev,generation){this.index.invalidateForReplacement(id,rev);await this.modules.prefetch(id);if(!this.current(generation))return;this.releaseConfig(id);await tearDownEntryFiber(entry);this.index.releaseReplaced(id);if(!this.current(generation))return;await this.modules.import(id,``,{});if(!this.current(generation))return;await entry.refresh();await entry.fiber?.await();if(entry.fiber===void 0)throw new Error(`client-modules: ${id} import failed (see console)`);this.revisions.set(id,rev)}async reconcile(generation){if(!this.current(generation))return;const loader=this.loader;if(loader===void 0)throw new Error(`client-modules: entries have not started`);const manifest=this.desired;this.publish({syncing:true,failures:[]});const failures=[];this.index.update(manifest,this.managed.keys());const wanted=new Set(manifest.plugins.map(row=>row.id));for(const[id,entry]of this.managed){if(wanted.has(id))continue;const fiber=entry.fiber;this.releaseConfig(id);loader.remove(entry.id);this.managed.delete(id);this.revisions.delete(id);while(fiber?.inertia!==void 0)await fiber.inertia}for(const row of manifest.modules){if(!this.current(generation))break;try{const entry=this.managed.get(row.id);if(entry===void 0){await this.modules.prefetch(row.id);if(!this.current(generation))break;await this.modules.import(row.id,``,{});if(!this.current(generation))break;await this.create(loader,row.id);this.revisions.set(row.id,row.rev)}else if(this.revisions.get(row.id)!==row.rev)await this.replace(entry,row.id,row.rev,generation);else if(entry.fiber===void 0)await this.replace(entry,row.id,row.rev,generation);else if(entry.fiber.state===FAILED)await entry.fiber.update(entry.options.config,true)}catch(error){failures.push({id:row.id,message:failureText(error)})}}await loader.await();for(const[id,entry]of this.managed){if(failures.some(failure=>failure.id===id))continue;if(entry.fiber?.state===ACTIVE)continue;try{if(entry.fiber===void 0)throw new Error(`client-modules: ${id} import failed (see console)`);await entry.fiber.await();failures.push({id,message:`client-modules: ${id} is waiting for activation`})}catch(error){failures.push({id,message:failureText(error)})}}this.index.prune([...loader.entries()].map(entry=>entry.options.name));if(this.current(generation))this.publish({syncing:false,failures})}};const loadPageBundle=url=>new Promise((resolve,reject)=>{const el=document.createElement(`script`);el.async=true;el.src=url;el.addEventListener(`load`,()=>{el.remove();resolve()},{once:true});el.addEventListener(`error`,()=>{el.remove();reject(new Error(`client-modules: bundle script ${url} failed to load`))},{once:true});document.head.append(el)});var MainScriptRealm=class{loadBundle;id=`main`;pending=new Set;closed=false;disposal;constructor(loadBundle=loadPageBundle){this.loadBundle=loadBundle}execute(script){if(this.closed)return Promise.reject(new Error(`client-modules: Main Realm is disposed`));const task=this.loadBundle(script.url);this.pending.add(task);task.then(()=>{this.pending.delete(task)},()=>{this.pending.delete(task)});return task}dispose(){if(this.disposal!==void 0)return this.disposal;this.closed=true;this.disposal=Promise.allSettled([...this.pending]).then(()=>{});return this.disposal}};function atRevision(url,rev){if(!/[?&]rev=[^&#]*/.test(url))throw new Error(`client-modules: bundle URL ${url} has no revision`);return url.replace(/([?&]rev=)[^&#]*/,`$1${encodeURIComponent(rev)}`)}function describeError(error){return error instanceof Error?error.message:String(error)}const MESSAGE_PREFIX=`client-modules: `;function describeAttempt(url,error){const message=describeError(error);const reason=message.startsWith(MESSAGE_PREFIX)?message.slice(16):message;return reason.includes(url)?reason:`${url}: ${reason}`}function describeAttempts(failures){const counts=new Map;for(const failure of failures)counts.set(failure,(counts.get(failure)??0)+1);return[...counts].map(([failure,count])=>count===1?failure:`${failure} (${count} attempts)`).join(`; `)}function chunkFileOf(specifier){const fileName=specifier.slice(2);return specifier.startsWith(`./`)&&CLIENT_CHUNK_FILE.test(fileName)?fileName:void 0}function chunkFilesOf(specifiers,subject){return specifiers.map(specifier=>{const fileName=chunkFileOf(specifier);if(fileName===void 0)throw new Error(`client-modules: invalid chunk dependency ${JSON.stringify(specifier)} of ${subject}`);return fileName})}async function settleAll(tasks){for(const result of await Promise.allSettled(tasks))if(result.status===`rejected`)throw result.reason}function chunkId(ownerId,fileName){return`${ownerId}/${fileName}`}function chunkUrl(row,fileName,rev){const url=atRevision(row.url,rev);const resourceStart=url.indexOf(`/??`);const revisionStart=url.indexOf(`&rev=`,resourceStart+3);if((resourceStart<0||revisionStart<0?void 0:url.slice(resourceStart+3,revisionStart))!==`${row.id}/client.js`)throw new Error(`client-modules: cannot resolve chunk ${JSON.stringify(fileName)} from bundle URL ${url}`);return`${url.slice(0,resourceStart)}/${row.id}/${fileName}?${url.slice(revisionStart+1)}`}var ClientModuleSystem=class{version=`client`;manifest;entries;loadCache=new Map;mainRealm;packageRealms;installRealmRegistry;replaced=new Map;moduleListeners=new Set;factories=new Map;provided=new Map;bootstrapIds=new Set;staticIds=new Set;pendingArrival=new Map;generations=new Map;reloadTargets=new Map;materializing=new Set;graphRows=new Map;resolveAsset;importErrors=new Map;failedBundleUrls=new Set;executedBundleUrls=new Set;constructor(options){this.manifest=options.manifest;this.mainRealm=new MainScriptRealm(options.loadBundle);this.packageRealms=new PackageRealms(this.mainRealm,{__ModuleLoader__:options.registrationTarget});this.installRealmRegistry=this.packageRealms.installRealmRegistry;this.entries=new ClientEntries(this,{update:(manifest,managed)=>{this.updateManifest(manifest,managed)},invalidateForReplacement:(id,rev)=>{if(this.bootstrapIds.has(id))throw new Error(`client-modules: replacing bootstrap module ${id} requires a page reload`);this.drop(id,rev,true)},releaseReplaced:id=>{if(this.replaced.delete(this.resolveModuleId(id)))this.publishModules()},prune:roots=>{this.prune(roots)}});this.resolveAsset=options.resolveAsset??(reference=>reference);for(const row of options.manifest.modules)this.graphRows.set(row.id,row);const bootstrapId=stripClientSuffix(options.bootstrapModule.id);this.bootstrapIds.add(bootstrapId);this.loadCache.set(bootstrapId,{id:bootstrapId,ownerId:bootstrapId,isolation:NO_ISOLATION,exports:options.bootstrapModule.exports,edges:new Set});const target=options.registrationTarget;if(target.mode!==`queue`)throw new Error(`client-modules: window.__ModuleLoader__.create called after module-system boot`);const pending=target.pendingQueue.splice(0);target.mode=`live`;target.load=registration=>{this.register(registration)};for(const registration of options.staticModules){this.staticIds.add(registration.id);if(registration.id===bootstrapId&&registration.chunk===void 0)continue;target.load(registration)}for(const registration of pending)target.load(registration)}subscribeModules(listener){this.moduleListeners.add(listener);return()=>{this.moduleListeners.delete(listener)}}*activeRecords(){for(const records of this.replaced.values())yield*records;yield*this.loadCache.values()}publishModules(){notifySubscribers(this.moduleListeners,`modules`)}async dispose(){const[main,packages]=await Promise.allSettled([this.mainRealm.dispose(),this.packageRealms.dispose(),...this.pendingArrival.values()]);for(const result of[main,packages])if(result.status===`rejected`)throw result.reason}resolveModuleId(specifier){if(this.staticIds.has(specifier)||this.factories.has(specifier)||this.loadCache.has(specifier)||this.provided.has(specifier))return specifier;const stripped=stripClientSuffix(specifier);if(this.provided.has(stripped))return specifier;return stripped}register(registration){const ownerId=registration.id;if(registration.chunk!==void 0&&!CLIENT_CHUNK_FILE.test(registration.chunk))throw new Error(`client-modules: invalid package-local chunk ${JSON.stringify(registration.chunk)}`);const id=registration.chunk===void 0?ownerId:chunkId(ownerId,registration.chunk);chunkFilesOf(registration.deps??[],`\"${id}\"`);const provider=this.provided.get(id)?.manifest.id;if(provider!==void 0)throw new Error(`client-modules: cannot register \"${id}\": \"${provider}\" already provides that id`);if(this.loadCache.has(id)||this.factories.has(id)){const registrationName=registration.chunk===void 0?registration.id:id;throw new Error(`client-modules: duplicate factory registration for \"${registrationName}\" (bundle executed twice without invalidate?)`)}if(registration.provides!==void 0)this.assertMayProvide(registration,Object.keys(registration.provides));const row=this.graphRows.get(ownerId);if(row!==void 0)this.packageRealms.registered(ownerId);const registered={manifest:registration,factory:registration.factory,isolation:this.staticIds.has(ownerId)||this.bootstrapIds.has(ownerId)?NO_ISOLATION:this.factories.get(ownerId)?.isolation??row?.isolation??NO_ISOLATION,rev:this.reloadTargets.get(ownerId)?.rev??row?.rev};this.factories.set(id,registered);if(registration.provides!==void 0)for(const[provided,factory]of Object.entries(registration.provides))this.provided.set(provided,{...registered,manifest:{id:ownerId,factory},factory})}assertMayProvide(registration,ids){const ownerId=registration.id;if(registration.chunk!==void 0||this.manifest.plugins.find(row=>row.id===ownerId)?.immediately!==true){const subject=registration.chunk===void 0?`\"${ownerId}\"`:`chunk ${registration.chunk} of \"${ownerId}\"`;throw new Error(`client-modules: ${subject} cannot provide module ids: only the entry registration of a package whose boot graph row is immediately may`)}for(const id of ids){const provider=this.provided.get(id)?.manifest.id;if(provider!==void 0)throw new Error(`client-modules: \"${ownerId}\" cannot provide \"${id}\": \"${provider}\" already provides it`);if(this.loadCache.has(id)||this.factories.has(id)||this.graphRows.has(id))throw new Error(`client-modules: \"${ownerId}\" cannot provide \"${id}\": that id already names a registered module or a boot graph row`)}}loadShared(url,row){let transport=this.pendingArrival.get(url);if(transport===void 0){transport=this.packageRealms.execute(row,url).then(()=>{this.executedBundleUrls.add(url)}).finally(()=>{this.pendingArrival.delete(url)});this.pendingArrival.set(url,transport)}return transport}arrivalRow(id){const row=this.graphRows.get(id);if(!row)throw new Error(`client-modules: package \"${id}\" was removed before its script could load`);return row}async arrive(row){await this.arriveScript(row);const deps=this.factories.get(row.id)?.manifest.deps;if(deps===void 0)return;const generation=this.generations.get(row.id)??0;await this.arriveChunks(row.id,chunkFilesOf(deps,`\"${row.id}\"`),generation);if((this.generations.get(row.id)??0)!==generation)await this.arrive(this.arrivalRow(row.id))}async arriveScript(row){const{id}=row;if(row.isolation.script&&this.staticIds.has(id))throw new Error(`client-modules: \"${id}\" is loaded by the page shell and cannot isolate its scripts`);if(this.loadCache.has(id)||this.factories.has(id))return;const reload=this.reloadTargets.get(id);const preferred=reload?.url??row.initialUrl;const fallback=reload===void 0&&row.url!==preferred?row.url:void 0;const failures=[];const attempt=async url=>{this.arrivalRow(id);try{await this.loadShared(url,row)}catch(error){failures.push(describeAttempt(url,error));return`transport-failed`}if(this.factories.has(id))return`registered`;failures.push(`${url}: loaded without registering \"${id}\" via __ModuleLoader__.load`);return`not-registered`};let outcome=`transport-failed`;if(this.failedBundleUrls.has(preferred))failures.push(`${preferred}: skipped after an earlier failure of this bundle`);else if(fallback!==void 0&&this.executedBundleUrls.has(preferred)){failures.push(`${preferred}: already executed without registering \"${id}\"`);outcome=`not-registered`;this.failedBundleUrls.add(preferred)}else{outcome=await attempt(preferred);if(outcome===`transport-failed`)outcome=await attempt(preferred);if(outcome!==`registered`&&fallback!==void 0)this.failedBundleUrls.add(preferred)}if(outcome!==`registered`&&fallback!==void 0)outcome=await attempt(fallback);if(outcome!==`registered`)throw new Error(`client-modules: could not load \"${id}\": ${describeAttempts(failures)}`);if(reload!==void 0&&this.reloadTargets.get(id)===reload)this.reloadTargets.delete(id)}async arriveGraphRow(row,open=[],visited=new Set){const cycleStart=open.indexOf(row.id);if(cycleStart!==-1)throw new Error(`client-modules: module arrival cycle ${[...open.slice(cycleStart),row.id].join(` -> `)} (the host must reject this graph before serving it)`);if(visited.has(row.id))return;visited.add(row.id);const next=[...open,row.id];for(const request of row.external){const id=this.resolveModuleId(request);if(this.loadCache.has(id)||this.factories.has(id)&&!this.graphRows.has(id))continue;const dependency=this.graphRows.get(id);if(dependency!==void 0)await this.arriveDependency(row.id,dependency,next,visited)}for(const packageName of row.inject){const dependency=this.graphRows.get(packageName);if(dependency!==void 0)await this.arriveDependency(row.id,dependency,[],visited)}await this.arrive(this.arrivalRow(row.id))}async arriveDependency(consumerId,dependency,open,visited){try{await this.arriveGraphRow(dependency,open,visited)}catch(error){throw new Error(`client-modules: \"${consumerId}\" not loaded because dependency \"${dependency.id}\" failed: ${describeError(error)}`,{cause:error})}}materialize(id){const existing=this.loadCache.get(id);if(existing!==void 0)return existing;const registered=this.factories.get(id)??this.provided.get(id);if(registered===void 0)throw new Error(`client-modules: no registered factory for \"${id}\"`);if(this.materializing.has(id))throw new Error(`client-modules: require cycle through \"${id}\" (factory-form CJS cannot deliver partial exports)`);this.materializing.add(id);let record;try{const edges=new Set;const exports=registered.factory(this.makeRequire(registered.manifest.id,edges,()=>{if(this.loadCache.get(id)?.edges===edges)this.publishModules()}));record={id,ownerId:registered.manifest.id,isolation:registered.isolation,exports,edges,...registered.manifest.meta===void 0?{}:{meta:registered.manifest.meta}};this.loadCache.set(id,record)}finally{this.materializing.delete(id)}this.publishModules();return record}makeRequire(ownerId,edges,onEdgesChanged){const resolve=spec=>{if(spec.startsWith(`./`))return this.requireChunk(ownerId,spec);const id=this.resolveModuleId(spec);const record=this.loadCache.get(id);if(record!==void 0)return record.exports;if(this.factories.has(id)||this.provided.has(id))return this.materialize(id).exports;throw new Error(`client-modules: require(\"${spec}\") missed the module table — not a materialized module, and no registered package factory (a build-time externals drift, or a dynamic dependency that did not arrive)`)};const recordEdge=spec=>{if(edges.has(spec))return;edges.add(spec);if(!spec.startsWith(`./`))onEdgesChanged()};const require=spec=>{const exports=resolve(spec);recordEdge(spec);return exports};require.asset=reference=>this.resolveAsset(reference);require.async=async(spec,options)=>{if(!spec.startsWith(`./`)){const exports=await this.import(spec);recordEdge(spec);return exports}const fileName=chunkFileOf(spec);if(fileName===void 0)throw new Error(`client-modules: invalid relative chunk request ${JSON.stringify(spec)}`);const preload=chunkFilesOf(options?.deps??[],`require.async(${JSON.stringify(spec)})`);const exports=await this.importChunk(ownerId,fileName,preload);recordEdge(spec);return exports};return require}async importChunk(ownerId,fileName,preload){const id=chunkId(ownerId,fileName);const existing=this.loadCache.get(id);if(existing!==void 0)return existing.exports;const generation=this.generations.get(ownerId)??0;const arrival=this.arriveChunk(ownerId,fileName,generation,new Set);const hints=preload.map(hinted=>this.arriveChunk(ownerId,hinted,generation,new Set).catch(()=>void 0));try{await arrival}finally{await Promise.all(hints)}if((this.generations.get(ownerId)??0)!==generation)return await this.importChunk(ownerId,fileName,preload);return this.materialize(id).exports}async arriveChunk(ownerId,fileName,generation,visited){if(visited.has(fileName))return;visited.add(fileName);const id=chunkId(ownerId,fileName);if(this.loadCache.has(id))return;if(!this.factories.has(id)){const row=this.graphRows.get(ownerId);if(row===void 0)throw new Error(`client-modules: chunk owner \"${ownerId}\" is not a boot graph entry`);const url=chunkUrl(row,fileName,this.factories.get(ownerId)?.rev??this.reloadTargets.get(ownerId)?.rev??row.rev);await this.loadShared(url,row);if((this.generations.get(ownerId)??0)!==generation){this.factories.delete(id);if(this.loadCache.delete(id))this.publishModules();return}if(!this.factories.has(id))throw new Error(`client-modules: bundle ${url} loaded without registering \"${id}\" via __ModuleLoader__.load`)}await settleAll(chunkFilesOf(this.factories.get(id)?.manifest.deps??[],`\"${id}\"`).map(async dependency=>{try{await this.arriveChunk(ownerId,dependency,generation,visited)}catch(error){throw new Error(`client-modules: \"${id}\" not loaded because dependency \"${chunkId(ownerId,dependency)}\" failed: ${describeError(error)}`,{cause:error})}}))}async arriveChunks(ownerId,fileNames,generation){const visited=new Set;await settleAll(fileNames.map(fileName=>this.arriveChunk(ownerId,fileName,generation,visited)))}requireChunk(ownerId,spec){const fileName=chunkFileOf(spec);if(fileName===void 0)throw new Error(`client-modules: invalid relative chunk request ${JSON.stringify(spec)}`);const id=chunkId(ownerId,fileName);const record=this.loadCache.get(id);if(record!==void 0)return record.exports;if(this.factories.has(id))return this.materialize(id).exports;throw new Error(`client-modules: \"${ownerId}\" required chunk ${fileName} before it was registered`)}async import(specifier){const id=this.resolveModuleId(specifier);const existing=this.loadCache.get(id);if(existing!==void 0)return existing.exports;const row=this.graphRows.get(id);if(row===void 0){if(this.factories.has(id)||this.provided.has(id))return this.materialize(id).exports;throw new Error(`client-modules: cannot resolve \"${specifier}\" — not a materialized module, and not a row in the boot graph (the runtime mirror of the bundle purity gate)`)}return this.recordingImportError(id,async()=>{await this.arriveGraphRow(row);return this.materialize(id).exports})}async prefetch(id){const normalized=this.resolveModuleId(id);if(this.loadCache.has(normalized))return;const row=this.graphRows.get(normalized);if(row===void 0&&this.factories.has(normalized))return;if(row===void 0)throw new Error(`client-modules: prefetch(\"${id}\") — not a graph entry`);await this.recordingImportError(normalized,()=>this.arriveGraphRow(row))}importError(id){return this.importErrors.get(stripClientSuffix(id))}async recordingImportError(id,operation){try{const result=await operation();this.importErrors.delete(id);return result}catch(error){if(this.graphRows.has(id))this.importErrors.set(id,error instanceof Error?error:new Error(describeError(error)));throw error}}updateManifest(manifest,managed){for(const id of this.bootstrapIds)if(this.manifest.modules.some(row=>row.id===id)&&!manifest.modules.some(row=>row.id===id))throw new Error(`client-modules: removing bootstrap module ${id} requires a page reload`);const owned=new Set(managed);for(const row of manifest.modules){this.graphRows.set(row.id,{...row,initialUrl:row.url});const cachedRevision=this.factories.get(row.id)?.rev??this.reloadTargets.get(row.id)?.rev;if(!owned.has(row.id)&&cachedRevision!==void 0&&cachedRevision!==row.rev)this.invalidate(row.id,row.rev)}this.manifest=manifest}prune(roots){const retained=new Set(this.bootstrapIds);const visit=specifier=>{const id=this.resolveModuleId(specifier);if(retained.has(id))return;retained.add(id);const provider=this.provided.get(id)?.manifest.id;if(provider!==void 0)visit(provider);const row=this.graphRows.get(id);const observed=[this.loadCache.get(id),...this.replaced.get(id)??[]].flatMap(record=>[...record?.edges??[]]);for(const request of[...row?.external??[],...row?.inject??[],...observed])visit(request)};for(const id of this.staticIds)visit(id);for(const row of this.manifest.modules)visit(row.id);for(const id of roots)visit(id);for(const id of this.graphRows.keys()){if(retained.has(id))continue;this.graphRows.delete(id);this.packageRealms.evict(id);this.invalidate(id)}}invalidate(id,rev){this.drop(id,rev,false)}drop(id,rev,retain){const normalized=this.resolveModuleId(id);if(this.bootstrapIds.has(normalized))throw new Error(`client-modules: replacing bootstrap module ${normalized} requires a page reload`);if(this.staticIds.has(normalized))return;this.importErrors.delete(normalized);this.generations.set(normalized,(this.generations.get(normalized)??0)+1);const row=this.graphRows.get(normalized);if(row!==void 0){const revision=rev??row.rev;this.reloadTargets.set(normalized,{url:atRevision(row.url,revision),rev:revision})}else this.reloadTargets.delete(normalized);for(const key of this.factories.keys())if(key===normalized||key.startsWith(`${normalized}/client.`))this.factories.delete(key);for(const[key,provided]of this.provided)if(provided.manifest.id===normalized)this.provided.delete(key);const removed=[];for(const[key,record]of this.loadCache)if(record.ownerId===normalized){this.loadCache.delete(key);removed.push(record)}if(retain){if(removed.length>0)this.replaced.set(normalized,[...this.replaced.get(normalized)??[],...removed]);return}if(this.replaced.delete(normalized)||removed.length>0)this.publishModules()}};function createClientModuleSystem(target,bootstrapModule,options){return new ClientModuleSystem({manifest:parseBootManifest(options.boot),staticModules:options.staticModules,registrationTarget:target,bootstrapModule,...options.loadBundle===void 0?{}:{loadBundle:options.loadBundle},...options.resolveAsset===void 0?{}:{resolveAsset:options.resolveAsset}})}const inject=[`loader`];function apply(ctx){const modules=ctx.loader.internal;if(modules?.version!==`client`)throw new Error(`client-modules: the Loader has no client module system`);ctx.reflect.provide(`modules`,modules);ctx.reflect.provide(`config`,{resolveConfigByPackage:packageName=>modules.entries.resolveConfigByPackage(packageName)})}exports.ClientModuleSystem=ClientModuleSystem;exports.apply=apply;exports.createClientModuleSystem=createClientModuleSystem;exports.exactPackageSpecifier=exactPackageSpecifier;exports.inject=inject;exports.parseBootManifest=parseBootManifest;exports.parseDshClient=parseDshClient;exports.stripClientSuffix=stripClientSuffix;exports.tearDownEntryFiber=tearDownEntryFiber;return module.exports}")
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(False)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(True)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    def value_46(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_call_76____8df463a5d4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_47 = capture0.get()
                                            value_48 = _storage._copy_e18b50ad06c684(value_47, True)
                                            value_49 = _Cell(value_48)
                                            return value_46(value_49)
                                        return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_call_76____8df463a5d4, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_call_76____8df463a5d4), (state, capture0,))
                                    value_50 = _roots.keep(value_46(value_45))
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_39, value_40, value_41, value_42, value_43, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_37, value_38, value_53)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_55 = local_t2p_l4_683efe3e44_27
                                value_56 = value_55
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _roots.keep(_Vector([value_57], 1))
                            local_t2p_l5_b0cb50bf84_58 = _roots.bind(_Cell(value_58))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_60 = _roots.keep(local_t2p_l5_b0cb50bf84_58)
                        value_61 = value_60
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = value_63
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_fn_1948____08dfd84743 = False
def fn_boot_1_script_src_mjs_t2p_fn_1948____08dfd84743(state, local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3, local_t2p_l113_2af19f2002_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_1948____08dfd84743"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_1948____08dfd84743, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_1948____08dfd84743:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_fn_1948____08dfd84743 = True
    with state._heap.frame(state, (local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3, local_t2p_l113_2af19f2002_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l113_2af19f2002_4.get()
                        local_t2p_l114_c1b047f1d0_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l114_c1b047f1d0_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "startsWith"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l115_7d3eede67d_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l114_c1b047f1d0_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l115_7d3eede67d_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l116_1b5eaeac14_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l116_1b5eaeac14_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l114_c1b047f1d0_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l115_7d3eede67d_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        try:
                            value_27 = "@"
                            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                            value_29 = _Cell(value_28)
                            value_30 = _Vector([value_29], 1)
                            local_t2p_l117_eddef7ff3e_30 = _roots.bind(_Cell(value_30))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_32 = _roots.keep(local_t2p_l117_eddef7ff3e_30)
                        value_33 = value_32
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = value_35
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_37)
                if value_38:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_39 = _Cell("parts")
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(False)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_39, value_40)
                            _stmt_stack[-1].append(value_41)
                            local_t2p_l118_0f6ac37989_41 = value_41
                            _roots.scopes[-1].append(local_t2p_l118_0f6ac37989_41)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l118_0f6ac37989_41
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            with _roots.heap.scope_context:
                                try:
                                    value_45 = local_t2p_l113_2af19f2002_4.get()
                                    local_t2p_l119_ee62bc8e3f_45 = value_45
                                    _roots.scopes[-1].append(local_t2p_l119_ee62bc8e3f_45)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l119_ee62bc8e3f_45
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = "split"
                                    value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_48, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    local_t2p_l120_83e9545801_52 = value_52
                                    _roots.scopes[-1].append(local_t2p_l120_83e9545801_52)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_54 = local_t2p_l119_ee62bc8e3f_45
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = local_t2p_l120_83e9545801_52
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_55, value_57)
                                    _stmt_stack[-1].append(value_58)
                                    local_t2p_l121_e79894b9e9_58 = value_58
                                    _roots.scopes[-1].append(local_t2p_l121_e79894b9e9_58)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_60 = local_t2p_l121_e79894b9e9_58
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = local_t2p_l119_ee62bc8e3f_45
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = local_t2p_l120_83e9545801_52
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                with _roots.heap.scope_context:
                                    try:
                                        value_66 = "/"
                                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                                        value_68 = _Cell(value_67)
                                        value_69 = _Vector([value_68], 1)
                                        local_t2p_l122_6062ad4e09_69 = _roots.bind(_Cell(value_69))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_71 = _roots.keep(local_t2p_l122_6062ad4e09_69)
                                    value_72 = value_71
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_61, value_63, value_65, value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = value_74
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_76)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_78 = local_t2p_l118_0f6ac37989_41
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell("length")
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_81, value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = 2.0
                                    value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_85,))
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_84, value_87)
                                    value_89 = value_88
                                    value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_89,))
                                    _stmt_stack[-1].append(value_90)
                                    local_t2p_l123_b768544202_90 = value_90
                                    _roots.scopes[-1].append(local_t2p_l123_b768544202_90)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_92 = local_t2p_l123_b768544202_90
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_93)
                                if value_94:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_96 = local_t2p_l118_0f6ac37989_41
                                            value_97 = _Cell(value_96)
                                            _stmt_stack[-1].append(value_97)
                                            value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97)
                                            _stmt_stack[-1].append(value_98)
                                            local_t2p_l124_90f030d837_98 = value_98
                                            _roots.scopes[-1].append(local_t2p_l124_90f030d837_98)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_100 = local_t2p_l124_90f030d837_98
                                            value_101 = _Cell(value_100)
                                            _stmt_stack[-1].append(value_101)
                                            value_102 = "every"
                                            value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
                                            _stmt_stack[-1].append(value_103)
                                            value_104 = _Cell(value_103)
                                            _stmt_stack[-1].append(value_104)
                                            value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_101, value_104)
                                            _stmt_stack[-1].append(value_105)
                                            local_t2p_l125_dfc203f750_105 = value_105
                                            _roots.scopes[-1].append(local_t2p_l125_dfc203f750_105)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_107 = local_t2p_l124_90f030d837_98
                                            value_108 = _Cell(value_107)
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = local_t2p_l125_dfc203f750_105
                                            value_110 = _Cell(value_109)
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_108, value_110)
                                            _stmt_stack[-1].append(value_111)
                                            local_t2p_l126_a538c967b7_111 = value_111
                                            _roots.scopes[-1].append(local_t2p_l126_a538c967b7_111)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_113 = local_t2p_l126_a538c967b7_111
                                        value_114 = _Cell(value_113)
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = local_t2p_l124_90f030d837_98
                                        value_116 = _Cell(value_115)
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = local_t2p_l125_dfc203f750_105
                                        value_118 = _Cell(value_117)
                                        _stmt_stack[-1].append(value_118)
                                        def value_119():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_120 = _Cell("Boolean")
                                                    _stmt_stack[-1].append(value_120)
                                                    value_121 = _Cell(True)
                                                    _stmt_stack[-1].append(value_121)
                                                    value_122 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_120, value_121)
                                                    _stmt_stack[-1].append(value_122)
                                                    value_123 = _Cell(value_122)
                                                    _stmt_stack[-1].append(value_123)
                                                    value_124 = _roots.keep(_Vector([value_123], 1))
                                                    local_t2p_l127_ca7e0756c7_124 = _roots.bind(_Cell(value_124))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_126 = _roots.keep(local_t2p_l127_ca7e0756c7_124)
                                                value_127 = value_126
                                            return value_127
                                        value_128 = _roots.keep(value_119())
                                        value_129 = _Cell(value_128)
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_114, value_116, value_118, value_129)
                                        _stmt_stack[-1].append(value_130)
                                        value_131 = value_130
                                    value_95 = value_131
                                else:
                                    value_132 = local_t2p_l123_b768544202_90
                                    value_95 = value_132
                                value_133 = _roots.keep(value_95)
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_134)
                            if value_135:
                                value_137 = local_t2p_l113_2af19f2002_4.get()
                                _stmt_stack[-1].append(value_137)
                                value_136 = value_137
                            else:
                                with _roots.heap.scope_context:
                                    try:
                                        value_138 = 0.0
                                        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_138,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = value_140
                                value_136 = value_141
                            _roots.operands[0].append(value_136)
                            return value_136
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_142 = local_t2p_l113_2af19f2002_4.get()
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell("length")
                        _stmt_stack[-1].append(value_144)
                        value_145 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_143, value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = 0.0
                        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_147,))
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell("Gt")
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_146, value_149, value_150)
                        value_152 = value_151
                        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_152,))
                        _stmt_stack[-1].append(value_153)
                        local_t2p_l128_3a025aedb1_153 = _roots.bind(_Cell(value_153))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        while True:
                            try:
                                value_155 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_155:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    value_156 = local_t2p_l128_3a025aedb1_153.get()
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_157)
                                    if value_158:
                                        def value_159():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_160 = local_t2p_l113_2af19f2002_4.get()
                                                        local_t2p_l129_56603719a4_160 = value_160
                                                        _roots.scopes[-1].append(local_t2p_l129_56603719a4_160)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_162 = local_t2p_l129_56603719a4_160
                                                        value_163 = _Cell(value_162)
                                                        _stmt_stack[-1].append(value_163)
                                                        value_164 = "includes"
                                                        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_164,))
                                                        _stmt_stack[-1].append(value_165)
                                                        value_166 = _Cell(value_165)
                                                        _stmt_stack[-1].append(value_166)
                                                        value_167 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_163, value_166)
                                                        _stmt_stack[-1].append(value_167)
                                                        local_t2p_l130_57da4bd172_167 = value_167
                                                        _roots.scopes[-1].append(local_t2p_l130_57da4bd172_167)
                                                    with _roots.heap.statement_context:
                                                        value_169 = local_t2p_l129_56603719a4_160
                                                        value_170 = _Cell(value_169)
                                                        _stmt_stack[-1].append(value_170)
                                                        value_171 = local_t2p_l130_57da4bd172_167
                                                        value_172 = _Cell(value_171)
                                                        _stmt_stack[-1].append(value_172)
                                                        value_173 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_170, value_172)
                                                        _stmt_stack[-1].append(value_173)
                                                        local_t2p_l131_8161343142_173 = value_173
                                                        _roots.scopes[-1].append(local_t2p_l131_8161343142_173)
                                                    value_175 = local_t2p_l131_8161343142_173
                                                    value_176 = _Cell(value_175)
                                                    _stmt_stack[-1].append(value_176)
                                                    value_177 = local_t2p_l129_56603719a4_160
                                                    value_178 = _Cell(value_177)
                                                    _stmt_stack[-1].append(value_178)
                                                    value_179 = local_t2p_l130_57da4bd172_167
                                                    value_180 = _Cell(value_179)
                                                    _stmt_stack[-1].append(value_180)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_181 = "/"
                                                            value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_181,))
                                                            value_183 = _Cell(value_182)
                                                            value_184 = _Vector([value_183], 1)
                                                            local_t2p_l132_5f21fb8a24_184 = _roots.bind(_Cell(value_184))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_186 = _roots.keep(local_t2p_l132_5f21fb8a24_184)
                                                        value_187 = value_186
                                                    value_188 = _Cell(value_187)
                                                    _stmt_stack[-1].append(value_188)
                                                    value_189 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_176, value_178, value_180, value_188)
                                                    _stmt_stack[-1].append(value_189)
                                                    value_190 = value_189
                                                value_191 = _Cell(value_190)
                                                _stmt_stack[-1].append(value_191)
                                                value_192 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_191)
                                                value_193 = not (value_192)
                                                value_194 = value_193
                                                value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_194,))
                                                _stmt_stack[-1].append(value_195)
                                                local_t2p_l128_3a025aedb1_153.value = value_195
                                        value_159()
                                    else:
                                        def value_196():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_196()
                                with _roots.heap.statement_context:
                                    value_197 = local_t2p_l128_3a025aedb1_153.get()
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell(value_197)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_198)
                                    if value_199:
                                        def value_200():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_201 = local_t2p_l113_2af19f2002_4.get()
                                                        local_t2p_l133_93c8fd8dd5_201 = value_201
                                                        _roots.scopes[-1].append(local_t2p_l133_93c8fd8dd5_201)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_203 = local_t2p_l133_93c8fd8dd5_201
                                                        value_204 = _Cell(value_203)
                                                        _stmt_stack[-1].append(value_204)
                                                        value_205 = "includes"
                                                        value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_205,))
                                                        _stmt_stack[-1].append(value_206)
                                                        value_207 = _Cell(value_206)
                                                        _stmt_stack[-1].append(value_207)
                                                        value_208 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_204, value_207)
                                                        _stmt_stack[-1].append(value_208)
                                                        local_t2p_l134_a802cd0be7_208 = value_208
                                                        _roots.scopes[-1].append(local_t2p_l134_a802cd0be7_208)
                                                    with _roots.heap.statement_context:
                                                        value_210 = local_t2p_l133_93c8fd8dd5_201
                                                        value_211 = _Cell(value_210)
                                                        _stmt_stack[-1].append(value_211)
                                                        value_212 = local_t2p_l134_a802cd0be7_208
                                                        value_213 = _Cell(value_212)
                                                        _stmt_stack[-1].append(value_213)
                                                        value_214 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_211, value_213)
                                                        _stmt_stack[-1].append(value_214)
                                                        local_t2p_l135_096085a258_214 = value_214
                                                        _roots.scopes[-1].append(local_t2p_l135_096085a258_214)
                                                    value_216 = local_t2p_l135_096085a258_214
                                                    value_217 = _Cell(value_216)
                                                    _stmt_stack[-1].append(value_217)
                                                    value_218 = local_t2p_l133_93c8fd8dd5_201
                                                    value_219 = _Cell(value_218)
                                                    _stmt_stack[-1].append(value_219)
                                                    value_220 = local_t2p_l134_a802cd0be7_208
                                                    value_221 = _Cell(value_220)
                                                    _stmt_stack[-1].append(value_221)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_222 = ":"
                                                            value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_222,))
                                                            value_224 = _Cell(value_223)
                                                            value_225 = _Vector([value_224], 1)
                                                            local_t2p_l136_ae846fa7aa_225 = _roots.bind(_Cell(value_225))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_227 = _roots.keep(local_t2p_l136_ae846fa7aa_225)
                                                        value_228 = value_227
                                                    value_229 = _Cell(value_228)
                                                    _stmt_stack[-1].append(value_229)
                                                    value_230 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_217, value_219, value_221, value_229)
                                                    _stmt_stack[-1].append(value_230)
                                                    value_231 = value_230
                                                value_232 = _Cell(value_231)
                                                _stmt_stack[-1].append(value_232)
                                                value_233 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_232)
                                                value_234 = not (value_233)
                                                value_235 = value_234
                                                value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_235,))
                                                _stmt_stack[-1].append(value_236)
                                                local_t2p_l128_3a025aedb1_153.value = value_236
                                        value_200()
                                    else:
                                        def value_237():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_237()
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                pass
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_238 = local_t2p_l128_3a025aedb1_153.get()
                    _stmt_stack[-1].append(value_238)
                    value_239 = value_238
                value_240 = _Cell(value_239)
                _stmt_stack[-1].append(value_240)
                value_241 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_240)
                if value_241:
                    value_243 = local_t2p_l113_2af19f2002_4.get()
                    _stmt_stack[-1].append(value_243)
                    value_242 = value_243
                else:
                    with _roots.heap.scope_context:
                        try:
                            value_244 = 0.0
                            value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_244,))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_246)
                        value_247 = value_246
                    value_242 = value_247
                _roots.operands[0].append(value_242)
                return value_242
            try:
                value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_248)
                return value_248
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_fn_9201____08ab66c999 = False
def fn_boot_1_script_src_mjs_t2p_fn_9201____08ab66c999(state, local_t2p_l416_80449e707c_0, local_t2p_l417_d86c330bbb_1, local_t2p_l418_86f5d81ddc_2, local_t2p_l419_2e543eb58d_3, local_t2p_l420_2323411c5e_4, local_t2p_l421_8683cd7679_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_9201____08ab66c999"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_9201____08ab66c999, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_9201____08ab66c999:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_9201____08ab66c999 = True
    with state._heap.frame(state, (local_t2p_l416_80449e707c_0, local_t2p_l417_d86c330bbb_1, local_t2p_l418_86f5d81ddc_2, local_t2p_l419_2e543eb58d_3, local_t2p_l420_2323411c5e_4, local_t2p_l421_8683cd7679_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_7 = _Vector([], 0)
                                local_t2p_l422_e0d8907585_7 = _roots.bind(_Cell(value_7))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_9 = _roots.keep(local_t2p_l422_e0d8907585_7)
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = local_t2p_l420_2323411c5e_4.get()
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSpreadInto_288096____98a90c0f8f(state, value_10, value_12)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = _roots.keep(local_t2p_l422_e0d8907585_7)
                            value_15 = value_14
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfStart_282171____ad3381fc82(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l423_fc274b76e1_19 = _roots.bind(_Cell(value_19))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l423_fc274b76e1_19.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(0.0)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_22, value_23)
                        local_t2p_l424_7b20a309d4_24 = value_24
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_26 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_28 = local_t2p_l424_7b20a309d4_24
                                            value_29 = value_28 >= 0.0
                                            value_30 = value_29
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_30:
                                            break
                                        try:
                                            def value_31():
                                                nonlocal local_t2p_l424_7b20a309d4_24
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_32 = local_t2p_l423_fc274b76e1_19.get()
                                                        _stmt_stack[-1].append(value_32)
                                                        value_33 = _Cell(value_32)
                                                        _stmt_stack[-1].append(value_33)
                                                        value_34 = local_t2p_l424_7b20a309d4_24
                                                        value_35 = _Cell(value_34)
                                                        _stmt_stack[-1].append(value_35)
                                                        value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_287012____0c06e1dc07(state, value_33, value_35)
                                                        _stmt_stack[-1].append(value_36)
                                                        local_t2p_l425_ecf64a3b95_36 = value_36
                                                        _roots.scopes[-1].append(local_t2p_l425_ecf64a3b95_36)
                                                    with _roots.heap.statement_context:
                                                        value_38 = None
                                                        try:
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_40 = local_t2p_l425_ecf64a3b95_36
                                                                    value_41 = _Cell(value_40)
                                                                    _stmt_stack[-1].append(value_41)
                                                                    value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_42)
                                                                    value_43 = _Cell(value_42)
                                                                    _stmt_stack[-1].append(value_43)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_44 = _Vector([], 0)
                                                                            local_t2p_l426_7af04a8f4d_44 = _roots.bind(_Cell(value_44))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_46 = _roots.keep(local_t2p_l426_7af04a8f4d_44)
                                                                        value_47 = value_46
                                                                    value_48 = _Cell(value_47)
                                                                    _stmt_stack[-1].append(value_48)
                                                                    value_49 = _Cell("listener")
                                                                    _stmt_stack[-1].append(value_49)
                                                                    value_50 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_50)
                                                                    value_51 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_41, value_43, value_48, value_49, value_50)
                                                                    _stmt_stack[-1].append(value_51)
                                                            except _Thrown as value_39:
                                                                if value_39.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l427_7597dba74e_51 = _roots.bind(_Cell(value_39.value))
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_53 = _Cell("console")
                                                                                    _stmt_stack[-1].append(value_53)
                                                                                    value_54 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_54)
                                                                                    value_55 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_53, value_54)
                                                                                    _stmt_stack[-1].append(value_55)
                                                                                    local_t2p_l428_bb839307d8_55 = value_55
                                                                                    _roots.scopes[-1].append(local_t2p_l428_bb839307d8_55)
                                                                                with _roots.heap.statement_context:
                                                                                    value_57 = local_t2p_l428_bb839307d8_55
                                                                                    value_58 = _Cell(value_57)
                                                                                    _stmt_stack[-1].append(value_58)
                                                                                    value_59 = "error"
                                                                                    value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                                                                                    _stmt_stack[-1].append(value_60)
                                                                                    value_61 = _Cell(value_60)
                                                                                    _stmt_stack[-1].append(value_61)
                                                                                    value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_58, value_61)
                                                                                    _stmt_stack[-1].append(value_62)
                                                                                    local_t2p_l429_566fb868c4_62 = value_62
                                                                                    _roots.scopes[-1].append(local_t2p_l429_566fb868c4_62)
                                                                                with _roots.heap.statement_context:
                                                                                    value_64 = local_t2p_l428_bb839307d8_55
                                                                                    value_65 = _Cell(value_64)
                                                                                    _stmt_stack[-1].append(value_65)
                                                                                    value_66 = local_t2p_l429_566fb868c4_62
                                                                                    value_67 = _Cell(value_66)
                                                                                    _stmt_stack[-1].append(value_67)
                                                                                    value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_65, value_67)
                                                                                    _stmt_stack[-1].append(value_68)
                                                                                    local_t2p_l430_688a88d892_68 = value_68
                                                                                    _roots.scopes[-1].append(local_t2p_l430_688a88d892_68)
                                                                                value_70 = local_t2p_l430_688a88d892_68
                                                                                value_71 = _Cell(value_70)
                                                                                _stmt_stack[-1].append(value_71)
                                                                                value_72 = local_t2p_l428_bb839307d8_55
                                                                                value_73 = _Cell(value_72)
                                                                                _stmt_stack[-1].append(value_73)
                                                                                value_74 = local_t2p_l429_566fb868c4_62
                                                                                value_75 = _Cell(value_74)
                                                                                _stmt_stack[-1].append(value_75)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_76 = "client-modules: "
                                                                                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                                                                        _stmt_stack[-1].append(value_77)
                                                                                        value_78 = _Cell(value_77)
                                                                                        _stmt_stack[-1].append(value_78)
                                                                                        value_79 = local_t2p_l421_8683cd7679_5.get()
                                                                                        _stmt_stack[-1].append(value_79)
                                                                                        value_80 = _Cell(value_79)
                                                                                        _stmt_stack[-1].append(value_80)
                                                                                        value_81 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_80)
                                                                                        _stmt_stack[-1].append(value_81)
                                                                                        value_82 = _Cell(value_81)
                                                                                        _stmt_stack[-1].append(value_82)
                                                                                        value_83 = " subscriber failed"
                                                                                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                                                                                        _stmt_stack[-1].append(value_84)
                                                                                        value_85 = _Cell(value_84)
                                                                                        _stmt_stack[-1].append(value_85)
                                                                                        value_86 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_82, value_85)
                                                                                        _stmt_stack[-1].append(value_86)
                                                                                        value_87 = _Cell(value_86)
                                                                                        _stmt_stack[-1].append(value_87)
                                                                                        value_88 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_78, value_87)
                                                                                        _stmt_stack[-1].append(value_88)
                                                                                        value_89 = _Cell(value_88)
                                                                                        _stmt_stack[-1].append(value_89)
                                                                                        value_90 = local_t2p_l427_7597dba74e_51.get()
                                                                                        _stmt_stack[-1].append(value_90)
                                                                                        value_91 = _Cell(value_90)
                                                                                        _stmt_stack[-1].append(value_91)
                                                                                        value_92 = _roots.keep(_Vector([value_89, value_91], 2))
                                                                                        local_t2p_l431_a3c7a6ae7b_92 = _roots.bind(_Cell(value_92))
                                                                                    value_94 = _roots.keep(local_t2p_l431_a3c7a6ae7b_92)
                                                                                    value_95 = value_94
                                                                                value_96 = _Cell(value_95)
                                                                                _stmt_stack[-1].append(value_96)
                                                                                value_97 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_71, value_73, value_75, value_96)
                                                                                _stmt_stack[-1].append(value_97)
                                                                                value_98 = value_97
                                                                else:
                                                                    raise
                                                        except BaseException as value_39:
                                                            value_38 = value_39
                                                        if not isinstance(value_38, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_38):
                                                                    pass
                                                            except BaseException as value_39:
                                                                value_38 = value_39
                                                        if value_38 is not None:
                                                            raise value_38
                                            value_31()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_99():
                                                nonlocal local_t2p_l424_7b20a309d4_24
                                                _stmt_stack.append([])
                                                try:
                                                    value_100 = local_t2p_l423_fc274b76e1_19.get()
                                                    _stmt_stack[-1].append(value_100)
                                                    value_101 = _Cell(value_100)
                                                    _stmt_stack[-1].append(value_101)
                                                    value_102 = local_t2p_l424_7b20a309d4_24
                                                    value_103 = value_102 + 1.0
                                                    value_104 = _Cell(value_103)
                                                    _stmt_stack[-1].append(value_104)
                                                    value_105 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_101, value_104)
                                                    local_t2p_l424_7b20a309d4_24 = value_105
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_99()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_27:
                                if value_27.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l432_a407c87dff_105 = _roots.bind(_Cell(value_27.value))
                                        with _roots.heap.statement_context:
                                            value_107 = None
                                            try:
                                                try:
                                                    def value_109():
                                                        nonlocal local_t2p_l424_7b20a309d4_24
                                                        with _roots.heap.statement_context:
                                                            value_110 = local_t2p_l423_fc274b76e1_19.get()
                                                            _stmt_stack[-1].append(value_110)
                                                            value_111 = _Cell(value_110)
                                                            _stmt_stack[-1].append(value_111)
                                                            value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_111)
                                                    value_109()
                                                except _Thrown as value_108:
                                                    if value_108.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l433_9754cc4ce1_112 = _roots.bind(_Cell(value_108.value))
                                                    else:
                                                        raise
                                            except BaseException as value_108:
                                                value_107 = value_108
                                            if not isinstance(value_107, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_107):
                                                        pass
                                                except BaseException as value_108:
                                                    value_107 = value_108
                                            if value_107 is not None:
                                                raise value_107
                                        _stmt_stack.append([])
                                        try:
                                            value_114 = local_t2p_l432_a407c87dff_105.get()
                                            _stmt_stack[-1].append(value_114)
                                            raise _Thrown("_exception_e18b50ad06c684", value_114, True)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                else:
                                    raise
                        except BaseException as value_27:
                            value_26 = value_27
                        if not isinstance(value_26, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_26):
                                    _stmt_stack.append([])
                                    try:
                                        value_115 = local_t2p_l423_fc274b76e1_19.get()
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = _Cell(value_115)
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_116)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_27:
                                value_26 = value_27
                        if value_26 is not None:
                            raise value_26
            _stmt_stack.append([])
            try:
                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_118)
                raise _Return(value_118)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_048a1a8f4b = False
def fn_boot_1_script_src_mjs_t2p_async_10590_10_048a1a8f4b(state, local_t2p_l486_cac44bebe9_0) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_10590_10_048a1a8f4b"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_048a1a8f4b, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_048a1a8f4b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_048a1a8f4b = True
    with state._heap.frame(state, (local_t2p_l486_cac44bebe9_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l486_cac44bebe9_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("fiber_10622")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("fiber")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, value_4, value_5, value_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l486_cac44bebe9_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("runtime_10671")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("runtime")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_9, value_10, value_11, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l486_cac44bebe9_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                def value_16():
                    def invoke(argument0):
                        return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_10590_10_1d7f8da2c7(state, _Cell(argument0))
                    def clone():
                        return value_16()
                    return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_10590_10_1d7f8da2c7, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_10590_10_1d7f8da2c7), (state, ))
                value_17 = _roots.keep(value_16())
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_fe732bb222 = False
def fn_boot_1_script_src_mjs_t2p_async_22277_22_fe732bb222(state, local_t2p_l798_4cfe301086_0) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_22277_22_fe732bb222"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_fe732bb222, unit_35b2ee1751ba, unit_37e901b13eb8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_fe732bb222:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_fe732bb222 = True
    with state._heap.frame(state, (local_t2p_l798_4cfe301086_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l798_4cfe301086_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_3)
                if value_4:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l798_4cfe301086_0.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        def value_7():
                            def invoke(argument0):
                                return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_22277_22_665341ff12(state, _Cell(argument0))
                            def clone():
                                return value_7()
                            return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_22277_22_665341ff12, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_22277_22_665341ff12), (state, ))
                        value_8 = _roots.keep(value_7())
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l798_4cfe301086_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        def value_13():
                            def invoke(argument0):
                                return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_22277_22_6eabe819cb(state, _Cell(argument0))
                            def clone():
                                return value_13()
                            return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_22277_22_6eabe819cb, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_22277_22_6eabe819cb), (state, ))
                        value_14 = _roots.keep(value_13())
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_8488_849_cd88b0698e = False
def fn_boot_1_script_src_mjs_t2p_async_8488_849_cd88b0698e(state, local_t2p_l1365_b7974e2deb_0, local_t2p_l1366_2ccc6e7158_1, local_t2p_l1367_ce48224e42_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_8488_849_cd88b0698e"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_8488_849_cd88b0698e, unit_37e901b13eb8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_8488_849_cd88b0698e:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_8488_849_cd88b0698e = True
    with state._heap.frame(state, (local_t2p_l1365_b7974e2deb_0, local_t2p_l1366_2ccc6e7158_1, local_t2p_l1367_ce48224e42_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1367_ce48224e42_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1367_ce48224e42_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("@t2:async:8495:8502:parameterInput")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1367_ce48224e42_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1365_b7974e2deb_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1366_2ccc6e7158_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_8488_849_78e864a229(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_8488_849_78e864a229, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_8488_849_78e864a229), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_method_8747____610b92e7c0 = False
def fn_boot_1_script_src_mjs_t2p_method_8747____610b92e7c0(state, local_t2p_l1374_66dc219c2c_0, local_t2p_l1375_ec670c2adc_1, local_t2p_l1376_1843ceeb01_2, local_t2p_l1377_36a11e78b3_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_method_8747____610b92e7c0"
    global _linked_fn_boot_1_script_src_mjs_t2p_method_8747____610b92e7c0, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_8747____610b92e7c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_method_8747____610b92e7c0 = True
    with state._heap.frame(state, (local_t2p_l1374_66dc219c2c_0, local_t2p_l1375_ec670c2adc_1, local_t2p_l1376_1843ceeb01_2, local_t2p_l1377_36a11e78b3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("place")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1378_074fdf6454_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1378_074fdf6454_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1378_074fdf6454_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l1376_1843ceeb01_2.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("places")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l1379_4a04cc4616_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l1379_4a04cc4616_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l1379_4a04cc4616_14
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = "get"
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1380_0cf11bbdad_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l1380_0cf11bbdad_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l1379_4a04cc4616_14
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l1380_0cf11bbdad_21
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l1381_01a430b33d_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l1381_01a430b33d_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = local_t2p_l1381_01a430b33d_27
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l1379_4a04cc4616_14
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l1380_0cf11bbdad_21
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    with _roots.heap.scope_context:
                        try:
                            value_35 = local_t2p_l1377_36a11e78b3_3.get()
                            value_36 = _Cell(value_35)
                            value_37 = _Vector([value_36], 1)
                            local_t2p_l1382_39d7107cdb_37 = _roots.bind(_Cell(value_37))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = _roots.keep(local_t2p_l1382_39d7107cdb_37)
                        value_40 = value_39
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_30, value_32, value_34, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l1376_1843ceeb01_2.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell("places")
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                        _stmt_stack[-1].append(value_49)
                        local_t2p_l1383_af411e62a2_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l1383_af411e62a2_49)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l1383_af411e62a2_49
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = "delete"
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_52, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l1384_fdd4fd397e_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l1384_fdd4fd397e_56)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l1383_af411e62a2_49
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = local_t2p_l1384_fdd4fd397e_56
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_59, value_61)
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l1385_7ba36f6e3a_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l1385_7ba36f6e3a_62)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_64 = local_t2p_l1385_7ba36f6e3a_62
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l1383_af411e62a2_49
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = local_t2p_l1384_fdd4fd397e_56
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    with _roots.heap.scope_context:
                        try:
                            value_70 = local_t2p_l1377_36a11e78b3_3.get()
                            value_71 = _Cell(value_70)
                            value_72 = _Vector([value_71], 1)
                            local_t2p_l1386_3afbee3b07_72 = _roots.bind(_Cell(value_72))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_74 = _roots.keep(local_t2p_l1386_3afbee3b07_72)
                        value_75 = value_74
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_65, value_67, value_69, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l1378_074fdf6454_7
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_82)
                value_84 = value_83
                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = "object"
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_86, value_89)
                value_91 = value_90
                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_91,))
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_93)
                if value_94:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_95 = local_t2p_l1378_074fdf6454_7
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96)
                                _stmt_stack[-1].append(value_97)
                                local_t2p_l1387_105cce1737_97 = value_97
                                _roots.scopes[-1].append(local_t2p_l1387_105cce1737_97)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_99 = local_t2p_l1387_105cce1737_97
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = "close"
                                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_100, value_103)
                                _stmt_stack[-1].append(value_104)
                                local_t2p_l1388_4c3a0f93fa_104 = value_104
                                _roots.scopes[-1].append(local_t2p_l1388_4c3a0f93fa_104)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_106 = local_t2p_l1387_105cce1737_97
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = local_t2p_l1388_4c3a0f93fa_104
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_107, value_109)
                                _stmt_stack[-1].append(value_110)
                                local_t2p_l1389_9c7da1fcaa_110 = value_110
                                _roots.scopes[-1].append(local_t2p_l1389_9c7da1fcaa_110)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_112 = local_t2p_l1389_9c7da1fcaa_110
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l1387_105cce1737_97
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = local_t2p_l1388_4c3a0f93fa_104
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            with _roots.heap.scope_context:
                                try:
                                    value_118 = _Vector([], 0)
                                    local_t2p_l1390_68d6b882e2_118 = _roots.bind(_Cell(value_118))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_120 = _roots.keep(local_t2p_l1390_68d6b882e2_118)
                                value_121 = value_120
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_113, value_115, value_117, value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = value_123
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_125)
                return value_125
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_8859_912_f976743efd = False
def fn_boot_1_script_src_mjs_t2p_async_8859_912_f976743efd(state, local_t2p_l1401_297f19986d_0, local_t2p_l1402_bacab908d2_1, local_t2p_l1403_a9d081a42f_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_8859_912_f976743efd"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_8859_912_f976743efd, unit_969820d42421, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_8859_912_f976743efd:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_8859_912_f976743efd = True
    with state._heap.frame(state, (local_t2p_l1401_297f19986d_0, local_t2p_l1402_bacab908d2_1, local_t2p_l1403_a9d081a42f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1403_a9d081a42f_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("AggregateError")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1403_a9d081a42f_2.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("failures_8997")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "client-modules: isolated Realm disposal failed"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _roots.keep(_Vector([value_14, value_17], 2))
                        local_t2p_l1404_188807efad_18 = _roots.bind(_Cell(value_18))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = _roots.keep(local_t2p_l1404_188807efad_18)
                    value_21 = value_20
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_9, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l1403_a9d081a42f_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l1401_297f19986d_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1402_bacab908d2_1.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                def value_32(capture0, capture1):
                    def invoke(argument2):
                        return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_8859_911_d8e1f8ebed(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_33 = capture0.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture1.get()
                        value_36 = _Cell(value_35)
                        return value_32(value_34, value_36)
                    return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_8859_911_d8e1f8ebed, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_8859_911_d8e1f8ebed), (state, capture0, capture1,))
                value_37 = _roots.keep(value_32(value_29, value_31))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_8859_888_4a07d8472e = False
def fn_boot_1_script_src_mjs_t2p_async_8859_888_4a07d8472e(state, local_t2p_l1475_3ec11760ae_0, local_t2p_l1476_18da7eec56_1, local_t2p_l1477_e6f7eae089_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_8859_888_4a07d8472e"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_8859_888_4a07d8472e, unit_969820d42421, unit_a1c2deaa9dde, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_8859_888_4a07d8472e:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_8859_888_4a07d8472e = True
    with state._heap.frame(state, (local_t2p_l1475_3ec11760ae_0, local_t2p_l1476_18da7eec56_1, local_t2p_l1477_e6f7eae089_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1477_e6f7eae089_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_5)
                if value_6:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l1477_e6f7eae089_2.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l1475_3ec11760ae_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l1476_18da7eec56_1.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        def value_13(capture0, capture1):
                            def invoke(argument2):
                                return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_8859_888_39364549d3(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_14 = capture0.get()
                                value_15 = _Cell(value_14)
                                value_16 = capture1.get()
                                value_17 = _Cell(value_16)
                                return value_13(value_15, value_17)
                            return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_8859_888_39364549d3, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_8859_888_39364549d3), (state, capture0, capture1,))
                        value_18 = _roots.keep(value_13(value_10, value_12))
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l1477_e6f7eae089_2.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l1475_3ec11760ae_0.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l1476_18da7eec56_1.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        def value_27(capture0, capture1):
                            def invoke(argument2):
                                return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_8859_895_649ae436dd(state, capture0, capture1, _Cell(argument2))
                            def clone():
                                value_28 = capture0.get()
                                value_29 = _Cell(value_28)
                                value_30 = capture1.get()
                                value_31 = _Cell(value_30)
                                return value_27(value_29, value_31)
                            return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_8859_895_649ae436dd, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_8859_895_649ae436dd), (state, capture0, capture1,))
                        value_32 = _roots.keep(value_27(value_24, value_26))
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_class_expressi_cd9b9eb804 = False
def fn_boot_1_script_src_mjs_t2p_class_expressi_cd9b9eb804(state, local_t2p_l1525_6ce5f32d6a_0):
    "Generated function: fn_boot_1_script_src_mjs_t2p_class_expressi_cd9b9eb804"
    global _linked_fn_boot_1_script_src_mjs_t2p_class_expressi_cd9b9eb804, unit_06e791b0c2d8, unit_2f7e39581062, unit_37e901b13eb8, unit_51fda80c043a, unit_757fa30fdc3a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eded15fa1b8d, unit_f3e69b8f1871, unit_f68633390839, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_class_expressi_cd9b9eb804:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_class_expressi_cd9b9eb804 = True
    with state._heap.frame(state, (local_t2p_l1525_6ce5f32d6a_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2 = _Cell("PackageRealms")
                        _stmt_stack[-1].append(value_2)
                        value_3 = _Cell(False)
                        _stmt_stack[-1].append(value_3)
                        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_2, value_3)
                        _stmt_stack[-1].append(value_4)
                        local_t2p_l1526_ae5860fdbb_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l1526_ae5860fdbb_4)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        local_t2p_l1527_b5c3df7bb0_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l1527_b5c3df7bb0_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = _Cell("PackageRealms")
                        _stmt_stack[-1].append(value_8)
                        value_9 = local_t2p_l1526_ae5860fdbb_4
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l1525_6ce5f32d6a_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        def value_13(capture0, capture1):
                            def invoke(argument2, argument3, argument4):
                                return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_construct_7067_91ff1623b0(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_14 = capture0.get()
                                value_15 = _Cell(value_14)
                                value_16 = capture1.get()
                                value_17 = _Cell(value_16)
                                return value_13(value_15, value_17)
                            return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_construct_7067_91ff1623b0, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_construct_7067_91ff1623b0), (state, capture0, capture1,))
                        value_18 = _roots.keep(value_13(value_10, value_12))
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1527_b5c3df7bb0_6
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811(state, value_8, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l1528_573427bb05_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l1528_573427bb05_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l1528_573427bb05_22
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("prototype")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l1529_2cdfe32e2a_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l1529_2cdfe32e2a_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l1529_2cdfe32e2a_27
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("registered")
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell("registered")
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(1.0)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l1526_ae5860fdbb_4
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l1525_6ce5f32d6a_0.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        def value_38(capture0, capture1):
                            def invoke(argument2, argument3):
                                return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_call_7324____ceac107766(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_39 = capture0.get()
                                value_40 = _Cell(value_39)
                                value_41 = capture1.get()
                                value_42 = _Cell(value_41)
                                return value_38(value_40, value_42)
                            return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_call_7324____ceac107766, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_call_7324____ceac107766), (state, capture0, capture1,))
                        value_43 = _roots.keep(value_38(value_35, value_37))
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_32, value_33, value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_30, value_31, value_46)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l1529_2cdfe32e2a_27
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell("execute")
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("execute")
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(2.0)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l1526_ae5860fdbb_4
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l1525_6ce5f32d6a_0.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        def value_57(capture0, capture1):
                            def invoke(argument2, argument3):
                                return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_method_7_063e96b733(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_58 = capture0.get()
                                value_59 = _Cell(value_58)
                                value_60 = capture1.get()
                                value_61 = _Cell(value_60)
                                return value_57(value_59, value_61)
                            return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_method_7_063e96b733, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_method_7_063e96b733), (state, capture0, capture1,))
                        value_62 = _roots.keep(value_57(value_54, value_56))
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_51, value_52, value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_49, value_50, value_65)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_67 = local_t2p_l1529_2cdfe32e2a_27
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell("open")
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell("open")
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(1.0)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l1526_ae5860fdbb_4
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l1525_6ce5f32d6a_0.get()
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        def value_76(capture0, capture1):
                            def invoke(argument2, argument3):
                                return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_call_7759____7a641e75fc(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_77 = capture0.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture1.get()
                                value_80 = _Cell(value_79)
                                return value_76(value_78, value_80)
                            return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_call_7759____7a641e75fc, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_call_7759____7a641e75fc), (state, capture0, capture1,))
                        value_81 = _roots.keep(value_76(value_73, value_75))
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_70, value_71, value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_68, value_69, value_84)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_86 = local_t2p_l1529_2cdfe32e2a_27
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell("create")
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell("create")
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(1.0)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l1526_ae5860fdbb_4
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = local_t2p_l1525_6ce5f32d6a_0.get()
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        def value_95(capture0, capture1):
                            def invoke(argument2, argument3):
                                return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_method_8_a9ac597efb(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_96 = capture0.get()
                                value_97 = _Cell(value_96)
                                value_98 = capture1.get()
                                value_99 = _Cell(value_98)
                                return value_95(value_97, value_99)
                            return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_method_8_a9ac597efb, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_method_8_a9ac597efb), (state, capture0, capture1,))
                        value_100 = _roots.keep(value_95(value_92, value_94))
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_89, value_90, value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_87, value_88, value_103)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_105 = local_t2p_l1529_2cdfe32e2a_27
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell("evict")
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell("evict")
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(1.0)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l1526_ae5860fdbb_4
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l1525_6ce5f32d6a_0.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        def value_114(capture0, capture1):
                            def invoke(argument2, argument3):
                                return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_call_8747____2ce0379ce2(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_115 = capture0.get()
                                value_116 = _Cell(value_115)
                                value_117 = capture1.get()
                                value_118 = _Cell(value_117)
                                return value_114(value_116, value_118)
                            return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_call_8747____2ce0379ce2, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_call_8747____2ce0379ce2), (state, capture0, capture1,))
                        value_119 = _roots.keep(value_114(value_111, value_113))
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSourceFunction_68759____8ca61ef335(state, value_108, value_109, value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_106, value_107, value_122)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_124 = local_t2p_l1529_2cdfe32e2a_27
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell("dispose")
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell("dispose")
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(0.0)
                        _stmt_stack[-1].append(value_128)
                        value_129 = local_t2p_l1526_ae5860fdbb_4
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = local_t2p_l1525_6ce5f32d6a_0.get()
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        def value_133(capture0, capture1):
                            def invoke(argument2, argument3):
                                return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_method_8_4217e8be30(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_134 = capture0.get()
                                value_135 = _Cell(value_134)
                                value_136 = capture1.get()
                                value_137 = _Cell(value_136)
                                return value_133(value_135, value_137)
                            return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_method_8_4217e8be30, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_method_8_4217e8be30), (state, capture0, capture1,))
                        value_138 = _roots.keep(value_133(value_130, value_132))
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAsyncFunction_72640____8b2df62c30(state, value_127, value_128, value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDefineMethod_36903____1b90d9c41b(state, value_125, value_126, value_141)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_143 = local_t2p_l1526_ae5860fdbb_4
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = local_t2p_l1528_573427bb05_22
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_144, value_146)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_148 = local_t2p_l1528_573427bb05_22
                    value_149 = value_148
                _roots.operands[0].append(value_149)
                return value_149
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_construct_1175_cd357fe780 = False
def fn_boot_1_script_src_mjs_t2p_construct_1175_cd357fe780(state, local_t2p_l2041_07167ea18e_0, local_t2p_l2042_9a17d679af_1, local_t2p_l2043_6d6c4dfcc7_2, local_t2p_l2044_452e0118f2_3, local_t2p_l2045_ad1b40c91f_4, local_t2p_l2046_ee3d8f2565_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_construct_1175_cd357fe780"
    global _linked_fn_boot_1_script_src_mjs_t2p_construct_1175_cd357fe780, unit_35b2ee1751ba, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_construct_1175_cd357fe780:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_construct_1175_cd357fe780 = True
    with state._heap.frame(state, (local_t2p_l2041_07167ea18e_0, local_t2p_l2042_9a17d679af_1, local_t2p_l2043_6d6c4dfcc7_2, local_t2p_l2044_452e0118f2_3, local_t2p_l2045_ad1b40c91f_4, local_t2p_l2046_ee3d8f2565_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2041_07167ea18e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2042_9a17d679af_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2043_6d6c4dfcc7_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2044_452e0118f2_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2045_ad1b40c91f_4.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(0.0)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l2046_ee3d8f2565_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_ctor_11756____23c85f346b(state, value_8, value_10, value_12, value_14, value_19, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_ctor_12946____e4bacc253a = False
def fn_boot_1_script_src_mjs_t2p_ctor_12946____e4bacc253a(state, local_t2p_l2124_0126ad29f4_0, local_t2p_l2125_8e365ce96a_1, local_t2p_l2126_883c1cfee5_2, local_t2p_l2127_9e69c2e225_3, local_t2p_l2128_b9cd7f34da_4, local_t2p_l2129_037c0c526d_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_ctor_12946____e4bacc253a"
    global _linked_fn_boot_1_script_src_mjs_t2p_ctor_12946____e4bacc253a, unit_232313f05355, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_boot_1_script_src_mjs_t2p_ctor_12946____e4bacc253a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_boot_1_script_src_mjs_t2p_ctor_12946____e4bacc253a = True
    with state._heap.frame(state, (local_t2p_l2124_0126ad29f4_0, local_t2p_l2125_8e365ce96a_1, local_t2p_l2126_883c1cfee5_2, local_t2p_l2127_9e69c2e225_3, local_t2p_l2128_b9cd7f34da_4, local_t2p_l2129_037c0c526d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2127_9e69c2e225_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("values")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_8, value_9, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2127_9e69c2e225_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("current")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDefineClassField_36711__b1f94213e7(state, value_14, value_15, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_19 = local_t2p_l2127_9e69c2e225_3.get()
                        local_t2p_l2130_58ab0aff0d_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2130_58ab0aff0d_19)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_21 = "values"
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                        local_t2p_l2131_81d0144348_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l2131_81d0144348_22)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_24 = local_t2p_l2125_8e365ce96a_1.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_30 = _Cell("structuredClone")
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(True)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_30, value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_36 = local_t2p_l2128_b9cd7f34da_4.get()
                                            value_37 = _Cell(value_36)
                                            value_38 = _Vector([value_37], 1)
                                            local_t2p_l2132_a3de062bdb_38 = _roots.bind(_Cell(value_38))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_40 = _roots.keep(local_t2p_l2132_a3de062bdb_38)
                                        value_41 = value_40
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell("structuredClone")
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(True)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_33, value_35, value_42, value_43, value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _roots.keep(_Vector([value_46], 1))
                                    local_t2p_l2133_a1f614e70a_47 = _roots.bind(_Cell(value_47))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_49 = _roots.keep(local_t2p_l2133_a1f614e70a_47)
                                value_50 = value_49
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell("freeze")
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(True)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_27, value_29, value_51, value_52, value_53)
                            _stmt_stack[-1].append(value_54)
                            local_t2p_l2134_d72e05915b_54 = value_54
                            _roots.scopes[-1].append(local_t2p_l2134_d72e05915b_54)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_56 = local_t2p_l2130_58ab0aff0d_19
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = local_t2p_l2131_81d0144348_22
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = local_t2p_l2134_d72e05915b_54
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(True)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_57, value_59, value_61, value_62)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_64 = local_t2p_l2134_d72e05915b_54
                        value_65 = value_64
                    value_66 = _roots.keep(value_65)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_67)
                return value_67
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_call_15155____22647a43f6 = False
def fn_boot_1_script_src_mjs_t2p_call_15155____22647a43f6(state, local_t2p_l2325_789cbcde28_0, local_t2p_l2326_9b686c294e_1, local_t2p_l2327_98267f3242_2, local_t2p_l2328_da0195a850_3, local_t2p_l2329_8e6d2ee034_4, local_t2p_l2330_255b5c6196_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_15155____22647a43f6"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_15155____22647a43f6, unit_75a536f41d06
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_15155____22647a43f6:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        _linked_fn_boot_1_script_src_mjs_t2p_call_15155____22647a43f6 = True
    with state._heap.frame(state, (local_t2p_l2325_789cbcde28_0, local_t2p_l2326_9b686c294e_1, local_t2p_l2327_98267f3242_2, local_t2p_l2328_da0195a850_3, local_t2p_l2329_8e6d2ee034_4, local_t2p_l2330_255b5c6196_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2325_789cbcde28_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2326_9b686c294e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2330_255b5c6196_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2327_98267f3242_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2328_da0195a850_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_fn_15155____fe66b207cd(state, value_8, value_10, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_fn_17506____8f7c8b78ad = False
def fn_boot_1_script_src_mjs_t2p_fn_17506____8f7c8b78ad(state, local_t2p_l3220_2dd9b2a8c0_0, local_t2p_l3221_3c150a60c9_1, local_t2p_l3222_cfa87a9e7e_2, local_t2p_l3223_9d685d90fa_3, local_t2p_l3224_f2e56703c3_4, local_t2p_l3225_46a14e70c9_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_17506____8f7c8b78ad"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_17506____8f7c8b78ad, unit_232313f05355, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_17506____8f7c8b78ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_fn_17506____8f7c8b78ad = True
    with state._heap.frame(state, (local_t2p_l3220_2dd9b2a8c0_0, local_t2p_l3221_3c150a60c9_1, local_t2p_l3222_cfa87a9e7e_2, local_t2p_l3223_9d685d90fa_3, local_t2p_l3224_f2e56703c3_4, local_t2p_l3225_46a14e70c9_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l3225_46a14e70c9_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("id")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3221_3c150a60c9_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_11, value_13)
                value_15 = not (value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_0a90aac55b = False
def fn_boot_1_script_src_mjs_t2p_async_17669_17_0a90aac55b(state, local_t2p_l3358_55690b623f_0, local_t2p_l3359_d84bfcad38_1, local_t2p_l3360_c1c6c3d2ea_2, local_t2p_l3361_8882c635ea_3, local_t2p_l3362_08d795fbff_4, local_t2p_l3363_e13e180e3d_5, local_t2p_l3364_5f23bf9acb_6, local_t2p_l3365_7063b1b2c3_7, local_t2p_l3366_581440afe5_8, local_t2p_l3367_be212fd8c5_9, local_t2p_l3368_dc984f49db_10, local_t2p_l3369_acfb73e2cc_11, local_t2p_l3370_96cb4c03b2_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17669_17_0a90aac55b"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_0a90aac55b, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_0a90aac55b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_0a90aac55b = True
    with state._heap.frame(state, (local_t2p_l3358_55690b623f_0, local_t2p_l3359_d84bfcad38_1, local_t2p_l3360_c1c6c3d2ea_2, local_t2p_l3361_8882c635ea_3, local_t2p_l3362_08d795fbff_4, local_t2p_l3363_e13e180e3d_5, local_t2p_l3364_5f23bf9acb_6, local_t2p_l3365_7063b1b2c3_7, local_t2p_l3366_581440afe5_8, local_t2p_l3367_be212fd8c5_9, local_t2p_l3368_dc984f49db_10, local_t2p_l3369_acfb73e2cc_11, local_t2p_l3370_96cb4c03b2_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3370_96cb4c03b2_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncEndFinally_20493__6d443c59dc(state, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_83f1ef0f01 = False
def fn_boot_1_script_src_mjs_t2p_async_17669_17_83f1ef0f01(state, local_t2p_l3461_0318d228cb_0, local_t2p_l3462_c8c926eca0_1, local_t2p_l3463_1e9ec76b6c_2, local_t2p_l3464_8349e618b6_3, local_t2p_l3465_85793c6c64_4, local_t2p_l3466_787f682176_5, local_t2p_l3467_f6af81faf5_6, local_t2p_l3468_40c44088df_7, local_t2p_l3469_9b2211ab75_8, local_t2p_l3470_fcc3c1e2c8_9, local_t2p_l3471_cc85743ba9_10, local_t2p_l3472_a9e5dc2c64_11, local_t2p_l3473_7292f3eb38_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17669_17_83f1ef0f01"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_83f1ef0f01, unit_a28d0c353178, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_83f1ef0f01:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_83f1ef0f01 = True
    with state._heap.frame(state, (local_t2p_l3461_0318d228cb_0, local_t2p_l3462_c8c926eca0_1, local_t2p_l3463_1e9ec76b6c_2, local_t2p_l3464_8349e618b6_3, local_t2p_l3465_85793c6c64_4, local_t2p_l3466_787f682176_5, local_t2p_l3467_f6af81faf5_6, local_t2p_l3468_40c44088df_7, local_t2p_l3469_9b2211ab75_8, local_t2p_l3470_fcc3c1e2c8_9, local_t2p_l3471_cc85743ba9_10, local_t2p_l3472_a9e5dc2c64_11, local_t2p_l3473_7292f3eb38_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3473_7292f3eb38_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("entryId_17717")
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3473_7292f3eb38_12.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_15, value_16, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l3473_7292f3eb38_12.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l3461_0318d228cb_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3462_c8c926eca0_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l3463_1e9ec76b6c_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l3464_8349e618b6_3.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l3465_85793c6c64_4.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l3466_787f682176_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l3467_f6af81faf5_6.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l3468_40c44088df_7.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l3469_9b2211ab75_8.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l3470_fcc3c1e2c8_9.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l3471_cc85743ba9_10.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l3472_a9e5dc2c64_11.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_17669_17_0545e6db5f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture1.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture2.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture3.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture4.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture5.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture6.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture7.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture8.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture9.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture10.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture11.get()
                        value_72 = _Cell(value_71)
                        return value_48(value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72)
                    return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_17669_17_0545e6db5f, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_17669_17_0545e6db5f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_73 = _roots.keep(value_48(value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47))
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_74)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_e10850c2db = False
def fn_boot_1_script_src_mjs_t2p_async_17669_17_e10850c2db(state, local_t2p_l3531_6901c8c4f6_0, local_t2p_l3532_2f2c2e7d45_1, local_t2p_l3533_c798d17733_2, local_t2p_l3534_16c797a44f_3, local_t2p_l3535_8cdb4e2d8a_4, local_t2p_l3536_e96ab14ec1_5, local_t2p_l3537_4de6216c0f_6, local_t2p_l3538_4638d073dd_7, local_t2p_l3539_4b049d8197_8, local_t2p_l3540_d838e5a9ca_9, local_t2p_l3541_d0822df176_10, local_t2p_l3542_fcfa1af462_11, local_t2p_l3543_ede67e72dd_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17669_17_e10850c2db"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_e10850c2db, unit_969820d42421, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_e10850c2db:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_e10850c2db = True
    with state._heap.frame(state, (local_t2p_l3531_6901c8c4f6_0, local_t2p_l3532_2f2c2e7d45_1, local_t2p_l3533_c798d17733_2, local_t2p_l3534_16c797a44f_3, local_t2p_l3535_8cdb4e2d8a_4, local_t2p_l3536_e96ab14ec1_5, local_t2p_l3537_4de6216c0f_6, local_t2p_l3538_4638d073dd_7, local_t2p_l3539_4b049d8197_8, local_t2p_l3540_d838e5a9ca_9, local_t2p_l3541_d0822df176_10, local_t2p_l3542_fcfa1af462_11, local_t2p_l3543_ede67e72dd_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3543_ede67e72dd_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("id_17683")
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3543_ede67e72dd_12.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_15, value_16, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l3543_ede67e72dd_12.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l3531_6901c8c4f6_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3532_2f2c2e7d45_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l3533_c798d17733_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l3534_16c797a44f_3.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l3535_8cdb4e2d8a_4.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l3536_e96ab14ec1_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l3537_4de6216c0f_6.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l3538_4638d073dd_7.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l3539_4b049d8197_8.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l3540_d838e5a9ca_9.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l3541_d0822df176_10.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l3542_fcfa1af462_11.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_17669_17_b51b9bd7b7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture1.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture2.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture3.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture4.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture5.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture6.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture7.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture8.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture9.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture10.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture11.get()
                        value_72 = _Cell(value_71)
                        return value_48(value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72)
                    return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_17669_17_b51b9bd7b7, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_17669_17_b51b9bd7b7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_73 = _roots.keep(value_48(value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47))
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_74)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_995ef83eea = False
def fn_boot_1_script_src_mjs_t2p_async_17843_18_995ef83eea(state, local_t2p_l3786_8e961de0fb_0, local_t2p_l3787_c7d69650d6_1, local_t2p_l3788_5e914b8f23_2, local_t2p_l3789_f969c2b7ad_3, local_t2p_l3790_1a03352664_4, local_t2p_l3791_6fcf2a2e7b_5, local_t2p_l3792_c3f9b5b158_6, local_t2p_l3793_cb784304fb_7, local_t2p_l3794_19e1c60935_8, local_t2p_l3795_7f03476849_9, local_t2p_l3796_51a91ac0ee_10, local_t2p_l3797_23bbb3c59a_11, local_t2p_l3798_be457ca50d_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17843_18_995ef83eea"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_995ef83eea, unit_37e901b13eb8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_995ef83eea:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_995ef83eea = True
    with state._heap.frame(state, (local_t2p_l3786_8e961de0fb_0, local_t2p_l3787_c7d69650d6_1, local_t2p_l3788_5e914b8f23_2, local_t2p_l3789_f969c2b7ad_3, local_t2p_l3790_1a03352664_4, local_t2p_l3791_6fcf2a2e7b_5, local_t2p_l3792_c3f9b5b158_6, local_t2p_l3793_cb784304fb_7, local_t2p_l3794_19e1c60935_8, local_t2p_l3795_7f03476849_9, local_t2p_l3796_51a91ac0ee_10, local_t2p_l3797_23bbb3c59a_11, local_t2p_l3798_be457ca50d_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3798_be457ca50d_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3798_be457ca50d_12.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3786_8e961de0fb_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3787_c7d69650d6_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l3788_5e914b8f23_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3789_f969c2b7ad_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l3790_1a03352664_4.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l3791_6fcf2a2e7b_5.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l3792_c3f9b5b158_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l3793_cb784304fb_7.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l3794_19e1c60935_8.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l3795_7f03476849_9.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l3796_51a91ac0ee_10.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l3797_23bbb3c59a_11.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                def value_44(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_17843_18_1b74f18ce6(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_45 = capture0.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture1.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture2.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture3.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture4.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture5.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture6.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture7.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture8.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture9.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture10.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture11.get()
                        value_68 = _Cell(value_67)
                        return value_44(value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_17843_18_1b74f18ce6, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_17843_18_1b74f18ce6), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_69 = _roots.keep(value_44(value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43))
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_15, value_19, value_70)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_3688177fa9 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_3688177fa9(state, local_t2p_l4273_33d9de1bca_0, local_t2p_l4274_301e01ba8d_1, local_t2p_l4275_4887de9b97_2, local_t2p_l4276_2a9bba854d_3, local_t2p_l4277_f7740a64d2_4, local_t2p_l4278_937884eb08_5, local_t2p_l4279_964c692a8f_6, local_t2p_l4280_f484d919b3_7, local_t2p_l4281_46d64b3d15_8, local_t2p_l4282_31a240acd7_9, local_t2p_l4283_c7fccaae41_10, local_t2p_l4284_dab42161b0_11, local_t2p_l4285_a52ad4008d_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_3688177fa9"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_3688177fa9, unit_2a1fc5025fbf, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_3688177fa9:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_3688177fa9 = True
    with state._heap.frame(state, (local_t2p_l4273_33d9de1bca_0, local_t2p_l4274_301e01ba8d_1, local_t2p_l4275_4887de9b97_2, local_t2p_l4276_2a9bba854d_3, local_t2p_l4277_f7740a64d2_4, local_t2p_l4278_937884eb08_5, local_t2p_l4279_964c692a8f_6, local_t2p_l4280_f484d919b3_7, local_t2p_l4281_46d64b3d15_8, local_t2p_l4282_31a240acd7_9, local_t2p_l4283_c7fccaae41_10, local_t2p_l4284_dab42161b0_11, local_t2p_l4285_a52ad4008d_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l4285_a52ad4008d_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4273_33d9de1bca_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l4274_301e01ba8d_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l4275_4887de9b97_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l4276_2a9bba854d_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4277_f7740a64d2_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l4278_937884eb08_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l4279_964c692a8f_6.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l4280_f484d919b3_7.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l4281_46d64b3d15_8.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l4282_31a240acd7_9.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l4283_c7fccaae41_10.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l4284_dab42161b0_11.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                def value_40(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_18357_19_2af5981ebe(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture1.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture2.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture3.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture4.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture5.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture6.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture7.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture8.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture9.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture10.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture11.get()
                        value_64 = _Cell(value_63)
                        return value_40(value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_18357_19_2af5981ebe, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_18357_19_2af5981ebe), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_65 = _roots.keep(value_40(value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39))
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_3032c7ecd9 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_3032c7ecd9(state, local_t2p_l4821_157d6fdc7d_0, local_t2p_l4822_ccf346cd21_1, local_t2p_l4823_be8a57f334_2, local_t2p_l4824_2a8a8acbe8_3, local_t2p_l4825_d7a7043a36_4, local_t2p_l4826_d87801554b_5, local_t2p_l4827_bf2b5fda43_6, local_t2p_l4828_6650087d2e_7, local_t2p_l4829_b9b2a8a981_8, local_t2p_l4830_8e0f9ef2d1_9, local_t2p_l4831_9c60eab2ec_10, local_t2p_l4832_c9a67d6f6c_11, local_t2p_l4833_4a8c6cd359_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_3032c7ecd9"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_3032c7ecd9, unit_37e901b13eb8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_3032c7ecd9:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_3032c7ecd9 = True
    with state._heap.frame(state, (local_t2p_l4821_157d6fdc7d_0, local_t2p_l4822_ccf346cd21_1, local_t2p_l4823_be8a57f334_2, local_t2p_l4824_2a8a8acbe8_3, local_t2p_l4825_d7a7043a36_4, local_t2p_l4826_d87801554b_5, local_t2p_l4827_bf2b5fda43_6, local_t2p_l4828_6650087d2e_7, local_t2p_l4829_b9b2a8a981_8, local_t2p_l4830_8e0f9ef2d1_9, local_t2p_l4831_9c60eab2ec_10, local_t2p_l4832_c9a67d6f6c_11, local_t2p_l4833_4a8c6cd359_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l4833_4a8c6cd359_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4833_4a8c6cd359_12.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l4821_157d6fdc7d_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l4822_ccf346cd21_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4823_be8a57f334_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l4824_2a8a8acbe8_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l4825_d7a7043a36_4.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l4826_d87801554b_5.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l4827_bf2b5fda43_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l4828_6650087d2e_7.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l4829_b9b2a8a981_8.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l4830_8e0f9ef2d1_9.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l4831_9c60eab2ec_10.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l4832_c9a67d6f6c_11.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                def value_44(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_18357_19_01ad797fde(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_45 = capture0.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture1.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture2.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture3.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture4.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture5.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture6.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture7.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture8.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture9.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture10.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture11.get()
                        value_68 = _Cell(value_67)
                        return value_44(value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_18357_19_01ad797fde, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_18357_19_01ad797fde), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_69 = _roots.keep(value_44(value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43))
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_15, value_19, value_70)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_f166acd449 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_18_f166acd449(state, local_t2p_l5469_fe6a3aa1b2_0, local_t2p_l5470_2ec941ff85_1, local_t2p_l5471_b62c2be938_2, local_t2p_l5472_f8648dd2d1_3, local_t2p_l5473_b75e24297f_4, local_t2p_l5474_94ed169056_5, local_t2p_l5475_5d0c28dc23_6, local_t2p_l5476_3e8eca2f1f_7, local_t2p_l5477_846a28ad1d_8, local_t2p_l5478_922787d4e6_9, local_t2p_l5479_257f2e1607_10, local_t2p_l5480_441c333f61_11, local_t2p_l5481_ceaba72030_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_18_f166acd449"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_f166acd449, unit_a1c2deaa9dde, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_f166acd449:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_f166acd449 = True
    with state._heap.frame(state, (local_t2p_l5469_fe6a3aa1b2_0, local_t2p_l5470_2ec941ff85_1, local_t2p_l5471_b62c2be938_2, local_t2p_l5472_f8648dd2d1_3, local_t2p_l5473_b75e24297f_4, local_t2p_l5474_94ed169056_5, local_t2p_l5475_5d0c28dc23_6, local_t2p_l5476_3e8eca2f1f_7, local_t2p_l5477_846a28ad1d_8, local_t2p_l5478_922787d4e6_9, local_t2p_l5479_257f2e1607_10, local_t2p_l5480_441c333f61_11, local_t2p_l5481_ceaba72030_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l5481_ceaba72030_12.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("managed")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l5482_c12267081a_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l5482_c12267081a_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l5482_c12267081a_19
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = "delete"
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_22, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l5483_b3a53cb329_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l5483_b3a53cb329_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l5482_c12267081a_19
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l5483_b3a53cb329_26
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_29, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l5484_fbace0aa83_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l5484_fbace0aa83_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = local_t2p_l5484_fbace0aa83_32
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l5482_c12267081a_19
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = local_t2p_l5483_b3a53cb329_26
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_40 = local_t2p_l5481_ceaba72030_12.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell("id_18720")
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_41, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _roots.keep(_Vector([value_44], 1))
                            local_t2p_l5485_d21fd49b2b_45 = _roots.bind(_Cell(value_45))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_47 = _roots.keep(local_t2p_l5485_d21fd49b2b_45)
                        value_48 = value_47
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_35, value_37, value_39, value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = value_50
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l5481_ceaba72030_12.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l5469_fe6a3aa1b2_0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l5470_2ec941ff85_1.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l5471_b62c2be938_2.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l5472_f8648dd2d1_3.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l5473_b75e24297f_4.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l5474_94ed169056_5.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l5475_5d0c28dc23_6.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l5476_3e8eca2f1f_7.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l5477_846a28ad1d_8.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l5478_922787d4e6_9.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l5479_257f2e1607_10.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l5480_441c333f61_11.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                def value_78(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18357_18_3cd2b92f3a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_79 = capture0.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture1.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture2.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture3.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture4.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture5.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture6.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture7.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture8.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture9.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture10.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture11.get()
                        value_102 = _Cell(value_101)
                        return value_78(value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18357_18_3cd2b92f3a, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18357_18_3cd2b92f3a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_103 = _roots.keep(value_78(value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77))
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_53, value_104)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_fn_18696____09aa243c38 = False
def fn_boot_1_script_src_mjs_t2p_fn_18696____09aa243c38(state, local_t2p_l5771_1d1e51aea6_0, local_t2p_l5772_3e1735670c_1, local_t2p_l5773_38ba8efb08_2, local_t2p_l5774_c90e7d247d_3, local_t2p_l5775_70fe203e30_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_18696____09aa243c38"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_18696____09aa243c38, unit_ac73ed8aef22
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_18696____09aa243c38:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_boot_1_script_src_mjs_t2p_fn_18696____09aa243c38 = True
    with state._heap.frame(state, (local_t2p_l5771_1d1e51aea6_0, local_t2p_l5772_3e1735670c_1, local_t2p_l5773_38ba8efb08_2, local_t2p_l5774_c90e7d247d_3, local_t2p_l5775_70fe203e30_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5775_70fe203e30_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("id")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                _roots.operands[0].append(value_9)
                return value_9
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_323bc693be = False
def fn_boot_1_script_src_mjs_t2p_async_18357_18_323bc693be(state, local_t2p_l6040_5b1d069aed_0, local_t2p_l6041_7e7b364420_1, local_t2p_l6042_eb916d41a5_2, local_t2p_l6043_f9f05d9176_3, local_t2p_l6044_1503857eee_4, local_t2p_l6045_a1665afebd_5, local_t2p_l6046_04b42af016_6, local_t2p_l6047_6058ace34a_7, local_t2p_l6048_163a5f30d1_8, local_t2p_l6049_38bd0eb97f_9, local_t2p_l6050_bff4c1e763_10, local_t2p_l6051_01f6e28422_11, local_t2p_l6052_5f2e05452c_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_18_323bc693be"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_323bc693be, unit_a28d0c353178, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_323bc693be:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_323bc693be = True
    with state._heap.frame(state, (local_t2p_l6040_5b1d069aed_0, local_t2p_l6041_7e7b364420_1, local_t2p_l6042_eb916d41a5_2, local_t2p_l6043_f9f05d9176_3, local_t2p_l6044_1503857eee_4, local_t2p_l6045_a1665afebd_5, local_t2p_l6046_04b42af016_6, local_t2p_l6047_6058ace34a_7, local_t2p_l6048_163a5f30d1_8, local_t2p_l6049_38bd0eb97f_9, local_t2p_l6050_bff4c1e763_10, local_t2p_l6051_01f6e28422_11, local_t2p_l6052_5f2e05452c_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l6052_5f2e05452c_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6052_5f2e05452c_12.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("@t2:async:18367:18377:parameterInput")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_15, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l6052_5f2e05452c_12.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l6040_5b1d069aed_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l6041_7e7b364420_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l6042_eb916d41a5_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l6043_f9f05d9176_3.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l6044_1503857eee_4.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l6045_a1665afebd_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l6046_04b42af016_6.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l6047_6058ace34a_7.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l6048_163a5f30d1_8.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l6049_38bd0eb97f_9.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l6050_bff4c1e763_10.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l6051_01f6e28422_11.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_18357_18_a5ba42938b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture1.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture2.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture3.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture4.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture5.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture6.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture7.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture8.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture9.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture10.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture11.get()
                        value_72 = _Cell(value_71)
                        return value_48(value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72)
                    return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_18357_18_a5ba42938b, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_18357_18_a5ba42938b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_73 = _roots.keep(value_48(value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47))
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_74)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_fn_20392____8606ee17c2 = False
def fn_boot_1_script_src_mjs_t2p_fn_20392____8606ee17c2(state, local_t2p_l6155_e420e972f6_0, local_t2p_l6156_68183f923e_1, local_t2p_l6157_8fbd56e0ae_2, local_t2p_l6158_d473dc1cbc_3, local_t2p_l6159_8880325b87_4, local_t2p_l6160_de78fdd05b_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_20392____8606ee17c2"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_20392____8606ee17c2, unit_232313f05355, unit_3d0c4d3b503e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_20392____8606ee17c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_20392____8606ee17c2 = True
    with state._heap.frame(state, (local_t2p_l6155_e420e972f6_0, local_t2p_l6156_68183f923e_1, local_t2p_l6157_8fbd56e0ae_2, local_t2p_l6158_d473dc1cbc_3, local_t2p_l6159_8880325b87_4, local_t2p_l6160_de78fdd05b_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l6157_8fbd56e0ae_2.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l6161_3c46e9e0bd_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l6161_3c46e9e0bd_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l6161_3c46e9e0bd_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "remove"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l6162_6ce971f5af_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l6162_6ce971f5af_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l6161_3c46e9e0bd_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l6162_6ce971f5af_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l6163_e1f99dd4f8_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l6163_e1f99dd4f8_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l6163_e1f99dd4f8_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l6161_3c46e9e0bd_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l6162_6ce971f5af_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = _Vector([], 0)
                            local_t2p_l6164_8ee3013b0f_30 = _roots.bind(_Cell(value_30))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_32 = _roots.keep(local_t2p_l6164_8ee3013b0f_30)
                        value_33 = value_32
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = value_35
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l6156_68183f923e_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_41 = _Cell("Error")
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(True)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_41, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_45 = "client-modules: bundle script "
                                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l6155_e420e972f6_0.get()
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = " failed to load"
                                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_51, value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_47, value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = _roots.keep(_Vector([value_58], 1))
                                local_t2p_l6165_a45539af59_59 = _roots.bind(_Cell(value_59))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_61 = _roots.keep(local_t2p_l6165_a45539af59_59)
                            value_62 = value_61
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_44, value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _roots.keep(_Vector([value_65], 1))
                        local_t2p_l6166_8c8b711345_66 = _roots.bind(_Cell(value_66))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_68 = _roots.keep(local_t2p_l6166_8c8b711345_66)
                    value_69 = value_68
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("reject")
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(True)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_38, value_40, value_70, value_71, value_72)
                _stmt_stack[-1].append(value_73)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_74)
                return value_74
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_call_20929____0614938af9 = False
def fn_boot_1_script_src_mjs_t2p_call_20929____0614938af9(state, local_t2p_l6306_73d10854c7_0, local_t2p_l6307_c0bfb22280_1, local_t2p_l6308_c86a77679f_2, local_t2p_l6309_01415672e3_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_20929____0614938af9"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_20929____0614938af9, unit_8312887ac02f
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_20929____0614938af9:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        _linked_fn_boot_1_script_src_mjs_t2p_call_20929____0614938af9 = True
    with state._heap.frame(state, (local_t2p_l6306_73d10854c7_0, local_t2p_l6307_c0bfb22280_1, local_t2p_l6308_c86a77679f_2, local_t2p_l6309_01415672e3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6306_73d10854c7_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6307_c0bfb22280_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6308_c86a77679f_2.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_method_20929___5162700219(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_a13721dcfc = False
def fn_boot_1_script_src_mjs_t2p_genmethod_2507_a13721dcfc(state, local_t2p_l6502_4435c1dfc1_0, local_t2p_l6503_56c868aba6_1, local_t2p_l6504_2273969472_2, local_t2p_l6505_60d6a56442_3, local_t2p_l6506_c2756ad14e_4, local_t2p_l6507_9b8ef28dda_5, local_t2p_l6508_4bc0603350_6, local_t2p_l6509_644764e5f6_7, local_t2p_l6510_8f253158b7_8, local_t2p_l6511_c3bfecc4f7_9, local_t2p_l6512_c989fb5b14_10, local_t2p_l6513_a0a8959731_11, local_t2p_l6514_8736a95228_12, local_t2p_l6515_f89b8bcc38_13, local_t2p_l6516_0fee957a4a_14, local_t2p_l6517_af8f700a50_15, local_t2p_l6518_88f3df5354_16, local_t2p_l6519_220ce08e9f_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_genmethod_2507_a13721dcfc"
    global _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_a13721dcfc, unit_969820d42421, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_a13721dcfc:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_a13721dcfc = True
    with state._heap.frame(state, (local_t2p_l6502_4435c1dfc1_0, local_t2p_l6503_56c868aba6_1, local_t2p_l6504_2273969472_2, local_t2p_l6505_60d6a56442_3, local_t2p_l6506_c2756ad14e_4, local_t2p_l6507_9b8ef28dda_5, local_t2p_l6508_4bc0603350_6, local_t2p_l6509_644764e5f6_7, local_t2p_l6510_8f253158b7_8, local_t2p_l6511_c3bfecc4f7_9, local_t2p_l6512_c989fb5b14_10, local_t2p_l6513_a0a8959731_11, local_t2p_l6514_8736a95228_12, local_t2p_l6515_f89b8bcc38_13, local_t2p_l6516_0fee957a4a_14, local_t2p_l6517_af8f700a50_15, local_t2p_l6518_88f3df5354_16, local_t2p_l6519_220ce08e9f_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6519_220ce08e9f_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("records_25096")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("records")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_20, value_21, value_22, value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l6519_220ce08e9f_17.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l6502_4435c1dfc1_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l6503_56c868aba6_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l6504_2273969472_2.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l6505_60d6a56442_3.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l6506_c2756ad14e_4.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l6507_9b8ef28dda_5.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l6508_4bc0603350_6.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l6509_644764e5f6_7.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l6510_8f253158b7_8.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l6511_c3bfecc4f7_9.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l6512_c989fb5b14_10.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l6513_a0a8959731_11.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l6514_8736a95228_12.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l6515_f89b8bcc38_13.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l6516_0fee957a4a_14.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l6517_af8f700a50_15.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l6518_88f3df5354_16.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                def value_61(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_genmethod_2507_152442381a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_62 = capture0.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture1.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture2.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture3.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture4.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture5.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture6.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture7.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture8.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture9.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture10.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture11.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture12.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture13.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture14.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture15.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture16.get()
                        value_95 = _Cell(value_94)
                        return value_61(value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95)
                    return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_genmethod_2507_152442381a, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_genmethod_2507_152442381a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_96 = _roots.keep(value_61(value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60))
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_97)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_cb6b8f6462 = False
def fn_boot_1_script_src_mjs_t2p_genmethod_2507_cb6b8f6462(state, local_t2p_l6556_6c877bd7cc_0, local_t2p_l6557_a729e496ff_1, local_t2p_l6558_09499a7dc4_2, local_t2p_l6559_bf3118e9d6_3, local_t2p_l6560_a4404a44bf_4, local_t2p_l6561_8540b43738_5, local_t2p_l6562_21faeeacf8_6, local_t2p_l6563_25b9b16e88_7, local_t2p_l6564_95eff74d71_8, local_t2p_l6565_6888ebfed5_9, local_t2p_l6566_5b81dd0497_10, local_t2p_l6567_6e3162f63c_11, local_t2p_l6568_319934f613_12, local_t2p_l6569_33e52f9f5d_13, local_t2p_l6570_ef6a40b465_14, local_t2p_l6571_897328f847_15, local_t2p_l6572_7d74477b0a_16, local_t2p_l6573_39ea9881a1_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_genmethod_2507_cb6b8f6462"
    global _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_cb6b8f6462, unit_a1c2deaa9dde, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_cb6b8f6462:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_cb6b8f6462 = True
    with state._heap.frame(state, (local_t2p_l6556_6c877bd7cc_0, local_t2p_l6557_a729e496ff_1, local_t2p_l6558_09499a7dc4_2, local_t2p_l6559_bf3118e9d6_3, local_t2p_l6560_a4404a44bf_4, local_t2p_l6561_8540b43738_5, local_t2p_l6562_21faeeacf8_6, local_t2p_l6563_25b9b16e88_7, local_t2p_l6564_95eff74d71_8, local_t2p_l6565_6888ebfed5_9, local_t2p_l6566_5b81dd0497_10, local_t2p_l6567_6e3162f63c_11, local_t2p_l6568_319934f613_12, local_t2p_l6569_33e52f9f5d_13, local_t2p_l6570_ef6a40b465_14, local_t2p_l6571_897328f847_15, local_t2p_l6572_7d74477b0a_16, local_t2p_l6573_39ea9881a1_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6573_39ea9881a1_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l6573_39ea9881a1_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("replaced")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l6574_0173588f3e_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l6574_0173588f3e_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l6574_0173588f3e_26
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = "values"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l6575_02e08ad377_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l6575_02e08ad377_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l6574_0173588f3e_26
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l6575_02e08ad377_33
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l6576_9bede07c76_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l6576_9bede07c76_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = local_t2p_l6576_9bede07c76_39
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l6574_0173588f3e_26
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l6575_02e08ad377_33
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    with _roots.heap.scope_context:
                        try:
                            value_47 = _Vector([], 0)
                            local_t2p_l6577_fe0e790d29_47 = _roots.bind(_Cell(value_47))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_49 = _roots.keep(local_t2p_l6577_fe0e790d29_47)
                        value_50 = value_49
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_42, value_44, value_46, value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_54)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l6573_39ea9881a1_17.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l6556_6c877bd7cc_0.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l6557_a729e496ff_1.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l6558_09499a7dc4_2.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l6559_bf3118e9d6_3.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l6560_a4404a44bf_4.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l6561_8540b43738_5.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l6562_21faeeacf8_6.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l6563_25b9b16e88_7.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l6564_95eff74d71_8.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l6565_6888ebfed5_9.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l6566_5b81dd0497_10.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l6567_6e3162f63c_11.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l6568_319934f613_12.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l6569_33e52f9f5d_13.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l6570_ef6a40b465_14.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l6571_897328f847_15.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l6572_7d74477b0a_16.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                def value_92(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_genmethod_2507_4a455f052a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_93 = capture0.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture1.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture2.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture3.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture4.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture5.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture6.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture7.get()
                        value_108 = _Cell(value_107)
                        value_109 = capture8.get()
                        value_110 = _Cell(value_109)
                        value_111 = capture9.get()
                        value_112 = _Cell(value_111)
                        value_113 = capture10.get()
                        value_114 = _Cell(value_113)
                        value_115 = capture11.get()
                        value_116 = _Cell(value_115)
                        value_117 = capture12.get()
                        value_118 = _Cell(value_117)
                        value_119 = capture13.get()
                        value_120 = _Cell(value_119)
                        value_121 = capture14.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture15.get()
                        value_124 = _Cell(value_123)
                        value_125 = capture16.get()
                        value_126 = _Cell(value_125)
                        return value_92(value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114, value_116, value_118, value_120, value_122, value_124, value_126)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_genmethod_2507_4a455f052a, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_genmethod_2507_4a455f052a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_127 = _roots.keep(value_92(value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91))
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_57, value_128)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_ea4f045b98 = False
def fn_boot_1_script_src_mjs_t2p_async_25247_25_ea4f045b98(state, local_t2p_l6709_58f17d9fb6_0, local_t2p_l6710_885dd1f18e_1, local_t2p_l6711_329027dbb9_2, local_t2p_l6712_9537559940_3, local_t2p_l6713_a973fb581c_4, local_t2p_l6714_a40bc0c374_5, local_t2p_l6715_632d87a775_6, local_t2p_l6716_997ced5d00_7, local_t2p_l6717_55cf8a9348_8, local_t2p_l6718_db13ba05e1_9, local_t2p_l6719_13e19d4e62_10, local_t2p_l6720_01f38a7cc9_11, local_t2p_l6721_38cfd6ce59_12, local_t2p_l6722_cc4a912116_13, local_t2p_l6723_b7ed796c7f_14, local_t2p_l6724_df1064e9cd_15, local_t2p_l6725_119bd5e578_16, local_t2p_l6726_237bcb7ee3_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_25247_25_ea4f045b98"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_ea4f045b98, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_ea4f045b98:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_ea4f045b98 = True
    with state._heap.frame(state, (local_t2p_l6709_58f17d9fb6_0, local_t2p_l6710_885dd1f18e_1, local_t2p_l6711_329027dbb9_2, local_t2p_l6712_9537559940_3, local_t2p_l6713_a973fb581c_4, local_t2p_l6714_a40bc0c374_5, local_t2p_l6715_632d87a775_6, local_t2p_l6716_997ced5d00_7, local_t2p_l6717_55cf8a9348_8, local_t2p_l6718_db13ba05e1_9, local_t2p_l6719_13e19d4e62_10, local_t2p_l6720_01f38a7cc9_11, local_t2p_l6721_38cfd6ce59_12, local_t2p_l6722_cc4a912116_13, local_t2p_l6723_b7ed796c7f_14, local_t2p_l6724_df1064e9cd_15, local_t2p_l6725_119bd5e578_16, local_t2p_l6726_237bcb7ee3_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6726_237bcb7ee3_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l6726_237bcb7ee3_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_20, value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_5476838dad = False
def fn_boot_1_script_src_mjs_t2p_async_25247_25_5476838dad(state, local_t2p_l6799_fe4a9e0b5e_0, local_t2p_l6800_c396e44ceb_1, local_t2p_l6801_ba615b8c0e_2, local_t2p_l6802_53e280e717_3, local_t2p_l6803_f693a8db24_4, local_t2p_l6804_82fd8cc327_5, local_t2p_l6805_a99046025e_6, local_t2p_l6806_ca46072295_7, local_t2p_l6807_a4d7f47e20_8, local_t2p_l6808_87d40909a6_9, local_t2p_l6809_a453298f2a_10, local_t2p_l6810_c1a854c1f2_11, local_t2p_l6811_64d30caa9b_12, local_t2p_l6812_49004186e3_13, local_t2p_l6813_7708a5b4cc_14, local_t2p_l6814_120dcfa35e_15, local_t2p_l6815_0b981bce99_16, local_t2p_l6816_7529567886_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_25247_25_5476838dad"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_5476838dad, unit_2a1fc5025fbf, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_5476838dad:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_5476838dad = True
    with state._heap.frame(state, (local_t2p_l6799_fe4a9e0b5e_0, local_t2p_l6800_c396e44ceb_1, local_t2p_l6801_ba615b8c0e_2, local_t2p_l6802_53e280e717_3, local_t2p_l6803_f693a8db24_4, local_t2p_l6804_82fd8cc327_5, local_t2p_l6805_a99046025e_6, local_t2p_l6806_ca46072295_7, local_t2p_l6807_a4d7f47e20_8, local_t2p_l6808_87d40909a6_9, local_t2p_l6809_a453298f2a_10, local_t2p_l6810_c1a854c1f2_11, local_t2p_l6811_64d30caa9b_12, local_t2p_l6812_49004186e3_13, local_t2p_l6813_7708a5b4cc_14, local_t2p_l6814_120dcfa35e_15, local_t2p_l6815_0b981bce99_16, local_t2p_l6816_7529567886_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6816_7529567886_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("result_25402")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("result")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_20, value_21, value_22, value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l6816_7529567886_17.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l6799_fe4a9e0b5e_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l6800_c396e44ceb_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l6801_ba615b8c0e_2.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l6802_53e280e717_3.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l6803_f693a8db24_4.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l6804_82fd8cc327_5.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l6805_a99046025e_6.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l6806_ca46072295_7.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l6807_a4d7f47e20_8.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l6808_87d40909a6_9.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l6809_a453298f2a_10.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l6810_c1a854c1f2_11.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l6811_64d30caa9b_12.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l6812_49004186e3_13.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l6813_7708a5b4cc_14.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l6814_120dcfa35e_15.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l6815_0b981bce99_16.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                def value_61(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_25247_25_537c326c42(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_62 = capture0.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture1.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture2.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture3.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture4.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture5.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture6.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture7.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture8.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture9.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture10.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture11.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture12.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture13.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture14.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture15.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture16.get()
                        value_95 = _Cell(value_94)
                        return value_61(value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_25247_25_537c326c42, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_25247_25_537c326c42), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_96 = _roots.keep(value_61(value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60))
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_97)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_0df0f75307 = False
def fn_boot_1_script_src_mjs_t2p_async_25247_25_0df0f75307(state, local_t2p_l7016_a0af89e712_0, local_t2p_l7017_7b6c1bac02_1, local_t2p_l7018_44291ea16a_2, local_t2p_l7019_17b051795f_3, local_t2p_l7020_3180f588ba_4, local_t2p_l7021_d45d7ccd21_5, local_t2p_l7022_8c46d2a7df_6, local_t2p_l7023_e300ee62bc_7, local_t2p_l7024_f6ecba527a_8, local_t2p_l7025_1f2ca035b4_9, local_t2p_l7026_a406908421_10, local_t2p_l7027_6cb12894df_11, local_t2p_l7028_9a9bf47ce7_12, local_t2p_l7029_35f0fbf362_13, local_t2p_l7030_e1fce23696_14, local_t2p_l7031_1480188109_15, local_t2p_l7032_85101f8b8a_16, local_t2p_l7033_14fa6fe9fb_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_25247_25_0df0f75307"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_0df0f75307, unit_37e901b13eb8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_0df0f75307:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_0df0f75307 = True
    with state._heap.frame(state, (local_t2p_l7016_a0af89e712_0, local_t2p_l7017_7b6c1bac02_1, local_t2p_l7018_44291ea16a_2, local_t2p_l7019_17b051795f_3, local_t2p_l7020_3180f588ba_4, local_t2p_l7021_d45d7ccd21_5, local_t2p_l7022_8c46d2a7df_6, local_t2p_l7023_e300ee62bc_7, local_t2p_l7024_f6ecba527a_8, local_t2p_l7025_1f2ca035b4_9, local_t2p_l7026_a406908421_10, local_t2p_l7027_6cb12894df_11, local_t2p_l7028_9a9bf47ce7_12, local_t2p_l7029_35f0fbf362_13, local_t2p_l7030_e1fce23696_14, local_t2p_l7031_1480188109_15, local_t2p_l7032_85101f8b8a_16, local_t2p_l7033_14fa6fe9fb_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l7033_14fa6fe9fb_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l7033_14fa6fe9fb_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l7016_a0af89e712_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l7017_7b6c1bac02_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l7018_44291ea16a_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l7019_17b051795f_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l7020_3180f588ba_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l7021_d45d7ccd21_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l7022_8c46d2a7df_6.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l7023_e300ee62bc_7.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l7024_f6ecba527a_8.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l7025_1f2ca035b4_9.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l7026_a406908421_10.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l7027_6cb12894df_11.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l7028_9a9bf47ce7_12.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l7029_35f0fbf362_13.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l7030_e1fce23696_14.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l7031_1480188109_15.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l7032_85101f8b8a_16.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_25247_25_2f85fe0dd1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture2.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture3.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture4.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture5.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture6.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture7.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture8.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture9.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture10.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture11.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture12.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture13.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture14.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture15.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture16.get()
                        value_93 = _Cell(value_92)
                        return value_59(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_25247_25_2f85fe0dd1, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_25247_25_2f85fe0dd1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_94 = _roots.keep(value_59(value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58))
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_20, value_24, value_95)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_call_25754____f3329cd155 = False
def fn_boot_1_script_src_mjs_t2p_call_25754____f3329cd155(state, local_t2p_l7293_f44740e96b_0, local_t2p_l7294_83f6000f64_1, local_t2p_l7295_6a2dd1a181_2, local_t2p_l7296_53d8086625_3, local_t2p_l7297_2e2e60db0d_4, local_t2p_l7298_f634c51d3f_5, local_t2p_l7299_58485b41fb_6, local_t2p_l7300_6668d7cdf5_7, local_t2p_l7301_189ad529ea_8, local_t2p_l7302_0e9ff3769c_9, local_t2p_l7303_74f98c17ce_10, local_t2p_l7304_a0af73dd80_11, local_t2p_l7305_4e34bc9974_12, local_t2p_l7306_9980376a8d_13, local_t2p_l7307_71721f9ba3_14, local_t2p_l7308_4eec0c69f5_15, local_t2p_l7309_f4b5666c0a_16, local_t2p_l7310_80526497f5_17, local_t2p_l7311_b2c85c1bc9_18):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_25754____f3329cd155"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_25754____f3329cd155, unit_58ae29564c0d, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_25754____f3329cd155:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_25754____f3329cd155 = True
    with state._heap.frame(state, (local_t2p_l7293_f44740e96b_0, local_t2p_l7294_83f6000f64_1, local_t2p_l7295_6a2dd1a181_2, local_t2p_l7296_53d8086625_3, local_t2p_l7297_2e2e60db0d_4, local_t2p_l7298_f634c51d3f_5, local_t2p_l7299_58485b41fb_6, local_t2p_l7300_6668d7cdf5_7, local_t2p_l7301_189ad529ea_8, local_t2p_l7302_0e9ff3769c_9, local_t2p_l7303_74f98c17ce_10, local_t2p_l7304_a0af73dd80_11, local_t2p_l7305_4e34bc9974_12, local_t2p_l7306_9980376a8d_13, local_t2p_l7307_71721f9ba3_14, local_t2p_l7308_4eec0c69f5_15, local_t2p_l7309_f4b5666c0a_16, local_t2p_l7310_80526497f5_17, local_t2p_l7311_b2c85c1bc9_18,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l7293_f44740e96b_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l7294_83f6000f64_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l7295_6a2dd1a181_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l7296_53d8086625_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l7297_2e2e60db0d_4.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l7298_f634c51d3f_5.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l7299_58485b41fb_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l7300_6668d7cdf5_7.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l7301_189ad529ea_8.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l7302_0e9ff3769c_9.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l7303_74f98c17ce_10.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l7304_a0af73dd80_11.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l7305_4e34bc9974_12.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l7306_9980376a8d_13.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l7307_71721f9ba3_14.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l7308_4eec0c69f5_15.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l7309_f4b5666c0a_16.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l7310_80526497f5_17.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l7311_b2c85c1bc9_18.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(0.0)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_method_25754___3953097478(state, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_60)
                _stmt_stack[-1].append(value_61)
                _roots.operands[0].append(value_61)
                return value_61
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_call_28059____d668f49e3c = False
def fn_boot_1_script_src_mjs_t2p_call_28059____d668f49e3c(state, local_t2p_l7474_111806bafb_0, local_t2p_l7475_cd7045d455_1, local_t2p_l7476_9d07146617_2, local_t2p_l7477_3bc80ce26a_3, local_t2p_l7478_180ef6ff50_4, local_t2p_l7479_6564d24fbe_5, local_t2p_l7480_e4d1d38e92_6, local_t2p_l7481_2a955ec5ae_7, local_t2p_l7482_7acc9980c1_8, local_t2p_l7483_f76a4353f2_9, local_t2p_l7484_6262309dc8_10, local_t2p_l7485_1d524380dc_11, local_t2p_l7486_7cacc96e7c_12, local_t2p_l7487_08335759fa_13, local_t2p_l7488_e9b42ede44_14, local_t2p_l7489_204b7a9b5d_15, local_t2p_l7490_98939331e7_16, local_t2p_l7491_aef85b8347_17, local_t2p_l7492_fd076d68ba_18):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_28059____d668f49e3c"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_28059____d668f49e3c, unit_a1c2deaa9dde, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_28059____d668f49e3c:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_28059____d668f49e3c = True
    with state._heap.frame(state, (local_t2p_l7474_111806bafb_0, local_t2p_l7475_cd7045d455_1, local_t2p_l7476_9d07146617_2, local_t2p_l7477_3bc80ce26a_3, local_t2p_l7478_180ef6ff50_4, local_t2p_l7479_6564d24fbe_5, local_t2p_l7480_e4d1d38e92_6, local_t2p_l7481_2a955ec5ae_7, local_t2p_l7482_7acc9980c1_8, local_t2p_l7483_f76a4353f2_9, local_t2p_l7484_6262309dc8_10, local_t2p_l7485_1d524380dc_11, local_t2p_l7486_7cacc96e7c_12, local_t2p_l7487_08335759fa_13, local_t2p_l7488_e9b42ede44_14, local_t2p_l7489_204b7a9b5d_15, local_t2p_l7490_98939331e7_16, local_t2p_l7491_aef85b8347_17, local_t2p_l7492_fd076d68ba_18,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l7474_111806bafb_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l7475_cd7045d455_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l7476_9d07146617_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l7477_3bc80ce26a_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l7478_180ef6ff50_4.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l7479_6564d24fbe_5.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l7480_e4d1d38e92_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l7481_2a955ec5ae_7.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l7482_7acc9980c1_8.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l7483_f76a4353f2_9.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l7484_6262309dc8_10.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l7485_1d524380dc_11.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l7486_7cacc96e7c_12.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l7487_08335759fa_13.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l7488_e9b42ede44_14.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l7489_204b7a9b5d_15.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l7490_98939331e7_16.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l7491_aef85b8347_17.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l7492_fd076d68ba_18.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(0.0)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l7492_fd076d68ba_18.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(1.0)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_62, value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_method_28059___4344fcf13c(state, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_60, value_65)
                _stmt_stack[-1].append(value_66)
                _roots.operands[0].append(value_66)
                return value_66
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_28504_28_50d5325bcf = False
def fn_boot_1_script_src_mjs_t2p_async_28504_28_50d5325bcf(state, local_t2p_l7555_b56cbe6eac_0, local_t2p_l7556_f57d7c3ff0_1, local_t2p_l7557_938c8a471d_2, local_t2p_l7558_15e94a3028_3, local_t2p_l7559_7c3844a768_4, local_t2p_l7560_3b790ba6f7_5, local_t2p_l7561_68898b129b_6, local_t2p_l7562_44f5180ace_7, local_t2p_l7563_046567f3af_8, local_t2p_l7564_45a719a720_9, local_t2p_l7565_c401849972_10, local_t2p_l7566_cf03e2240c_11, local_t2p_l7567_f3e4d37a60_12, local_t2p_l7568_cd3552703f_13, local_t2p_l7569_3d451d2de3_14, local_t2p_l7570_fa7080b290_15, local_t2p_l7571_e17f4a0b1d_16, local_t2p_l7572_8dc8dcf6a1_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28504_28_50d5325bcf"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28504_28_50d5325bcf, unit_06e791b0c2d8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28504_28_50d5325bcf:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_28504_28_50d5325bcf = True
    with state._heap.frame(state, (local_t2p_l7555_b56cbe6eac_0, local_t2p_l7556_f57d7c3ff0_1, local_t2p_l7557_938c8a471d_2, local_t2p_l7558_15e94a3028_3, local_t2p_l7559_7c3844a768_4, local_t2p_l7560_3b790ba6f7_5, local_t2p_l7561_68898b129b_6, local_t2p_l7562_44f5180ace_7, local_t2p_l7563_046567f3af_8, local_t2p_l7564_45a719a720_9, local_t2p_l7565_c401849972_10, local_t2p_l7566_cf03e2240c_11, local_t2p_l7567_f3e4d37a60_12, local_t2p_l7568_cd3552703f_13, local_t2p_l7569_3d451d2de3_14, local_t2p_l7570_fa7080b290_15, local_t2p_l7571_e17f4a0b1d_16, local_t2p_l7572_8dc8dcf6a1_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l7572_8dc8dcf6a1_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l7572_8dc8dcf6a1_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l7555_b56cbe6eac_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l7556_f57d7c3ff0_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l7557_938c8a471d_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l7558_15e94a3028_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l7559_7c3844a768_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l7560_3b790ba6f7_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l7561_68898b129b_6.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l7562_44f5180ace_7.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l7563_046567f3af_8.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l7564_45a719a720_9.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l7565_c401849972_10.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l7566_cf03e2240c_11.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l7567_f3e4d37a60_12.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l7568_cd3552703f_13.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l7569_3d451d2de3_14.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l7570_fa7080b290_15.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l7571_e17f4a0b1d_16.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_28504_28_ed8aac24c1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture2.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture3.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture4.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture5.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture6.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture7.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture8.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture9.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture10.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture11.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture12.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture13.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture14.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture15.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture16.get()
                        value_93 = _Cell(value_92)
                        return value_59(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93)
                    return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_28504_28_ed8aac24c1, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_28504_28_ed8aac24c1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_94 = _roots.keep(value_59(value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58))
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_20, value_24, value_95)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_28504_28_460f52ebaa = False
def fn_boot_1_script_src_mjs_t2p_async_28504_28_460f52ebaa(state, local_t2p_l7599_9180956d62_0, local_t2p_l7600_5f2ad38e2a_1, local_t2p_l7601_eb1f900fbc_2, local_t2p_l7602_d87579b598_3, local_t2p_l7603_11d80dcc8f_4, local_t2p_l7604_33df797eac_5, local_t2p_l7605_2fa8d1591f_6, local_t2p_l7606_3b423d3c4a_7, local_t2p_l7607_5d46e960e2_8, local_t2p_l7608_3c5d8714bc_9, local_t2p_l7609_5787b92636_10, local_t2p_l7610_3f0e55ba1a_11, local_t2p_l7611_abd3e85147_12, local_t2p_l7612_40e06dfb80_13, local_t2p_l7613_357a7b5549_14, local_t2p_l7614_85a8fbf879_15, local_t2p_l7615_b9bbc6f955_16, local_t2p_l7616_503672450b_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28504_28_460f52ebaa"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28504_28_460f52ebaa, unit_06e791b0c2d8, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28504_28_460f52ebaa:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_28504_28_460f52ebaa = True
    with state._heap.frame(state, (local_t2p_l7599_9180956d62_0, local_t2p_l7600_5f2ad38e2a_1, local_t2p_l7601_eb1f900fbc_2, local_t2p_l7602_d87579b598_3, local_t2p_l7603_11d80dcc8f_4, local_t2p_l7604_33df797eac_5, local_t2p_l7605_2fa8d1591f_6, local_t2p_l7606_3b423d3c4a_7, local_t2p_l7607_5d46e960e2_8, local_t2p_l7608_3c5d8714bc_9, local_t2p_l7609_5787b92636_10, local_t2p_l7610_3f0e55ba1a_11, local_t2p_l7611_abd3e85147_12, local_t2p_l7612_40e06dfb80_13, local_t2p_l7613_357a7b5549_14, local_t2p_l7614_85a8fbf879_15, local_t2p_l7615_b9bbc6f955_16, local_t2p_l7616_503672450b_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l7616_503672450b_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l7616_503672450b_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l7599_9180956d62_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l7600_5f2ad38e2a_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l7601_eb1f900fbc_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l7602_d87579b598_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l7603_11d80dcc8f_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l7604_33df797eac_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l7605_2fa8d1591f_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l7606_3b423d3c4a_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l7607_5d46e960e2_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l7608_3c5d8714bc_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l7609_5787b92636_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l7610_3f0e55ba1a_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l7611_abd3e85147_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l7612_40e06dfb80_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l7613_357a7b5549_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l7614_85a8fbf879_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l7615_b9bbc6f955_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_28504_28_ce6a695fac(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_61 = capture0.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture3.get()
                                value_68 = _Cell(value_67)
                                value_69 = capture4.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture5.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture6.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture7.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture8.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture9.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture10.get()
                                value_82 = _Cell(value_81)
                                value_83 = capture11.get()
                                value_84 = _Cell(value_83)
                                value_85 = capture12.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture13.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture14.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture15.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture16.get()
                                value_94 = _Cell(value_93)
                                return value_60(value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94)
                            return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_28504_28_ce6a695fac, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_28504_28_ce6a695fac), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_95 = _roots.keep(value_60(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59))
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_96)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_98 = local_t2p_l7616_503672450b_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l7599_9180956d62_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l7600_5f2ad38e2a_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l7601_eb1f900fbc_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l7602_d87579b598_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l7603_11d80dcc8f_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l7604_33df797eac_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l7605_2fa8d1591f_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l7606_3b423d3c4a_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l7607_5d46e960e2_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l7608_3c5d8714bc_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l7609_5787b92636_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l7610_3f0e55ba1a_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l7611_abd3e85147_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l7612_40e06dfb80_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l7613_357a7b5549_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l7614_85a8fbf879_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l7615_b9bbc6f955_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_28504_28_ed8aac24c1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_135 = capture0.get()
                                value_136 = _Cell(value_135)
                                value_137 = capture1.get()
                                value_138 = _Cell(value_137)
                                value_139 = capture2.get()
                                value_140 = _Cell(value_139)
                                value_141 = capture3.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture4.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture5.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture6.get()
                                value_148 = _Cell(value_147)
                                value_149 = capture7.get()
                                value_150 = _Cell(value_149)
                                value_151 = capture8.get()
                                value_152 = _Cell(value_151)
                                value_153 = capture9.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture10.get()
                                value_156 = _Cell(value_155)
                                value_157 = capture11.get()
                                value_158 = _Cell(value_157)
                                value_159 = capture12.get()
                                value_160 = _Cell(value_159)
                                value_161 = capture13.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture14.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture15.get()
                                value_166 = _Cell(value_165)
                                value_167 = capture16.get()
                                value_168 = _Cell(value_167)
                                return value_134(value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166, value_168)
                            return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_28504_28_ed8aac24c1, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_28504_28_ed8aac24c1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_169 = _roots.keep(value_134(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133))
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_99, value_170)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_28504_28_4110c2157b = False
def fn_boot_1_script_src_mjs_t2p_async_28504_28_4110c2157b(state, local_t2p_l7794_2a43919b64_0, local_t2p_l7795_a84dc68680_1, local_t2p_l7796_b851fa0fea_2, local_t2p_l7797_1e5e955939_3, local_t2p_l7798_09e3dd2783_4, local_t2p_l7799_b3e0f2dfc6_5, local_t2p_l7800_e2b5f36bfb_6, local_t2p_l7801_993a2b18a1_7, local_t2p_l7802_a4b7ffe4bb_8, local_t2p_l7803_a2a97b6307_9, local_t2p_l7804_15149e1fa1_10, local_t2p_l7805_1fc4f28141_11, local_t2p_l7806_a155fe2d21_12, local_t2p_l7807_3821ff7754_13, local_t2p_l7808_b0fe10cfea_14, local_t2p_l7809_c2eb29f1b1_15, local_t2p_l7810_96dcddffd0_16, local_t2p_l7811_1b3acb755b_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28504_28_4110c2157b"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28504_28_4110c2157b, unit_969820d42421, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28504_28_4110c2157b:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_28504_28_4110c2157b = True
    with state._heap.frame(state, (local_t2p_l7794_2a43919b64_0, local_t2p_l7795_a84dc68680_1, local_t2p_l7796_b851fa0fea_2, local_t2p_l7797_1e5e955939_3, local_t2p_l7798_09e3dd2783_4, local_t2p_l7799_b3e0f2dfc6_5, local_t2p_l7800_e2b5f36bfb_6, local_t2p_l7801_993a2b18a1_7, local_t2p_l7802_a4b7ffe4bb_8, local_t2p_l7803_a2a97b6307_9, local_t2p_l7804_15149e1fa1_10, local_t2p_l7805_1fc4f28141_11, local_t2p_l7806_a155fe2d21_12, local_t2p_l7807_3821ff7754_13, local_t2p_l7808_b0fe10cfea_14, local_t2p_l7809_c2eb29f1b1_15, local_t2p_l7810_96dcddffd0_16, local_t2p_l7811_1b3acb755b_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l7811_1b3acb755b_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l7811_1b3acb755b_17.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell("factories")
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                                _stmt_stack[-1].append(value_26)
                                local_t2p_l7812_6244c79f60_26 = value_26
                                _roots.scopes[-1].append(local_t2p_l7812_6244c79f60_26)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l7812_6244c79f60_26
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = "get"
                                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                                _stmt_stack[-1].append(value_33)
                                local_t2p_l7813_459bf154c0_33 = value_33
                                _roots.scopes[-1].append(local_t2p_l7813_459bf154c0_33)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_35 = local_t2p_l7812_6244c79f60_26
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l7813_459bf154c0_33
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                                _stmt_stack[-1].append(value_39)
                                local_t2p_l7814_4765fa51c2_39 = value_39
                                _roots.scopes[-1].append(local_t2p_l7814_4765fa51c2_39)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_41 = local_t2p_l7814_4765fa51c2_39
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l7812_6244c79f60_26
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l7813_459bf154c0_33
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l7811_1b3acb755b_17.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell("row_28511")
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_48, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell("id")
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_51, value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = _roots.keep(_Vector([value_54], 1))
                                    local_t2p_l7815_dc36e2673d_55 = _roots.bind(_Cell(value_55))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_57 = _roots.keep(local_t2p_l7815_dc36e2673d_55)
                                value_58 = value_57
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_42, value_44, value_46, value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = value_60
                        local_t2p_l7816_9ff81381ff_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l7816_9ff81381ff_61)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = local_t2p_l7816_9ff81381ff_61
                    value_64 = value_63.tag
                    value_65 = value_64 == 0
                    value_66 = value_65
                    if not value_65:
                        value_67 = local_t2p_l7816_9ff81381ff_61
                        value_68 = value_67.tag
                        value_69 = value_68 == 1
                        value_66 = value_69
                    if value_66:
                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_71)
                        value_70 = value_71
                    else:
                        value_72 = local_t2p_l7816_9ff81381ff_61
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell("manifest")
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_73, value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell("deps")
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_76, value_77)
                        _stmt_stack[-1].append(value_78)
                        value_70 = value_78
                    value_79 = _roots.keep(value_70)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_80)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_82 = local_t2p_l7811_1b3acb755b_17.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l7794_2a43919b64_0.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l7795_a84dc68680_1.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l7796_b851fa0fea_2.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l7797_1e5e955939_3.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l7798_09e3dd2783_4.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l7799_b3e0f2dfc6_5.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l7800_e2b5f36bfb_6.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = local_t2p_l7801_993a2b18a1_7.get()
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = local_t2p_l7802_a4b7ffe4bb_8.get()
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = local_t2p_l7803_a2a97b6307_9.get()
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = local_t2p_l7804_15149e1fa1_10.get()
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = local_t2p_l7805_1fc4f28141_11.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = local_t2p_l7806_a155fe2d21_12.get()
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = local_t2p_l7807_3821ff7754_13.get()
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = local_t2p_l7808_b0fe10cfea_14.get()
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l7809_c2eb29f1b1_15.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l7810_96dcddffd0_16.get()
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                def value_118(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_28504_28_e0d243b2c5(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_119 = capture0.get()
                        value_120 = _Cell(value_119)
                        value_121 = capture1.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture2.get()
                        value_124 = _Cell(value_123)
                        value_125 = capture3.get()
                        value_126 = _Cell(value_125)
                        value_127 = capture4.get()
                        value_128 = _Cell(value_127)
                        value_129 = capture5.get()
                        value_130 = _Cell(value_129)
                        value_131 = capture6.get()
                        value_132 = _Cell(value_131)
                        value_133 = capture7.get()
                        value_134 = _Cell(value_133)
                        value_135 = capture8.get()
                        value_136 = _Cell(value_135)
                        value_137 = capture9.get()
                        value_138 = _Cell(value_137)
                        value_139 = capture10.get()
                        value_140 = _Cell(value_139)
                        value_141 = capture11.get()
                        value_142 = _Cell(value_141)
                        value_143 = capture12.get()
                        value_144 = _Cell(value_143)
                        value_145 = capture13.get()
                        value_146 = _Cell(value_145)
                        value_147 = capture14.get()
                        value_148 = _Cell(value_147)
                        value_149 = capture15.get()
                        value_150 = _Cell(value_149)
                        value_151 = capture16.get()
                        value_152 = _Cell(value_151)
                        return value_118(value_120, value_122, value_124, value_126, value_128, value_130, value_132, value_134, value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152)
                    return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_28504_28_e0d243b2c5, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_28504_28_e0d243b2c5), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_153 = _roots.keep(value_118(value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117))
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_83, value_154)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_352528616f = False
def fn_boot_1_script_src_mjs_t2p_async_28846_29_352528616f(state, local_t2p_l8607_e7146f531e_0, local_t2p_l8608_acc1a7761a_1, local_t2p_l8609_310ccc9566_2, local_t2p_l8610_b7893e5c1a_3, local_t2p_l8611_50aa1e1add_4, local_t2p_l8612_ab593e226e_5, local_t2p_l8613_3664b9b871_6, local_t2p_l8614_857ab81bfc_7, local_t2p_l8615_e94ec1e256_8, local_t2p_l8616_967b04207c_9, local_t2p_l8617_345af1563e_10, local_t2p_l8618_478cf65178_11, local_t2p_l8619_9f47fcd369_12, local_t2p_l8620_e5fba595f6_13, local_t2p_l8621_2894b8b29b_14, local_t2p_l8622_e596aa31d5_15, local_t2p_l8623_461e579cb8_16, local_t2p_l8624_abf264628c_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28846_29_352528616f"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_352528616f, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_352528616f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_352528616f = True
    with state._heap.frame(state, (local_t2p_l8607_e7146f531e_0, local_t2p_l8608_acc1a7761a_1, local_t2p_l8609_310ccc9566_2, local_t2p_l8610_b7893e5c1a_3, local_t2p_l8611_50aa1e1add_4, local_t2p_l8612_ab593e226e_5, local_t2p_l8613_3664b9b871_6, local_t2p_l8614_857ab81bfc_7, local_t2p_l8615_e94ec1e256_8, local_t2p_l8616_967b04207c_9, local_t2p_l8617_345af1563e_10, local_t2p_l8618_478cf65178_11, local_t2p_l8619_9f47fcd369_12, local_t2p_l8620_e5fba595f6_13, local_t2p_l8621_2894b8b29b_14, local_t2p_l8622_e596aa31d5_15, local_t2p_l8623_461e579cb8_16, local_t2p_l8624_abf264628c_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8624_abf264628c_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = "transport-failed"
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l8624_abf264628c_17.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l8607_e7146f531e_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l8608_acc1a7761a_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l8609_310ccc9566_2.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l8610_b7893e5c1a_3.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l8611_50aa1e1add_4.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l8612_ab593e226e_5.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l8613_3664b9b871_6.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l8614_857ab81bfc_7.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l8615_e94ec1e256_8.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l8616_967b04207c_9.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l8617_345af1563e_10.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l8618_478cf65178_11.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l8619_9f47fcd369_12.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l8620_e5fba595f6_13.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l8621_2894b8b29b_14.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l8622_e596aa31d5_15.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l8623_461e579cb8_16.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                def value_61(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_28846_29_fda90e09cc(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_62 = capture0.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture1.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture2.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture3.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture4.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture5.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture6.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture7.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture8.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture9.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture10.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture11.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture12.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture13.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture14.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture15.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture16.get()
                        value_95 = _Cell(value_94)
                        return value_61(value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95)
                    return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_28846_29_fda90e09cc, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_28846_29_fda90e09cc), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_96 = _roots.keep(value_61(value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60))
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_97)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_9e477b3877 = False
def fn_boot_1_script_src_mjs_t2p_async_29268_29_9e477b3877(state, local_t2p_l8740_a9349cbb85_0, local_t2p_l8741_c682f6fd0a_1, local_t2p_l8742_12b33aade4_2, local_t2p_l8743_54dff6cfb7_3, local_t2p_l8744_604ecafb06_4, local_t2p_l8745_cb9fec00b0_5, local_t2p_l8746_821b6fdf1d_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_29268_29_9e477b3877"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_9e477b3877, unit_a1c2deaa9dde, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_9e477b3877:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_9e477b3877 = True
    with state._heap.frame(state, (local_t2p_l8740_a9349cbb85_0, local_t2p_l8741_c682f6fd0a_1, local_t2p_l8742_12b33aade4_2, local_t2p_l8743_54dff6cfb7_3, local_t2p_l8744_604ecafb06_4, local_t2p_l8745_cb9fec00b0_5, local_t2p_l8746_821b6fdf1d_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8746_821b6fdf1d_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l8740_a9349cbb85_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l8741_c682f6fd0a_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8742_12b33aade4_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8743_54dff6cfb7_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8744_604ecafb06_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8745_cb9fec00b0_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                def value_22(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_29268_29_e459551ee8(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_23 = capture0.get()
                        value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                        value_25 = _Cell(value_24)
                        value_26 = capture1.get()
                        value_27 = _Cell(value_26)
                        value_28 = capture2.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture3.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture4.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture5.get()
                        value_35 = _Cell(value_34)
                        return value_22(value_25, value_27, value_29, value_31, value_33, value_35)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_29268_29_e459551ee8, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_29268_29_e459551ee8), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_36 = _roots.keep(value_22(value_11, value_13, value_15, value_17, value_19, value_21))
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_bfbb5cfbe0 = False
def fn_boot_1_script_src_mjs_t2p_async_29268_29_bfbb5cfbe0(state, local_t2p_l8761_f1b130727e_0, local_t2p_l8762_9d3a826c04_1, local_t2p_l8763_35bac3c1d2_2, local_t2p_l8764_4dc6049984_3, local_t2p_l8765_2f689e6d97_4, local_t2p_l8766_ec5aa64155_5, local_t2p_l8767_38fd11a020_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_29268_29_bfbb5cfbe0"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_bfbb5cfbe0, unit_2f7e39581062, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_bfbb5cfbe0:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_bfbb5cfbe0 = True
    with state._heap.frame(state, (local_t2p_l8761_f1b130727e_0, local_t2p_l8762_9d3a826c04_1, local_t2p_l8763_35bac3c1d2_2, local_t2p_l8764_4dc6049984_3, local_t2p_l8765_2f689e6d97_4, local_t2p_l8766_ec5aa64155_5, local_t2p_l8767_38fd11a020_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8767_38fd11a020_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l8767_38fd11a020_6.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8761_f1b130727e_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8762_9d3a826c04_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8763_35bac3c1d2_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8764_4dc6049984_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l8765_2f689e6d97_4.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l8766_ec5aa64155_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_29268_29_a5d26889bf(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture2.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture3.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture4.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture5.get()
                        value_39 = _Cell(value_38)
                        return value_26(value_29, value_31, value_33, value_35, value_37, value_39)
                    return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_29268_29_a5d26889bf, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_29268_29_a5d26889bf), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_40 = _roots.keep(value_26(value_15, value_17, value_19, value_21, value_23, value_25))
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_9, value_13, value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_e29a1d584e = False
def fn_boot_1_script_src_mjs_t2p_async_29268_29_e29a1d584e(state, local_t2p_l8768_4805cb197e_0, local_t2p_l8769_02b681d60d_1, local_t2p_l8770_c028cf8748_2, local_t2p_l8771_a8ad6c7763_3, local_t2p_l8772_edab25611b_4, local_t2p_l8773_0b09336c51_5, local_t2p_l8774_e28e3d427b_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_29268_29_e29a1d584e"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_e29a1d584e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_e29a1d584e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_e29a1d584e = True
    with state._heap.frame(state, (local_t2p_l8768_4805cb197e_0, local_t2p_l8769_02b681d60d_1, local_t2p_l8770_c028cf8748_2, local_t2p_l8771_a8ad6c7763_3, local_t2p_l8772_edab25611b_4, local_t2p_l8773_0b09336c51_5, local_t2p_l8774_e28e3d427b_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8774_e28e3d427b_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l8774_e28e3d427b_6.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l8775_66d7bb3d53_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l8775_66d7bb3d53_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l8775_66d7bb3d53_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "loadShared"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l8776_10bc432c85_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l8776_10bc432c85_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l8775_66d7bb3d53_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l8776_10bc432c85_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l8777_6511fa25d9_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l8777_6511fa25d9_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l8777_6511fa25d9_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l8775_66d7bb3d53_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l8776_10bc432c85_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l8774_e28e3d427b_6.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("url_29274")
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_34, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l8770_c028cf8748_2.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _roots.keep(_Vector([value_37, value_41], 2))
                            local_t2p_l8778_0c50f752ff_42 = _roots.bind(_Cell(value_42))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l8778_0c50f752ff_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_28, value_30, value_32, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_9, value_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l8774_e28e3d427b_6.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l8768_4805cb197e_0.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l8769_02b681d60d_1.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l8770_c028cf8748_2.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l8771_a8ad6c7763_3.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l8772_edab25611b_4.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l8773_0b09336c51_5.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                def value_65(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return fn_boot_1_script_src_mjs_t2p_async_29268_29_bfbb5cfbe0(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_66 = capture0.get()
                        value_67 = _storage._copy_e18b50ad06c684(value_66, True)
                        value_68 = _Cell(value_67)
                        value_69 = capture1.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture2.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture3.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture4.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture5.get()
                        value_78 = _Cell(value_77)
                        return value_65(value_68, value_70, value_72, value_74, value_76, value_78)
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_29268_29_bfbb5cfbe0, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_29268_29_bfbb5cfbe0), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_79 = _roots.keep(value_65(value_54, value_56, value_58, value_60, value_62, value_64))
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_52, value_80)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_arrow_29_cb7b58d801 = False
def fn_boot_1_script_src_mjs_t2p_async_arrow_29_cb7b58d801(state, local_t2p_l8825_561c89f153_0, local_t2p_l8826_3536381490_1, local_t2p_l8827_93fc84e4a9_2, local_t2p_l8828_4748688e46_3, local_t2p_l8829_5b4c00d21c_4, local_t2p_l8830_85adc675e0_5, local_t2p_l8831_6fa6073f22_6, local_t2p_l8832_c61c6b0688_7):
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_arrow_29_cb7b58d801"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_arrow_29_cb7b58d801, unit_2a1fc5025fbf, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_arrow_29_cb7b58d801:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_async_arrow_29_cb7b58d801 = True
    with state._heap.frame(state, (local_t2p_l8825_561c89f153_0, local_t2p_l8826_3536381490_1, local_t2p_l8827_93fc84e4a9_2, local_t2p_l8828_4748688e46_3, local_t2p_l8829_5b4c00d21c_4, local_t2p_l8830_85adc675e0_5, local_t2p_l8831_6fa6073f22_6, local_t2p_l8832_c61c6b0688_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l8825_561c89f153_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l8832_c61c6b0688_7.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_10, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l8833_49ac3da458_13 = value_13
                _roots.scopes[-1].append(local_t2p_l8833_49ac3da458_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l8833_49ac3da458_13
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell("@t2:async:29274:29277:parameterInput")
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l8832_c61c6b0688_7.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(0.0)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_18, value_19, value_24)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_26 = local_t2p_l8833_49ac3da458_13
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell("url_29274")
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell("url")
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(True)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_27, value_28, value_29, value_30)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l8833_49ac3da458_13
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l8825_561c89f153_0.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l8826_3536381490_1.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l8827_93fc84e4a9_2.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l8828_4748688e46_3.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l8829_5b4c00d21c_4.get()
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l8830_85adc675e0_5.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            def value_46(capture0, capture1, capture2, capture3, capture4, capture5):
                                def invoke(argument6):
                                    return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_29268_29_226e54a991(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                                def clone():
                                    value_47 = capture0.get()
                                    value_48 = _storage._copy_e18b50ad06c684(value_47, True)
                                    value_49 = _Cell(value_48)
                                    value_50 = capture1.get()
                                    value_51 = _Cell(value_50)
                                    value_52 = capture2.get()
                                    value_53 = _Cell(value_52)
                                    value_54 = capture3.get()
                                    value_55 = _Cell(value_54)
                                    value_56 = capture4.get()
                                    value_57 = _Cell(value_56)
                                    value_58 = capture5.get()
                                    value_59 = _Cell(value_58)
                                    return value_46(value_49, value_51, value_53, value_55, value_57, value_59)
                                return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_29268_29_226e54a991, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_29268_29_226e54a991), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                            value_60 = _roots.keep(value_46(value_35, value_37, value_39, value_41, value_43, value_45))
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_33, value_61)
                            _stmt_stack[-1].append(value_62)
                            raise _Return(value_62)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_16:
                        if value_16.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l8834_9296554949_62 = _roots.bind(_Cell(value_16.value))
                                _stmt_stack.append([])
                                try:
                                    value_64 = local_t2p_l8833_49ac3da458_13
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = local_t2p_l8834_9296554949_62.get()
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_65, value_67)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_69 = local_t2p_l8833_49ac3da458_13
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_70)
                                    _stmt_stack[-1].append(value_71)
                                    raise _Return(value_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        else:
                            raise
                except BaseException as value_16:
                    value_15 = value_16
                if not isinstance(value_15, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_15):
                            pass
                    except BaseException as value_16:
                        value_15 = value_16
                if value_15 is not None:
                    raise value_15
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_988f0bf161 = False
def fn_boot_1_script_src_mjs_t2p_async_28846_29_988f0bf161(state, local_t2p_l8871_f98436e6e1_0, local_t2p_l8872_27c61a065b_1, local_t2p_l8873_a7e19231b0_2, local_t2p_l8874_8db943d525_3, local_t2p_l8875_dd158a3dc7_4, local_t2p_l8876_9726f81576_5, local_t2p_l8877_1f2e182d56_6, local_t2p_l8878_badc95354f_7, local_t2p_l8879_ca41693f34_8, local_t2p_l8880_ea963a0e60_9, local_t2p_l8881_1885c36386_10, local_t2p_l8882_14f9d17991_11, local_t2p_l8883_74a1e500bb_12, local_t2p_l8884_b8af41915b_13, local_t2p_l8885_6e8aada529_14, local_t2p_l8886_59e1544c9d_15, local_t2p_l8887_63fdb81bfa_16, local_t2p_l8888_f2d3748432_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28846_29_988f0bf161"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_988f0bf161, unit_35b2ee1751ba, unit_73e301235121, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_988f0bf161:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_988f0bf161 = True
    with state._heap.frame(state, (local_t2p_l8871_f98436e6e1_0, local_t2p_l8872_27c61a065b_1, local_t2p_l8873_a7e19231b0_2, local_t2p_l8874_8db943d525_3, local_t2p_l8875_dd158a3dc7_4, local_t2p_l8876_9726f81576_5, local_t2p_l8877_1f2e182d56_6, local_t2p_l8878_badc95354f_7, local_t2p_l8879_ca41693f34_8, local_t2p_l8880_ea963a0e60_9, local_t2p_l8881_1885c36386_10, local_t2p_l8882_14f9d17991_11, local_t2p_l8883_74a1e500bb_12, local_t2p_l8884_b8af41915b_13, local_t2p_l8885_6e8aada529_14, local_t2p_l8886_59e1544c9d_15, local_t2p_l8887_63fdb81bfa_16, local_t2p_l8888_f2d3748432_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8888_f2d3748432_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    try:
                        value_21 = _Vector([], 0)
                        local_t2p_l8889_8d813e7197_21 = _roots.bind(_Cell(value_21))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = _roots.keep(local_t2p_l8889_8d813e7197_21)
                    value_24 = value_23
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l8888_f2d3748432_17.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l8871_f98436e6e1_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l8872_27c61a065b_1.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l8873_a7e19231b0_2.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l8874_8db943d525_3.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l8875_dd158a3dc7_4.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l8876_9726f81576_5.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l8877_1f2e182d56_6.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l8878_badc95354f_7.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l8879_ca41693f34_8.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l8880_ea963a0e60_9.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l8881_1885c36386_10.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l8882_14f9d17991_11.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l8883_74a1e500bb_12.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l8884_b8af41915b_13.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l8885_6e8aada529_14.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l8886_59e1544c9d_15.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l8887_63fdb81bfa_16.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                def value_65(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28846_29_be6a654b3d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_66 = capture0.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture1.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture2.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture3.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture4.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture5.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture6.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture7.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture8.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture9.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture10.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture11.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture12.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture13.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture14.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture15.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture16.get()
                        value_99 = _Cell(value_98)
                        return value_65(value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28846_29_be6a654b3d, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28846_29_be6a654b3d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_100 = _roots.keep(value_65(value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64))
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_101)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_method_2_d9260983ad = False
def fn_boot_1_script_src_mjs_t2p_async_method_2_d9260983ad(state, local_t2p_l9291_1e548695fc_0, local_t2p_l9292_d7f0b3b6ac_1, local_t2p_l9293_4c34d21d97_2, local_t2p_l9294_786c62a0dd_3, local_t2p_l9295_6f90c359ac_4, local_t2p_l9296_e918c2a0c2_5, local_t2p_l9297_eb6dbbdd84_6, local_t2p_l9298_a8df5d23ba_7, local_t2p_l9299_3f7b5718ec_8, local_t2p_l9300_ed10f2a5f7_9, local_t2p_l9301_85341629fb_10, local_t2p_l9302_88fe43a65b_11, local_t2p_l9303_03f8baecda_12, local_t2p_l9304_83b8fea438_13, local_t2p_l9305_f8829de7e8_14, local_t2p_l9306_2883f67704_15, local_t2p_l9307_af8b23156b_16, local_t2p_l9308_156e8402fb_17, local_t2p_l9309_bb0e13c891_18):
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_method_2_d9260983ad"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_method_2_d9260983ad, unit_06e791b0c2d8, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_method_2_d9260983ad:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_async_method_2_d9260983ad = True
    with state._heap.frame(state, (local_t2p_l9291_1e548695fc_0, local_t2p_l9292_d7f0b3b6ac_1, local_t2p_l9293_4c34d21d97_2, local_t2p_l9294_786c62a0dd_3, local_t2p_l9295_6f90c359ac_4, local_t2p_l9296_e918c2a0c2_5, local_t2p_l9297_eb6dbbdd84_6, local_t2p_l9298_a8df5d23ba_7, local_t2p_l9299_3f7b5718ec_8, local_t2p_l9300_ed10f2a5f7_9, local_t2p_l9301_85341629fb_10, local_t2p_l9302_88fe43a65b_11, local_t2p_l9303_03f8baecda_12, local_t2p_l9304_83b8fea438_13, local_t2p_l9305_f8829de7e8_14, local_t2p_l9306_2883f67704_15, local_t2p_l9307_af8b23156b_16, local_t2p_l9308_156e8402fb_17, local_t2p_l9309_bb0e13c891_18,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l9308_156e8402fb_17.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9309_bb0e13c891_18.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l9310_9927d1926c_24 = value_24
                _roots.scopes[-1].append(local_t2p_l9310_9927d1926c_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l9310_9927d1926c_24
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("@t2:async:28859:28862:parameterInput")
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l9309_bb0e13c891_18.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(0.0)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_29, value_30, value_35)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_37 = local_t2p_l9310_9927d1926c_24
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("row_28859")
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell("row")
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(True)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_38, value_39, value_40, value_41)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l9310_9927d1926c_24
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l9291_1e548695fc_0.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l9292_d7f0b3b6ac_1.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l9293_4c34d21d97_2.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l9294_786c62a0dd_3.get()
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = local_t2p_l9295_6f90c359ac_4.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l9296_e918c2a0c2_5.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l9297_eb6dbbdd84_6.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l9298_a8df5d23ba_7.get()
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = local_t2p_l9299_3f7b5718ec_8.get()
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = local_t2p_l9300_ed10f2a5f7_9.get()
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = local_t2p_l9301_85341629fb_10.get()
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = local_t2p_l9302_88fe43a65b_11.get()
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = local_t2p_l9303_03f8baecda_12.get()
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = local_t2p_l9304_83b8fea438_13.get()
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = local_t2p_l9305_f8829de7e8_14.get()
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = local_t2p_l9306_2883f67704_15.get()
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = local_t2p_l9307_af8b23156b_16.get()
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            def value_79(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                                def invoke(argument17):
                                    return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_28846_28_bcb9e68218(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                                def clone():
                                    value_80 = capture0.get()
                                    value_81 = _Cell(value_80)
                                    value_82 = capture1.get()
                                    value_83 = _Cell(value_82)
                                    value_84 = capture2.get()
                                    value_85 = _Cell(value_84)
                                    value_86 = capture3.get()
                                    value_87 = _Cell(value_86)
                                    value_88 = capture4.get()
                                    value_89 = _Cell(value_88)
                                    value_90 = capture5.get()
                                    value_91 = _Cell(value_90)
                                    value_92 = capture6.get()
                                    value_93 = _Cell(value_92)
                                    value_94 = capture7.get()
                                    value_95 = _Cell(value_94)
                                    value_96 = capture8.get()
                                    value_97 = _Cell(value_96)
                                    value_98 = capture9.get()
                                    value_99 = _Cell(value_98)
                                    value_100 = capture10.get()
                                    value_101 = _Cell(value_100)
                                    value_102 = capture11.get()
                                    value_103 = _Cell(value_102)
                                    value_104 = capture12.get()
                                    value_105 = _Cell(value_104)
                                    value_106 = capture13.get()
                                    value_107 = _Cell(value_106)
                                    value_108 = capture14.get()
                                    value_109 = _Cell(value_108)
                                    value_110 = capture15.get()
                                    value_111 = _Cell(value_110)
                                    value_112 = capture16.get()
                                    value_113 = _Cell(value_112)
                                    return value_79(value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113)
                                return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_28846_28_bcb9e68218, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_28846_28_bcb9e68218), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                            value_114 = _roots.keep(value_79(value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78))
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_44, value_115)
                            _stmt_stack[-1].append(value_116)
                            raise _Return(value_116)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_27:
                        if value_27.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l9311_0d7eb7fa99_116 = _roots.bind(_Cell(value_27.value))
                                _stmt_stack.append([])
                                try:
                                    value_118 = local_t2p_l9310_9927d1926c_24
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = local_t2p_l9311_0d7eb7fa99_116.get()
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_119, value_121)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_123 = local_t2p_l9310_9927d1926c_24
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_124)
                                    _stmt_stack[-1].append(value_125)
                                    raise _Return(value_125)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        else:
                            raise
                except BaseException as value_27:
                    value_26 = value_27
                if not isinstance(value_26, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_26):
                            pass
                    except BaseException as value_27:
                        value_26 = value_27
                if value_26 is not None:
                    raise value_26
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_d7590600c7 = False
def fn_boot_1_script_src_mjs_t2p_async_30394_31_d7590600c7(state, local_t2p_l9330_cda4d99a90_0, local_t2p_l9331_d0abc7ef93_1, local_t2p_l9332_3ebe42585f_2, local_t2p_l9333_21ab36bba2_3, local_t2p_l9334_28629a63b6_4, local_t2p_l9335_a36d7aefd6_5, local_t2p_l9336_1afba73ba2_6, local_t2p_l9337_10177eb7ce_7, local_t2p_l9338_ba94e39e4e_8, local_t2p_l9339_f9f72921d9_9, local_t2p_l9340_0cb725e9bf_10, local_t2p_l9341_b8872be853_11, local_t2p_l9342_2e2895979d_12, local_t2p_l9343_6d2a56c4c7_13, local_t2p_l9344_c283ec7c2b_14, local_t2p_l9345_86437bda7f_15, local_t2p_l9346_730ce153c9_16, local_t2p_l9347_08f796977e_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30394_31_d7590600c7"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_d7590600c7, unit_35b2ee1751ba, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_d7590600c7:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_d7590600c7 = True
    with state._heap.frame(state, (local_t2p_l9330_cda4d99a90_0, local_t2p_l9331_d0abc7ef93_1, local_t2p_l9332_3ebe42585f_2, local_t2p_l9333_21ab36bba2_3, local_t2p_l9334_28629a63b6_4, local_t2p_l9335_a36d7aefd6_5, local_t2p_l9336_1afba73ba2_6, local_t2p_l9337_10177eb7ce_7, local_t2p_l9338_ba94e39e4e_8, local_t2p_l9339_f9f72921d9_9, local_t2p_l9340_0cb725e9bf_10, local_t2p_l9341_b8872be853_11, local_t2p_l9342_2e2895979d_12, local_t2p_l9343_6d2a56c4c7_13, local_t2p_l9344_c283ec7c2b_14, local_t2p_l9345_86437bda7f_15, local_t2p_l9346_730ce153c9_16, local_t2p_l9347_08f796977e_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9347_08f796977e_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l9347_08f796977e_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l9330_cda4d99a90_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l9331_d0abc7ef93_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l9332_3ebe42585f_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l9333_21ab36bba2_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l9334_28629a63b6_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l9335_a36d7aefd6_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9336_1afba73ba2_6.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l9337_10177eb7ce_7.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l9338_ba94e39e4e_8.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l9339_f9f72921d9_9.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l9340_0cb725e9bf_10.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l9341_b8872be853_11.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l9342_2e2895979d_12.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l9343_6d2a56c4c7_13.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l9344_c283ec7c2b_14.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l9345_86437bda7f_15.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l9346_730ce153c9_16.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_30394_30_99a8ca45e0(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture2.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture3.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture4.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture5.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture6.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture7.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture8.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture9.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture10.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture11.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture12.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture13.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture14.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture15.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture16.get()
                        value_93 = _Cell(value_92)
                        return value_59(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_30394_30_99a8ca45e0, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_30394_30_99a8ca45e0), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_94 = _roots.keep(value_59(value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58))
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_20, value_24, value_95)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_4f996ec999 = False
def fn_boot_1_script_src_mjs_t2p_async_30394_31_4f996ec999(state, local_t2p_l9374_96f3dbb46d_0, local_t2p_l9375_41e66e7521_1, local_t2p_l9376_7452cb221f_2, local_t2p_l9377_ce864668a2_3, local_t2p_l9378_9405defc16_4, local_t2p_l9379_13c95afd89_5, local_t2p_l9380_edd2bb942e_6, local_t2p_l9381_abab797461_7, local_t2p_l9382_7b69abb03f_8, local_t2p_l9383_733366895c_9, local_t2p_l9384_aea3460940_10, local_t2p_l9385_62d075e9e6_11, local_t2p_l9386_1d73256795_12, local_t2p_l9387_5f4281d26f_13, local_t2p_l9388_6f33e457a0_14, local_t2p_l9389_e90ef48aa0_15, local_t2p_l9390_8e6dcef773_16, local_t2p_l9391_e08bbde2fe_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30394_31_4f996ec999"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_4f996ec999, unit_2a1fc5025fbf, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_4f996ec999:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_4f996ec999 = True
    with state._heap.frame(state, (local_t2p_l9374_96f3dbb46d_0, local_t2p_l9375_41e66e7521_1, local_t2p_l9376_7452cb221f_2, local_t2p_l9377_ce864668a2_3, local_t2p_l9378_9405defc16_4, local_t2p_l9379_13c95afd89_5, local_t2p_l9380_edd2bb942e_6, local_t2p_l9381_abab797461_7, local_t2p_l9382_7b69abb03f_8, local_t2p_l9383_733366895c_9, local_t2p_l9384_aea3460940_10, local_t2p_l9385_62d075e9e6_11, local_t2p_l9386_1d73256795_12, local_t2p_l9387_5f4281d26f_13, local_t2p_l9388_6f33e457a0_14, local_t2p_l9389_e90ef48aa0_15, local_t2p_l9390_8e6dcef773_16, local_t2p_l9391_e08bbde2fe_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9391_e08bbde2fe_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l9391_e08bbde2fe_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l9374_96f3dbb46d_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l9375_41e66e7521_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l9376_7452cb221f_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l9377_ce864668a2_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l9378_9405defc16_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l9379_13c95afd89_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9380_edd2bb942e_6.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l9381_abab797461_7.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l9382_7b69abb03f_8.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l9383_733366895c_9.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l9384_aea3460940_10.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l9385_62d075e9e6_11.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l9386_1d73256795_12.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l9387_5f4281d26f_13.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l9388_6f33e457a0_14.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l9389_e90ef48aa0_15.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l9390_8e6dcef773_16.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_30394_31_881d1182e8(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture2.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture3.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture4.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture5.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture6.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture7.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture8.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture9.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture10.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture11.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture12.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture13.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture14.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture15.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture16.get()
                        value_93 = _Cell(value_92)
                        return value_59(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_30394_31_881d1182e8, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_30394_31_881d1182e8), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_94 = _roots.keep(value_59(value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58))
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_20, value_24, value_95)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_40c6cf7b40 = False
def fn_boot_1_script_src_mjs_t2p_async_30394_31_40c6cf7b40(state, local_t2p_l9563_9324675532_0, local_t2p_l9564_f4a64a3fcc_1, local_t2p_l9565_93804b041a_2, local_t2p_l9566_8d5e09b927_3, local_t2p_l9567_1da2004c57_4, local_t2p_l9568_f6f55f77b4_5, local_t2p_l9569_15c89a0bcf_6, local_t2p_l9570_4105ebc12d_7, local_t2p_l9571_347dc07a9b_8, local_t2p_l9572_f641a6989f_9, local_t2p_l9573_3950298219_10, local_t2p_l9574_6b351eaf17_11, local_t2p_l9575_dd658a1fb2_12, local_t2p_l9576_31d2a73af7_13, local_t2p_l9577_124fcbd474_14, local_t2p_l9578_10caaafc77_15, local_t2p_l9579_e1aa74a073_16, local_t2p_l9580_d8c1175347_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30394_31_40c6cf7b40"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_40c6cf7b40, unit_2a1fc5025fbf, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_40c6cf7b40:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_30394_31_40c6cf7b40 = True
    with state._heap.frame(state, (local_t2p_l9563_9324675532_0, local_t2p_l9564_f4a64a3fcc_1, local_t2p_l9565_93804b041a_2, local_t2p_l9566_8d5e09b927_3, local_t2p_l9567_1da2004c57_4, local_t2p_l9568_f6f55f77b4_5, local_t2p_l9569_15c89a0bcf_6, local_t2p_l9570_4105ebc12d_7, local_t2p_l9571_347dc07a9b_8, local_t2p_l9572_f641a6989f_9, local_t2p_l9573_3950298219_10, local_t2p_l9574_6b351eaf17_11, local_t2p_l9575_dd658a1fb2_12, local_t2p_l9576_31d2a73af7_13, local_t2p_l9577_124fcbd474_14, local_t2p_l9578_10caaafc77_15, local_t2p_l9579_e1aa74a073_16, local_t2p_l9580_d8c1175347_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9580_d8c1175347_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l9580_d8c1175347_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_20, value_24, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l9580_d8c1175347_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l9563_9324675532_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l9564_f4a64a3fcc_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l9565_93804b041a_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l9566_8d5e09b927_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9567_1da2004c57_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l9568_f6f55f77b4_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l9569_15c89a0bcf_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l9570_4105ebc12d_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l9571_347dc07a9b_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l9572_f641a6989f_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l9573_3950298219_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l9574_6b351eaf17_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l9575_dd658a1fb2_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l9576_31d2a73af7_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l9577_124fcbd474_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l9578_10caaafc77_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l9579_e1aa74a073_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_30394_31_881d1182e8(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_30394_31_881d1182e8, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_30394_31_881d1182e8), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_7a654575b2 = False
def fn_boot_1_script_src_mjs_t2p_async_30394_30_7a654575b2(state, local_t2p_l9769_c4fa0fa18c_0, local_t2p_l9770_deafe5c604_1, local_t2p_l9771_7224802c1d_2, local_t2p_l9772_20fd3d877c_3, local_t2p_l9773_92bdf34dfe_4, local_t2p_l9774_ec9818bdb9_5, local_t2p_l9775_25ed6fb8b7_6, local_t2p_l9776_2e6d505ebc_7, local_t2p_l9777_a4b71ba8ba_8, local_t2p_l9778_9fe889e0e9_9, local_t2p_l9779_487c66c7be_10, local_t2p_l9780_76143c7b82_11, local_t2p_l9781_67d1aea6da_12, local_t2p_l9782_62e71d0281_13, local_t2p_l9783_26704eb6eb_14, local_t2p_l9784_1ac35565d4_15, local_t2p_l9785_6348396566_16, local_t2p_l9786_da2b75cd23_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30394_30_7a654575b2"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_7a654575b2, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_eded15fa1b8d, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_7a654575b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_7a654575b2 = True
    with state._heap.frame(state, (local_t2p_l9769_c4fa0fa18c_0, local_t2p_l9770_deafe5c604_1, local_t2p_l9771_7224802c1d_2, local_t2p_l9772_20fd3d877c_3, local_t2p_l9773_92bdf34dfe_4, local_t2p_l9774_ec9818bdb9_5, local_t2p_l9775_25ed6fb8b7_6, local_t2p_l9776_2e6d505ebc_7, local_t2p_l9777_a4b71ba8ba_8, local_t2p_l9778_9fe889e0e9_9, local_t2p_l9779_487c66c7be_10, local_t2p_l9780_76143c7b82_11, local_t2p_l9781_67d1aea6da_12, local_t2p_l9782_62e71d0281_13, local_t2p_l9783_26704eb6eb_14, local_t2p_l9784_1ac35565d4_15, local_t2p_l9785_6348396566_16, local_t2p_l9786_da2b75cd23_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9786_da2b75cd23_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l9786_da2b75cd23_17.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell("loadCache")
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                                _stmt_stack[-1].append(value_26)
                                local_t2p_l9787_d835d58847_26 = value_26
                                _roots.scopes[-1].append(local_t2p_l9787_d835d58847_26)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l9787_d835d58847_26
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = "has"
                                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                                _stmt_stack[-1].append(value_33)
                                local_t2p_l9788_7c5980a6d3_33 = value_33
                                _roots.scopes[-1].append(local_t2p_l9788_7c5980a6d3_33)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_35 = local_t2p_l9787_d835d58847_26
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l9788_7c5980a6d3_33
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                                _stmt_stack[-1].append(value_39)
                                local_t2p_l9789_1cdde549d6_39 = value_39
                                _roots.scopes[-1].append(local_t2p_l9789_1cdde549d6_39)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_41 = local_t2p_l9789_1cdde549d6_39
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l9787_d835d58847_26
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l9788_7c5980a6d3_33
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l9786_da2b75cd23_17.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell("id_30773")
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_48, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _roots.keep(_Vector([value_51], 1))
                                    local_t2p_l9790_22bc2a6cae_52 = _roots.bind(_Cell(value_52))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_54 = _roots.keep(local_t2p_l9790_22bc2a6cae_52)
                                value_55 = value_54
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_42, value_44, value_46, value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = value_57
                        local_t2p_l9791_49385a17cf_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l9791_49385a17cf_58)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = local_t2p_l9791_49385a17cf_58
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_61)
                    if value_62:
                        value_64 = local_t2p_l9791_49385a17cf_58
                        value_63 = value_64
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_65 = local_t2p_l9786_da2b75cd23_17.get()
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = _Cell(value_65)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = _Cell(value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _Cell("factories")
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_68, value_69)
                                        _stmt_stack[-1].append(value_70)
                                        local_t2p_l9792_dfd6582b4b_70 = value_70
                                        _roots.scopes[-1].append(local_t2p_l9792_dfd6582b4b_70)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_72 = local_t2p_l9792_dfd6582b4b_70
                                        value_73 = _Cell(value_72)
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = "has"
                                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_73, value_76)
                                        _stmt_stack[-1].append(value_77)
                                        local_t2p_l9793_65d8387f02_77 = value_77
                                        _roots.scopes[-1].append(local_t2p_l9793_65d8387f02_77)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_79 = local_t2p_l9792_dfd6582b4b_70
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = local_t2p_l9793_65d8387f02_77
                                        value_82 = _Cell(value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_80, value_82)
                                        _stmt_stack[-1].append(value_83)
                                        local_t2p_l9794_a914788679_83 = value_83
                                        _roots.scopes[-1].append(local_t2p_l9794_a914788679_83)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_85 = local_t2p_l9794_a914788679_83
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = local_t2p_l9792_dfd6582b4b_70
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = local_t2p_l9793_65d8387f02_77
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_91 = local_t2p_l9786_da2b75cd23_17.get()
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = _Cell(value_91)
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = _Cell("id_30773")
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_92, value_93)
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = _Cell(value_94)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = _roots.keep(_Vector([value_95], 1))
                                            local_t2p_l9795_4b83474a23_96 = _roots.bind(_Cell(value_96))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_98 = _roots.keep(local_t2p_l9795_4b83474a23_96)
                                        value_99 = value_98
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_86, value_88, value_90, value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = value_101
                                local_t2p_l9796_af8b4af8c9_102 = value_102
                                _roots.scopes[-1].append(local_t2p_l9796_af8b4af8c9_102)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_104 = local_t2p_l9796_af8b4af8c9_102
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_105)
                            if value_106:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_108 = local_t2p_l9786_da2b75cd23_17.get()
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = _Cell(value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_109)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = _Cell(value_110)
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = _Cell("graphRows")
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_111, value_112)
                                        _stmt_stack[-1].append(value_113)
                                        local_t2p_l9797_14f53df20c_113 = value_113
                                        _roots.scopes[-1].append(local_t2p_l9797_14f53df20c_113)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_115 = local_t2p_l9797_14f53df20c_113
                                        value_116 = _Cell(value_115)
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = "has"
                                        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_117,))
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = _Cell(value_118)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_116, value_119)
                                        _stmt_stack[-1].append(value_120)
                                        local_t2p_l9798_e64dfe485d_120 = value_120
                                        _roots.scopes[-1].append(local_t2p_l9798_e64dfe485d_120)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_122 = local_t2p_l9797_14f53df20c_113
                                        value_123 = _Cell(value_122)
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = local_t2p_l9798_e64dfe485d_120
                                        value_125 = _Cell(value_124)
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_123, value_125)
                                        _stmt_stack[-1].append(value_126)
                                        local_t2p_l9799_4f82787447_126 = value_126
                                        _roots.scopes[-1].append(local_t2p_l9799_4f82787447_126)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_128 = local_t2p_l9799_4f82787447_126
                                    value_129 = _Cell(value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = local_t2p_l9797_14f53df20c_113
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = local_t2p_l9798_e64dfe485d_120
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_134 = local_t2p_l9786_da2b75cd23_17.get()
                                            _stmt_stack[-1].append(value_134)
                                            value_135 = _Cell(value_134)
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = _Cell("id_30773")
                                            _stmt_stack[-1].append(value_136)
                                            value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_135, value_136)
                                            _stmt_stack[-1].append(value_137)
                                            value_138 = _Cell(value_137)
                                            _stmt_stack[-1].append(value_138)
                                            value_139 = _roots.keep(_Vector([value_138], 1))
                                            local_t2p_l9800_690ab61bbe_139 = _roots.bind(_Cell(value_139))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_141 = _roots.keep(local_t2p_l9800_690ab61bbe_139)
                                        value_142 = value_141
                                    value_143 = _Cell(value_142)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_129, value_131, value_133, value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = value_144
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_146)
                                value_148 = not (value_147)
                                value_149 = value_148
                                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_149,))
                                _stmt_stack[-1].append(value_150)
                                value_107 = value_150
                            else:
                                value_151 = local_t2p_l9796_af8b4af8c9_102
                                value_107 = value_151
                            value_152 = _roots.keep(value_107)
                        value_63 = value_152
                    value_153 = _roots.keep(value_63)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_154)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_156 = local_t2p_l9786_da2b75cd23_17.get()
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = local_t2p_l9769_c4fa0fa18c_0.get()
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = local_t2p_l9770_deafe5c604_1.get()
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = local_t2p_l9771_7224802c1d_2.get()
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = local_t2p_l9772_20fd3d877c_3.get()
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = local_t2p_l9773_92bdf34dfe_4.get()
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = local_t2p_l9774_ec9818bdb9_5.get()
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = local_t2p_l9775_25ed6fb8b7_6.get()
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = local_t2p_l9776_2e6d505ebc_7.get()
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = local_t2p_l9777_a4b71ba8ba_8.get()
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = local_t2p_l9778_9fe889e0e9_9.get()
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(value_176)
                _stmt_stack[-1].append(value_177)
                value_178 = local_t2p_l9779_487c66c7be_10.get()
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = local_t2p_l9780_76143c7b82_11.get()
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = local_t2p_l9781_67d1aea6da_12.get()
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = local_t2p_l9782_62e71d0281_13.get()
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = local_t2p_l9783_26704eb6eb_14.get()
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = local_t2p_l9784_1ac35565d4_15.get()
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = local_t2p_l9785_6348396566_16.get()
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                def value_192(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_30394_30_416782e71a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_193 = capture0.get()
                        value_194 = _Cell(value_193)
                        value_195 = capture1.get()
                        value_196 = _Cell(value_195)
                        value_197 = capture2.get()
                        value_198 = _Cell(value_197)
                        value_199 = capture3.get()
                        value_200 = _Cell(value_199)
                        value_201 = capture4.get()
                        value_202 = _Cell(value_201)
                        value_203 = capture5.get()
                        value_204 = _Cell(value_203)
                        value_205 = capture6.get()
                        value_206 = _Cell(value_205)
                        value_207 = capture7.get()
                        value_208 = _Cell(value_207)
                        value_209 = capture8.get()
                        value_210 = _Cell(value_209)
                        value_211 = capture9.get()
                        value_212 = _Cell(value_211)
                        value_213 = capture10.get()
                        value_214 = _Cell(value_213)
                        value_215 = capture11.get()
                        value_216 = _Cell(value_215)
                        value_217 = capture12.get()
                        value_218 = _Cell(value_217)
                        value_219 = capture13.get()
                        value_220 = _Cell(value_219)
                        value_221 = capture14.get()
                        value_222 = _Cell(value_221)
                        value_223 = capture15.get()
                        value_224 = _Cell(value_223)
                        value_225 = capture16.get()
                        value_226 = _Cell(value_225)
                        return value_192(value_194, value_196, value_198, value_200, value_202, value_204, value_206, value_208, value_210, value_212, value_214, value_216, value_218, value_220, value_222, value_224, value_226)
                    return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_30394_30_416782e71a, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_30394_30_416782e71a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_227 = _roots.keep(value_192(value_159, value_161, value_163, value_165, value_167, value_169, value_171, value_173, value_175, value_177, value_179, value_181, value_183, value_185, value_187, value_189, value_191))
                value_228 = _Cell(value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_157, value_228)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_c7e76f8500 = False
def fn_boot_1_script_src_mjs_t2p_async_30394_30_c7e76f8500(state, local_t2p_l10166_5508d5039c_0, local_t2p_l10167_07831111ae_1, local_t2p_l10168_668373531d_2, local_t2p_l10169_c208222c23_3, local_t2p_l10170_71db39effc_4, local_t2p_l10171_9b4ce2eb2c_5, local_t2p_l10172_1b776b58f9_6, local_t2p_l10173_ea172b3882_7, local_t2p_l10174_695f76111f_8, local_t2p_l10175_1f3c8fd6c7_9, local_t2p_l10176_2a3800ef30_10, local_t2p_l10177_e02f53e33b_11, local_t2p_l10178_e724f2d659_12, local_t2p_l10179_5bd13156b2_13, local_t2p_l10180_4ce492e25c_14, local_t2p_l10181_acd71efc4c_15, local_t2p_l10182_656cee1f70_16, local_t2p_l10183_9814518a3f_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30394_30_c7e76f8500"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_c7e76f8500, unit_8312887ac02f, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_c7e76f8500:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_c7e76f8500 = True
    with state._heap.frame(state, (local_t2p_l10166_5508d5039c_0, local_t2p_l10167_07831111ae_1, local_t2p_l10168_668373531d_2, local_t2p_l10169_c208222c23_3, local_t2p_l10170_71db39effc_4, local_t2p_l10171_9b4ce2eb2c_5, local_t2p_l10172_1b776b58f9_6, local_t2p_l10173_ea172b3882_7, local_t2p_l10174_695f76111f_8, local_t2p_l10175_1f3c8fd6c7_9, local_t2p_l10176_2a3800ef30_10, local_t2p_l10177_e02f53e33b_11, local_t2p_l10178_e724f2d659_12, local_t2p_l10179_5bd13156b2_13, local_t2p_l10180_4ce492e25c_14, local_t2p_l10181_acd71efc4c_15, local_t2p_l10182_656cee1f70_16, local_t2p_l10183_9814518a3f_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10183_9814518a3f_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("cycleStart_30444")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l10183_9814518a3f_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l10183_9814518a3f_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l10166_5508d5039c_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l10167_07831111ae_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l10168_668373531d_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l10169_c208222c23_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l10170_71db39effc_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l10171_9b4ce2eb2c_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l10172_1b776b58f9_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l10173_ea172b3882_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l10174_695f76111f_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l10175_1f3c8fd6c7_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l10176_2a3800ef30_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l10177_e02f53e33b_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l10178_e724f2d659_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l10179_5bd13156b2_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l10180_4ce492e25c_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l10181_acd71efc4c_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l10182_656cee1f70_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_30394_30_58d6362768(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_30394_30_58d6362768, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_30394_30_58d6362768), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_31229_31_f968093c02 = False
def fn_boot_1_script_src_mjs_t2p_async_31229_31_f968093c02(state, local_t2p_l10686_57a2b9c1fc_0, local_t2p_l10687_ec0ba5828f_1, local_t2p_l10688_c39fb5ddbe_2, local_t2p_l10689_699abf3e99_3, local_t2p_l10690_4fa2f5a02d_4, local_t2p_l10691_ab25558f48_5, local_t2p_l10692_d4c21376f5_6, local_t2p_l10693_b7139744e9_7, local_t2p_l10694_64affb863a_8, local_t2p_l10695_7d82067fed_9, local_t2p_l10696_8a4ea89fb0_10, local_t2p_l10697_c492f8c835_11, local_t2p_l10698_94800eb19a_12, local_t2p_l10699_1c48fd631c_13, local_t2p_l10700_81d6a7465f_14, local_t2p_l10701_06954157d2_15, local_t2p_l10702_02c9ba91ae_16, local_t2p_l10703_c336940f6f_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_31229_31_f968093c02"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_31229_31_f968093c02, unit_969820d42421, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_31229_31_f968093c02:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_31229_31_f968093c02 = True
    with state._heap.frame(state, (local_t2p_l10686_57a2b9c1fc_0, local_t2p_l10687_ec0ba5828f_1, local_t2p_l10688_c39fb5ddbe_2, local_t2p_l10689_699abf3e99_3, local_t2p_l10690_4fa2f5a02d_4, local_t2p_l10691_ab25558f48_5, local_t2p_l10692_d4c21376f5_6, local_t2p_l10693_b7139744e9_7, local_t2p_l10694_64affb863a_8, local_t2p_l10695_7d82067fed_9, local_t2p_l10696_8a4ea89fb0_10, local_t2p_l10697_c492f8c835_11, local_t2p_l10698_94800eb19a_12, local_t2p_l10699_1c48fd631c_13, local_t2p_l10700_81d6a7465f_14, local_t2p_l10701_06954157d2_15, local_t2p_l10702_02c9ba91ae_16, local_t2p_l10703_c336940f6f_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10703_c336940f6f_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("open_31268")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l10703_c336940f6f_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l10703_c336940f6f_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l10686_57a2b9c1fc_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l10687_ec0ba5828f_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l10688_c39fb5ddbe_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l10689_699abf3e99_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l10690_4fa2f5a02d_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l10691_ab25558f48_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l10692_d4c21376f5_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l10693_b7139744e9_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l10694_64affb863a_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l10695_7d82067fed_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l10696_8a4ea89fb0_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l10697_c492f8c835_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l10698_94800eb19a_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l10699_1c48fd631c_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l10700_81d6a7465f_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l10701_06954157d2_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l10702_02c9ba91ae_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_31229_31_664f686af5(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_31229_31_664f686af5, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_31229_31_664f686af5), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_fn_33033____b35908d287 = False
def fn_boot_1_script_src_mjs_t2p_fn_33033____b35908d287(state, local_t2p_l11003_d7ce5a58dd_0, local_t2p_l11004_5d8375a6b9_1, local_t2p_l11005_dee5a66a2b_2, local_t2p_l11006_5e6e416ddb_3, local_t2p_l11007_3ac8785889_4, local_t2p_l11008_ee962d6653_5, local_t2p_l11009_8f2b4f3fd8_6):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_33033____b35908d287"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_33033____b35908d287, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_33033____b35908d287:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_fn_33033____b35908d287 = True
    with state._heap.frame(state, (local_t2p_l11003_d7ce5a58dd_0, local_t2p_l11004_5d8375a6b9_1, local_t2p_l11005_dee5a66a2b_2, local_t2p_l11006_5e6e416ddb_3, local_t2p_l11007_3ac8785889_4, local_t2p_l11008_ee962d6653_5, local_t2p_l11009_8f2b4f3fd8_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("exports")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l11010_cece93e078_10 = value_10
                _roots.scopes[-1].append(local_t2p_l11010_cece93e078_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l11010_cece93e078_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l11004_5d8375a6b9_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    try:
                        value_20 = local_t2p_l11009_8f2b4f3fd8_6.get()
                        value_21 = _Cell(value_20)
                        value_22 = _Vector([value_21], 1)
                        local_t2p_l11011_f2e504417f_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l11011_f2e504417f_22)
                    value_25 = value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("resolve")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(True)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_26, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l11005_dee5a66a2b_2.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                with _roots.heap.scope_context:
                    try:
                        value_38 = local_t2p_l11009_8f2b4f3fd8_6.get()
                        value_39 = _Cell(value_38)
                        value_40 = _Vector([value_39], 1)
                        local_t2p_l11012_8eb7089f3d_40 = _roots.bind(_Cell(value_40))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = _roots.keep(local_t2p_l11012_8eb7089f3d_40)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("recordEdge")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(True)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_35, value_37, value_44, value_45, value_46)
                _stmt_stack[-1].append(value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l11010_cece93e078_10
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_49)
                _stmt_stack[-1].append(value_50)
                _roots.operands[0].append(value_50)
                return value_50
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_51)
                return value_51
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_895d0592a4 = False
def fn_boot_1_script_src_mjs_t2p_async_33169_33_895d0592a4(state, local_t2p_l11079_085adc1639_0, local_t2p_l11080_25cb45869c_1, local_t2p_l11081_be37285e1b_2, local_t2p_l11082_c2afec0379_3, local_t2p_l11083_cc0b753c61_4, local_t2p_l11084_3f233e93fe_5, local_t2p_l11085_9a77cf42d7_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33169_33_895d0592a4"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_895d0592a4, unit_969820d42421, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_895d0592a4:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_a as unit_969820d42421
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_895d0592a4 = True
    with state._heap.frame(state, (local_t2p_l11079_085adc1639_0, local_t2p_l11080_25cb45869c_1, local_t2p_l11081_be37285e1b_2, local_t2p_l11082_c2afec0379_3, local_t2p_l11083_cc0b753c61_4, local_t2p_l11084_3f233e93fe_5, local_t2p_l11085_9a77cf42d7_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l11085_9a77cf42d7_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l11085_9a77cf42d7_6.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l11086_b91753d4ae_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l11086_b91753d4ae_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l11086_b91753d4ae_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "importChunk"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l11087_1b9ee65861_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l11087_1b9ee65861_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l11086_b91753d4ae_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l11087_1b9ee65861_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l11088_b0ef432f45_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l11088_b0ef432f45_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l11088_b0ef432f45_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l11086_b91753d4ae_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l11087_1b9ee65861_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l11082_c2afec0379_3.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l11085_9a77cf42d7_6.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell("fileName_33294")
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_36, value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l11085_9a77cf42d7_6.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell("preload_33438")
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_41, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _roots.keep(_Vector([value_34, value_39, value_44], 3))
                            local_t2p_l11089_c120bb55a6_45 = _roots.bind(_Cell(value_45))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_47 = _roots.keep(local_t2p_l11089_c120bb55a6_45)
                        value_48 = value_47
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_28, value_30, value_32, value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = value_50
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_9, value_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l11085_9a77cf42d7_6.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l11079_085adc1639_0.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l11080_25cb45869c_1.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l11081_be37285e1b_2.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l11082_c2afec0379_3.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l11083_cc0b753c61_4.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l11084_3f233e93fe_5.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                def value_68(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_33169_33_bb4e93cc27(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_69 = capture0.get()
                        value_70 = _storage._copy_e18b50ad06c684(value_69, True)
                        value_71 = _Cell(value_70)
                        value_72 = capture1.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture2.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture3.get()
                        value_77 = _storage._copy_e18b50ad06c684(value_76, True)
                        value_78 = _Cell(value_77)
                        value_79 = capture4.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture5.get()
                        value_82 = _Cell(value_81)
                        return value_68(value_71, value_73, value_75, value_78, value_80, value_82)
                    return _Function(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_33169_33_bb4e93cc27, invoke, clone, state._function_code(unit_969820d42421.fn_boot_1_script_src_mjs_t2p_async_33169_33_bb4e93cc27), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_83 = _roots.keep(value_68(value_57, value_59, value_61, value_63, value_65, value_67))
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_55, value_84)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_c34863e05c = False
def fn_boot_1_script_src_mjs_t2p_async_33169_33_c34863e05c(state, local_t2p_l11189_e1bbf56155_0, local_t2p_l11190_759efc6a9b_1, local_t2p_l11191_2fa0bad42b_2, local_t2p_l11192_edf545c8b9_3, local_t2p_l11193_3a33a9b3b3_4, local_t2p_l11194_b265d88584_5, local_t2p_l11195_02f6e5dd62_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33169_33_c34863e05c"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_c34863e05c, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_c34863e05c:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_c34863e05c = True
    with state._heap.frame(state, (local_t2p_l11189_e1bbf56155_0, local_t2p_l11190_759efc6a9b_1, local_t2p_l11191_2fa0bad42b_2, local_t2p_l11192_edf545c8b9_3, local_t2p_l11193_3a33a9b3b3_4, local_t2p_l11194_b265d88584_5, local_t2p_l11195_02f6e5dd62_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l11195_02f6e5dd62_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l11195_02f6e5dd62_6.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l11189_e1bbf56155_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l11190_759efc6a9b_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l11191_2fa0bad42b_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l11192_edf545c8b9_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l11193_3a33a9b3b3_4.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l11194_b265d88584_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_33169_33_93c7a982f8(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture2.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture3.get()
                        value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                        value_36 = _Cell(value_35)
                        value_37 = capture4.get()
                        value_38 = _Cell(value_37)
                        value_39 = capture5.get()
                        value_40 = _Cell(value_39)
                        return value_26(value_29, value_31, value_33, value_36, value_38, value_40)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_33169_33_93c7a982f8, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_33169_33_93c7a982f8), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_41 = _roots.keep(value_26(value_15, value_17, value_19, value_21, value_23, value_25))
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_9, value_13, value_42)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_arrow_33_4a462a46ac = False
def fn_boot_1_script_src_mjs_t2p_async_arrow_33_4a462a46ac(state, local_t2p_l11267_14fdad0ebb_0, local_t2p_l11268_2477662d20_1, local_t2p_l11269_9685cff30a_2, local_t2p_l11270_588752fd64_3, local_t2p_l11271_d27ca19e89_4, local_t2p_l11272_eb3f91e622_5, local_t2p_l11273_408898725e_6, local_t2p_l11274_7e47ccbcbc_7):
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_arrow_33_4a462a46ac"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_arrow_33_4a462a46ac, unit_a1c2deaa9dde, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_arrow_33_4a462a46ac:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_async_arrow_33_4a462a46ac = True
    with state._heap.frame(state, (local_t2p_l11267_14fdad0ebb_0, local_t2p_l11268_2477662d20_1, local_t2p_l11269_9685cff30a_2, local_t2p_l11270_588752fd64_3, local_t2p_l11271_d27ca19e89_4, local_t2p_l11272_eb3f91e622_5, local_t2p_l11273_408898725e_6, local_t2p_l11274_7e47ccbcbc_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l11267_14fdad0ebb_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l11274_7e47ccbcbc_7.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_10, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l11275_b044c08e33_13 = value_13
                _roots.scopes[-1].append(local_t2p_l11275_b044c08e33_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l11275_b044c08e33_13
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell("@t2:async:33175:33179:parameterInput")
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l11274_7e47ccbcbc_7.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(0.0)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_18, value_19, value_24)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_26 = local_t2p_l11275_b044c08e33_13
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell("@t2:async:33180:33187:parameterInput")
                            _stmt_stack[-1].append(value_28)
                            value_29 = local_t2p_l11274_7e47ccbcbc_7.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(1.0)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_30, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_27, value_28, value_33)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_35 = local_t2p_l11275_b044c08e33_13
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell("spec_33175")
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("spec")
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(True)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_36, value_37, value_38, value_39)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_41 = local_t2p_l11275_b044c08e33_13
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell("options_33180")
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell("options")
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(True)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_42, value_43, value_44, value_45)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l11275_b044c08e33_13
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l11267_14fdad0ebb_0.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l11268_2477662d20_1.get()
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = local_t2p_l11269_9685cff30a_2.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l11270_588752fd64_3.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l11271_d27ca19e89_4.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l11272_eb3f91e622_5.get()
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            def value_61(capture0, capture1, capture2, capture3, capture4, capture5):
                                def invoke(argument6):
                                    return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_33169_33_f870f225a8(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                                def clone():
                                    value_62 = capture0.get()
                                    value_63 = _storage._copy_e18b50ad06c684(value_62, True)
                                    value_64 = _Cell(value_63)
                                    value_65 = capture1.get()
                                    value_66 = _Cell(value_65)
                                    value_67 = capture2.get()
                                    value_68 = _Cell(value_67)
                                    value_69 = capture3.get()
                                    value_70 = _storage._copy_e18b50ad06c684(value_69, True)
                                    value_71 = _Cell(value_70)
                                    value_72 = capture4.get()
                                    value_73 = _Cell(value_72)
                                    value_74 = capture5.get()
                                    value_75 = _Cell(value_74)
                                    return value_61(value_64, value_66, value_68, value_71, value_73, value_75)
                                return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_33169_33_f870f225a8, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_33169_33_f870f225a8), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                            value_76 = _roots.keep(value_61(value_50, value_52, value_54, value_56, value_58, value_60))
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_48, value_77)
                            _stmt_stack[-1].append(value_78)
                            raise _Return(value_78)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_16:
                        if value_16.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l11276_66f723b015_78 = _roots.bind(_Cell(value_16.value))
                                _stmt_stack.append([])
                                try:
                                    value_80 = local_t2p_l11275_b044c08e33_13
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = local_t2p_l11276_66f723b015_78.get()
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_81, value_83)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_85 = local_t2p_l11275_b044c08e33_13
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_86)
                                    _stmt_stack[-1].append(value_87)
                                    raise _Return(value_87)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                        else:
                            raise
                except BaseException as value_16:
                    value_15 = value_16
                if not isinstance(value_15, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_15):
                            pass
                    except BaseException as value_16:
                        value_15 = value_16
                if value_15 is not None:
                    raise value_15
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_33636_34_785a6a340a = False
def fn_boot_1_script_src_mjs_t2p_async_33636_34_785a6a340a(state, local_t2p_l11537_1298b55818_0, local_t2p_l11538_34f188654a_1, local_t2p_l11539_8abb15a86b_2, local_t2p_l11540_55e94a7b6c_3, local_t2p_l11541_1c5bb0d99e_4, local_t2p_l11542_3fba07239f_5, local_t2p_l11543_4b0e93dbd4_6, local_t2p_l11544_2883685e5e_7, local_t2p_l11545_caf3a5f4b2_8, local_t2p_l11546_c4efed110e_9, local_t2p_l11547_27f34bbda0_10, local_t2p_l11548_0eaba0be90_11, local_t2p_l11549_a6251507bb_12, local_t2p_l11550_367d237e5d_13, local_t2p_l11551_32c8742c58_14, local_t2p_l11552_4f0f2695a3_15, local_t2p_l11553_9574141422_16, local_t2p_l11554_dd3208d2c6_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33636_34_785a6a340a"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33636_34_785a6a340a, unit_4546ae49b926, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33636_34_785a6a340a:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_33636_34_785a6a340a = True
    with state._heap.frame(state, (local_t2p_l11537_1298b55818_0, local_t2p_l11538_34f188654a_1, local_t2p_l11539_8abb15a86b_2, local_t2p_l11540_55e94a7b6c_3, local_t2p_l11541_1c5bb0d99e_4, local_t2p_l11542_3fba07239f_5, local_t2p_l11543_4b0e93dbd4_6, local_t2p_l11544_2883685e5e_7, local_t2p_l11545_caf3a5f4b2_8, local_t2p_l11546_c4efed110e_9, local_t2p_l11547_27f34bbda0_10, local_t2p_l11548_0eaba0be90_11, local_t2p_l11549_a6251507bb_12, local_t2p_l11550_367d237e5d_13, local_t2p_l11551_32c8742c58_14, local_t2p_l11552_4f0f2695a3_15, local_t2p_l11553_9574141422_16, local_t2p_l11554_dd3208d2c6_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11554_dd3208d2c6_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("Promise")
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(True)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l11555_854329ba19_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l11555_854329ba19_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l11555_854329ba19_23
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = "all"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l11556_66d34e5174_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l11556_66d34e5174_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l11555_854329ba19_23
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l11556_66d34e5174_30
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l11557_d2942e06a5_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l11557_d2942e06a5_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = local_t2p_l11557_d2942e06a5_36
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l11555_854329ba19_23
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l11556_66d34e5174_30
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_44 = local_t2p_l11554_dd3208d2c6_17.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("hints_33916")
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_45, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _roots.keep(_Vector([value_48], 1))
                            local_t2p_l11558_b0e7150aae_49 = _roots.bind(_Cell(value_49))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_51 = _roots.keep(local_t2p_l11558_b0e7150aae_49)
                        value_52 = value_51
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = value_54
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l11554_dd3208d2c6_17.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l11537_1298b55818_0.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l11538_34f188654a_1.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l11539_8abb15a86b_2.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l11540_55e94a7b6c_3.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l11541_1c5bb0d99e_4.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l11542_3fba07239f_5.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l11543_4b0e93dbd4_6.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l11544_2883685e5e_7.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l11545_caf3a5f4b2_8.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l11546_c4efed110e_9.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l11547_27f34bbda0_10.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l11548_0eaba0be90_11.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l11549_a6251507bb_12.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l11550_367d237e5d_13.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l11551_32c8742c58_14.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l11552_4f0f2695a3_15.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l11553_9574141422_16.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                def value_94(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_33636_34_5cdf932140(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_95 = capture0.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture1.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture2.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture3.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture4.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture5.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture6.get()
                        value_108 = _Cell(value_107)
                        value_109 = capture7.get()
                        value_110 = _Cell(value_109)
                        value_111 = capture8.get()
                        value_112 = _Cell(value_111)
                        value_113 = capture9.get()
                        value_114 = _Cell(value_113)
                        value_115 = capture10.get()
                        value_116 = _Cell(value_115)
                        value_117 = capture11.get()
                        value_118 = _Cell(value_117)
                        value_119 = capture12.get()
                        value_120 = _Cell(value_119)
                        value_121 = capture13.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture14.get()
                        value_124 = _Cell(value_123)
                        value_125 = capture15.get()
                        value_126 = _Cell(value_125)
                        value_127 = capture16.get()
                        value_128 = _Cell(value_127)
                        return value_94(value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114, value_116, value_118, value_120, value_122, value_124, value_126, value_128)
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_33636_34_5cdf932140, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_33636_34_5cdf932140), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_129 = _roots.keep(value_94(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93))
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_59, value_130)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_9e049883a3 = False
def fn_boot_1_script_src_mjs_t2p_async_33636_33_9e049883a3(state, local_t2p_l11741_42f5e94d36_0, local_t2p_l11742_38c54be1aa_1, local_t2p_l11743_94e03da00c_2, local_t2p_l11744_5090c5855d_3, local_t2p_l11745_7d6ed9b898_4, local_t2p_l11746_d65f321db9_5, local_t2p_l11747_8467e3a249_6, local_t2p_l11748_ae13cda7d0_7, local_t2p_l11749_e23c0d85bd_8, local_t2p_l11750_a31fbb56f6_9, local_t2p_l11751_4fce9a757e_10, local_t2p_l11752_a02598972d_11, local_t2p_l11753_b76b637645_12, local_t2p_l11754_db52e48ad1_13, local_t2p_l11755_0a7eb3679c_14, local_t2p_l11756_5ab27e6150_15, local_t2p_l11757_b2d9734ad6_16, local_t2p_l11758_b275832fca_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33636_33_9e049883a3"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_9e049883a3, unit_37e901b13eb8, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_9e049883a3:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_9e049883a3 = True
    with state._heap.frame(state, (local_t2p_l11741_42f5e94d36_0, local_t2p_l11742_38c54be1aa_1, local_t2p_l11743_94e03da00c_2, local_t2p_l11744_5090c5855d_3, local_t2p_l11745_7d6ed9b898_4, local_t2p_l11746_d65f321db9_5, local_t2p_l11747_8467e3a249_6, local_t2p_l11748_ae13cda7d0_7, local_t2p_l11749_e23c0d85bd_8, local_t2p_l11750_a31fbb56f6_9, local_t2p_l11751_4fce9a757e_10, local_t2p_l11752_a02598972d_11, local_t2p_l11753_b76b637645_12, local_t2p_l11754_db52e48ad1_13, local_t2p_l11755_0a7eb3679c_14, local_t2p_l11756_5ab27e6150_15, local_t2p_l11757_b2d9734ad6_16, local_t2p_l11758_b275832fca_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11758_b275832fca_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l11758_b275832fca_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l11759_2667832a34_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l11759_2667832a34_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l11759_2667832a34_23
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = "arriveChunk"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l11760_73683e5559_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l11760_73683e5559_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l11759_2667832a34_23
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l11760_73683e5559_30
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l11761_78411b57c9_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l11761_78411b57c9_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = local_t2p_l11761_78411b57c9_36
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l11759_2667832a34_23
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l11760_73683e5559_30
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_44 = local_t2p_l11758_b275832fca_17.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("ownerId_33648")
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_45, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l11758_b275832fca_17.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell("fileName_33656")
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_50, value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l11758_b275832fca_17.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell("generation_33798")
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_55, value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell("Set")
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(True)
                            _stmt_stack[-1].append(value_60)
                            value_61 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_59, value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            with _roots.heap.scope_context:
                                try:
                                    value_63 = _Vector([], 0)
                                    local_t2p_l11762_be953b1f9d_63 = _roots.bind(_Cell(value_63))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_65 = _roots.keep(local_t2p_l11762_be953b1f9d_63)
                                value_66 = value_65
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_62, value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _roots.keep(_Vector([value_48, value_53, value_58, value_69], 4))
                            local_t2p_l11763_0171720246_70 = _roots.bind(_Cell(value_70))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_72 = _roots.keep(local_t2p_l11763_0171720246_70)
                        value_73 = value_72
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = value_75
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_77)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = local_t2p_l11758_b275832fca_17.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l11741_42f5e94d36_0.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l11742_38c54be1aa_1.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l11743_94e03da00c_2.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l11744_5090c5855d_3.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l11745_7d6ed9b898_4.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l11746_d65f321db9_5.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l11747_8467e3a249_6.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l11748_ae13cda7d0_7.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = local_t2p_l11749_e23c0d85bd_8.get()
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = local_t2p_l11750_a31fbb56f6_9.get()
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = local_t2p_l11751_4fce9a757e_10.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = local_t2p_l11752_a02598972d_11.get()
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = local_t2p_l11753_b76b637645_12.get()
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = local_t2p_l11754_db52e48ad1_13.get()
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = local_t2p_l11755_0a7eb3679c_14.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = local_t2p_l11756_5ab27e6150_15.get()
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = local_t2p_l11757_b2d9734ad6_16.get()
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                def value_115(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_33636_33_5588930974(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_116 = capture0.get()
                        value_117 = _Cell(value_116)
                        value_118 = capture1.get()
                        value_119 = _Cell(value_118)
                        value_120 = capture2.get()
                        value_121 = _Cell(value_120)
                        value_122 = capture3.get()
                        value_123 = _Cell(value_122)
                        value_124 = capture4.get()
                        value_125 = _Cell(value_124)
                        value_126 = capture5.get()
                        value_127 = _Cell(value_126)
                        value_128 = capture6.get()
                        value_129 = _Cell(value_128)
                        value_130 = capture7.get()
                        value_131 = _Cell(value_130)
                        value_132 = capture8.get()
                        value_133 = _Cell(value_132)
                        value_134 = capture9.get()
                        value_135 = _Cell(value_134)
                        value_136 = capture10.get()
                        value_137 = _Cell(value_136)
                        value_138 = capture11.get()
                        value_139 = _Cell(value_138)
                        value_140 = capture12.get()
                        value_141 = _Cell(value_140)
                        value_142 = capture13.get()
                        value_143 = _Cell(value_142)
                        value_144 = capture14.get()
                        value_145 = _Cell(value_144)
                        value_146 = capture15.get()
                        value_147 = _Cell(value_146)
                        value_148 = capture16.get()
                        value_149 = _Cell(value_148)
                        return value_115(value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133, value_135, value_137, value_139, value_141, value_143, value_145, value_147, value_149)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_33636_33_5588930974, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_33636_33_5588930974), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_150 = _roots.keep(value_115(value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114))
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_80, value_151)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_47b96653ec = False
def fn_boot_1_script_src_mjs_t2p_async_33636_33_47b96653ec(state, local_t2p_l11990_ceef12d4c8_0, local_t2p_l11991_0f0dd088f7_1, local_t2p_l11992_7ec9dab24d_2, local_t2p_l11993_466a8c98df_3, local_t2p_l11994_63c1cab856_4, local_t2p_l11995_4b6289910a_5, local_t2p_l11996_4aa5023a93_6, local_t2p_l11997_8b1fce64d0_7, local_t2p_l11998_6df7190591_8, local_t2p_l11999_0ccb4b19c9_9, local_t2p_l12000_52132e6535_10, local_t2p_l12001_2d72188894_11, local_t2p_l12002_0b24c018fd_12, local_t2p_l12003_c48a100425_13, local_t2p_l12004_48d9038cf6_14, local_t2p_l12005_1d8cd35596_15, local_t2p_l12006_2377b24406_16, local_t2p_l12007_ebb30b2102_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33636_33_47b96653ec"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_47b96653ec, unit_2a1fc5025fbf, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_47b96653ec:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_47b96653ec = True
    with state._heap.frame(state, (local_t2p_l11990_ceef12d4c8_0, local_t2p_l11991_0f0dd088f7_1, local_t2p_l11992_7ec9dab24d_2, local_t2p_l11993_466a8c98df_3, local_t2p_l11994_63c1cab856_4, local_t2p_l11995_4b6289910a_5, local_t2p_l11996_4aa5023a93_6, local_t2p_l11997_8b1fce64d0_7, local_t2p_l11998_6df7190591_8, local_t2p_l11999_0ccb4b19c9_9, local_t2p_l12000_52132e6535_10, local_t2p_l12001_2d72188894_11, local_t2p_l12002_0b24c018fd_12, local_t2p_l12003_c48a100425_13, local_t2p_l12004_48d9038cf6_14, local_t2p_l12005_1d8cd35596_15, local_t2p_l12006_2377b24406_16, local_t2p_l12007_ebb30b2102_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12007_ebb30b2102_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l12007_ebb30b2102_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("@t2:async:33665:33672:parameterInput")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l12007_ebb30b2102_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l11990_ceef12d4c8_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l11991_0f0dd088f7_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l11992_7ec9dab24d_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l11993_466a8c98df_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l11994_63c1cab856_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l11995_4b6289910a_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l11996_4aa5023a93_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l11997_8b1fce64d0_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l11998_6df7190591_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l11999_0ccb4b19c9_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l12000_52132e6535_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l12001_2d72188894_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l12002_0b24c018fd_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l12003_c48a100425_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l12004_48d9038cf6_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l12005_1d8cd35596_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l12006_2377b24406_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_33636_33_9c808146c8(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_33636_33_9c808146c8, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_33636_33_9c808146c8), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_a98ccf397c = False
def fn_boot_1_script_src_mjs_t2p_async_34213_34_a98ccf397c(state, local_t2p_l12119_890e464c4b_0, local_t2p_l12120_ad844fcb18_1, local_t2p_l12121_019388ffc5_2, local_t2p_l12122_f398fc81b1_3, local_t2p_l12123_e22efaa30d_4, local_t2p_l12124_3e9d6ea94d_5, local_t2p_l12125_816a51cc68_6, local_t2p_l12126_cb59d1896e_7, local_t2p_l12127_f8d0cf4282_8, local_t2p_l12128_7e43c9aea2_9, local_t2p_l12129_aaad785a54_10, local_t2p_l12130_f7d85be44f_11, local_t2p_l12131_ad660e55f0_12, local_t2p_l12132_539944cbaf_13, local_t2p_l12133_df262bd543_14, local_t2p_l12134_3b4e3d926d_15, local_t2p_l12135_3018fdfbdc_16, local_t2p_l12136_4b4d945bac_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34213_34_a98ccf397c"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_a98ccf397c, unit_a1c2deaa9dde, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_a98ccf397c:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_a98ccf397c = True
    with state._heap.frame(state, (local_t2p_l12119_890e464c4b_0, local_t2p_l12120_ad844fcb18_1, local_t2p_l12121_019388ffc5_2, local_t2p_l12122_f398fc81b1_3, local_t2p_l12123_e22efaa30d_4, local_t2p_l12124_3e9d6ea94d_5, local_t2p_l12125_816a51cc68_6, local_t2p_l12126_cb59d1896e_7, local_t2p_l12127_f8d0cf4282_8, local_t2p_l12128_7e43c9aea2_9, local_t2p_l12129_aaad785a54_10, local_t2p_l12130_f7d85be44f_11, local_t2p_l12131_ad660e55f0_12, local_t2p_l12132_539944cbaf_13, local_t2p_l12133_df262bd543_14, local_t2p_l12134_3b4e3d926d_15, local_t2p_l12135_3018fdfbdc_16, local_t2p_l12136_4b4d945bac_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12136_4b4d945bac_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l12136_4b4d945bac_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l12119_890e464c4b_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l12120_ad844fcb18_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l12121_019388ffc5_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l12122_f398fc81b1_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l12123_e22efaa30d_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l12124_3e9d6ea94d_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l12125_816a51cc68_6.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l12126_cb59d1896e_7.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l12127_f8d0cf4282_8.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l12128_7e43c9aea2_9.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l12129_aaad785a54_10.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l12130_f7d85be44f_11.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l12131_ad660e55f0_12.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l12132_539944cbaf_13.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l12133_df262bd543_14.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l12134_3b4e3d926d_15.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l12135_3018fdfbdc_16.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_34213_34_93cc5ef75e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture2.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture3.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture4.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture5.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture6.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture7.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture8.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture9.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture10.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture11.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture12.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture13.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture14.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture15.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture16.get()
                        value_93 = _Cell(value_92)
                        return value_59(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_34213_34_93cc5ef75e, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_34213_34_93cc5ef75e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_94 = _roots.keep(value_59(value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58))
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_20, value_24, value_95)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_35055_35_9a847dee66 = False
def fn_boot_1_script_src_mjs_t2p_async_35055_35_9a847dee66(state, local_t2p_l12204_dd3a397b44_0, local_t2p_l12205_456f8aad85_1, local_t2p_l12206_8d690112a0_2, local_t2p_l12207_5c34be4857_3, local_t2p_l12208_7bd3d18afd_4, local_t2p_l12209_b0a4b0607c_5, local_t2p_l12210_861121e1b6_6, local_t2p_l12211_84ee93454b_7, local_t2p_l12212_449106a760_8) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35055_35_9a847dee66"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35055_35_9a847dee66, unit_a28d0c353178, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35055_35_9a847dee66:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_async_35055_35_9a847dee66 = True
    with state._heap.frame(state, (local_t2p_l12204_dd3a397b44_0, local_t2p_l12205_456f8aad85_1, local_t2p_l12206_8d690112a0_2, local_t2p_l12207_5c34be4857_3, local_t2p_l12208_7bd3d18afd_4, local_t2p_l12209_b0a4b0607c_5, local_t2p_l12210_861121e1b6_6, local_t2p_l12211_84ee93454b_7, local_t2p_l12212_449106a760_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l12212_449106a760_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l12212_449106a760_8.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l12204_dd3a397b44_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l12205_456f8aad85_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l12206_8d690112a0_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l12207_5c34be4857_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l12208_7bd3d18afd_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l12209_b0a4b0607c_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l12210_861121e1b6_6.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l12211_84ee93454b_7.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                def value_32(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                    def invoke(argument8):
                        return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_35055_35_920072b1f6(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8))
                    def clone():
                        value_33 = capture0.get()
                        value_34 = _storage._copy_e18b50ad06c684(value_33, True)
                        value_35 = _Cell(value_34)
                        value_36 = capture1.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture2.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture3.get()
                        value_41 = _Cell(value_40)
                        value_42 = capture4.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture5.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture6.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture7.get()
                        value_49 = _Cell(value_48)
                        return value_32(value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49)
                    return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_35055_35_920072b1f6, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_35055_35_920072b1f6), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                value_50 = _roots.keep(value_32(value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31))
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_11, value_15, value_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_da957cd876 = False
def fn_boot_1_script_src_mjs_t2p_async_34213_34_da957cd876(state, local_t2p_l12351_645ca3e48a_0, local_t2p_l12352_22dbd55214_1, local_t2p_l12353_282b287ce6_2, local_t2p_l12354_76c78f8b2a_3, local_t2p_l12355_f63432de71_4, local_t2p_l12356_3b99736c99_5, local_t2p_l12357_159bb312d9_6, local_t2p_l12358_b3841d6efe_7, local_t2p_l12359_0c4a1d9c31_8, local_t2p_l12360_3e79eb2fe1_9, local_t2p_l12361_68b36268ff_10, local_t2p_l12362_226da43a40_11, local_t2p_l12363_adfe054d23_12, local_t2p_l12364_f2aadcc6b3_13, local_t2p_l12365_e4ae426a12_14, local_t2p_l12366_84c279729a_15, local_t2p_l12367_ad3fb7102d_16, local_t2p_l12368_60f63cc1c9_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34213_34_da957cd876"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_da957cd876, unit_757fa30fdc3a, unit_978244ecfe9e, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_da957cd876:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_da957cd876 = True
    with state._heap.frame(state, (local_t2p_l12351_645ca3e48a_0, local_t2p_l12352_22dbd55214_1, local_t2p_l12353_282b287ce6_2, local_t2p_l12354_76c78f8b2a_3, local_t2p_l12355_f63432de71_4, local_t2p_l12356_3b99736c99_5, local_t2p_l12357_159bb312d9_6, local_t2p_l12358_b3841d6efe_7, local_t2p_l12359_0c4a1d9c31_8, local_t2p_l12360_3e79eb2fe1_9, local_t2p_l12361_68b36268ff_10, local_t2p_l12362_226da43a40_11, local_t2p_l12363_adfe054d23_12, local_t2p_l12364_f2aadcc6b3_13, local_t2p_l12365_e4ae426a12_14, local_t2p_l12366_84c279729a_15, local_t2p_l12367_ad3fb7102d_16, local_t2p_l12368_60f63cc1c9_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12368_60f63cc1c9_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l12368_60f63cc1c9_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l12351_645ca3e48a_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l12352_22dbd55214_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l12353_282b287ce6_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l12354_76c78f8b2a_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l12355_f63432de71_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l12356_3b99736c99_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l12357_159bb312d9_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l12358_b3841d6efe_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l12359_0c4a1d9c31_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l12360_3e79eb2fe1_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l12361_68b36268ff_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l12362_226da43a40_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l12363_adfe054d23_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l12364_f2aadcc6b3_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l12365_e4ae426a12_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l12366_84c279729a_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l12367_ad3fb7102d_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_34213_34_c5e8922331(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_61 = capture0.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture3.get()
                                value_68 = _Cell(value_67)
                                value_69 = capture4.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture5.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture6.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture7.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture8.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture9.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture10.get()
                                value_82 = _Cell(value_81)
                                value_83 = capture11.get()
                                value_84 = _Cell(value_83)
                                value_85 = capture12.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture13.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture14.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture15.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture16.get()
                                value_94 = _Cell(value_93)
                                return value_60(value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94)
                            return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_34213_34_c5e8922331, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_34213_34_c5e8922331), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_95 = _roots.keep(value_60(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59))
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_96)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_98 = local_t2p_l12368_60f63cc1c9_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l12351_645ca3e48a_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l12352_22dbd55214_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l12353_282b287ce6_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l12354_76c78f8b2a_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l12355_f63432de71_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l12356_3b99736c99_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l12357_159bb312d9_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l12358_b3841d6efe_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l12359_0c4a1d9c31_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l12360_3e79eb2fe1_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l12361_68b36268ff_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l12362_226da43a40_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l12363_adfe054d23_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l12364_f2aadcc6b3_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l12365_e4ae426a12_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l12366_84c279729a_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l12367_ad3fb7102d_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_34213_34_3147fbe5f0(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_135 = capture0.get()
                                value_136 = _Cell(value_135)
                                value_137 = capture1.get()
                                value_138 = _Cell(value_137)
                                value_139 = capture2.get()
                                value_140 = _Cell(value_139)
                                value_141 = capture3.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture4.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture5.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture6.get()
                                value_148 = _Cell(value_147)
                                value_149 = capture7.get()
                                value_150 = _Cell(value_149)
                                value_151 = capture8.get()
                                value_152 = _Cell(value_151)
                                value_153 = capture9.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture10.get()
                                value_156 = _Cell(value_155)
                                value_157 = capture11.get()
                                value_158 = _Cell(value_157)
                                value_159 = capture12.get()
                                value_160 = _Cell(value_159)
                                value_161 = capture13.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture14.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture15.get()
                                value_166 = _Cell(value_165)
                                value_167 = capture16.get()
                                value_168 = _Cell(value_167)
                                return value_134(value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166, value_168)
                            return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_34213_34_3147fbe5f0, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_34213_34_3147fbe5f0), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_169 = _roots.keep(value_134(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133))
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_99, value_170)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_35315_35_06ae2a810c = False
def fn_boot_1_script_src_mjs_t2p_async_35315_35_06ae2a810c(state, local_t2p_l13169_a9264f8760_0, local_t2p_l13170_29617818ba_1, local_t2p_l13171_ec244ab578_2, local_t2p_l13172_af7f4b564e_3, local_t2p_l13173_ae890e797b_4, local_t2p_l13174_91ecd49432_5, local_t2p_l13175_8b6eef8f63_6, local_t2p_l13176_a02e977cc1_7, local_t2p_l13177_d89291532e_8, local_t2p_l13178_3e6e14e46c_9, local_t2p_l13179_26c56d617b_10, local_t2p_l13180_1fd09ab3cd_11, local_t2p_l13181_fb8ab3ecc4_12, local_t2p_l13182_9d204f1d1a_13, local_t2p_l13183_1821cdebac_14, local_t2p_l13184_4d452b27ae_15, local_t2p_l13185_eaf2983e83_16, local_t2p_l13186_a233d950b9_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35315_35_06ae2a810c"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35315_35_06ae2a810c, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35315_35_06ae2a810c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_35315_35_06ae2a810c = True
    with state._heap.frame(state, (local_t2p_l13169_a9264f8760_0, local_t2p_l13170_29617818ba_1, local_t2p_l13171_ec244ab578_2, local_t2p_l13172_af7f4b564e_3, local_t2p_l13173_ae890e797b_4, local_t2p_l13174_91ecd49432_5, local_t2p_l13175_8b6eef8f63_6, local_t2p_l13176_a02e977cc1_7, local_t2p_l13177_d89291532e_8, local_t2p_l13178_3e6e14e46c_9, local_t2p_l13179_26c56d617b_10, local_t2p_l13180_1fd09ab3cd_11, local_t2p_l13181_fb8ab3ecc4_12, local_t2p_l13182_9d204f1d1a_13, local_t2p_l13183_1821cdebac_14, local_t2p_l13184_4d452b27ae_15, local_t2p_l13185_eaf2983e83_16, local_t2p_l13186_a233d950b9_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13186_a233d950b9_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_20, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_b27bf2102e = False
def fn_boot_1_script_src_mjs_t2p_async_35927_36_b27bf2102e(state, local_t2p_l13776_4b3db11033_0, local_t2p_l13777_7b62cd9b52_1, local_t2p_l13778_e4c276d921_2, local_t2p_l13779_d4e3e841be_3, local_t2p_l13780_9371ec1e38_4, local_t2p_l13781_23271083b8_5, local_t2p_l13782_d5ca96c646_6, local_t2p_l13783_46be82e441_7, local_t2p_l13784_b2b1255bfa_8, local_t2p_l13785_beb8225738_9, local_t2p_l13786_8513c0600a_10, local_t2p_l13787_8a4dca4d77_11, local_t2p_l13788_70bafe5327_12, local_t2p_l13789_a85ba9c063_13, local_t2p_l13790_b9869c68b1_14, local_t2p_l13791_e9c5cc5ce0_15, local_t2p_l13792_cc90361082_16, local_t2p_l13793_dff7196fd5_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35927_36_b27bf2102e"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_b27bf2102e, unit_37e901b13eb8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_b27bf2102e:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_b27bf2102e = True
    with state._heap.frame(state, (local_t2p_l13776_4b3db11033_0, local_t2p_l13777_7b62cd9b52_1, local_t2p_l13778_e4c276d921_2, local_t2p_l13779_d4e3e841be_3, local_t2p_l13780_9371ec1e38_4, local_t2p_l13781_23271083b8_5, local_t2p_l13782_d5ca96c646_6, local_t2p_l13783_46be82e441_7, local_t2p_l13784_b2b1255bfa_8, local_t2p_l13785_beb8225738_9, local_t2p_l13786_8513c0600a_10, local_t2p_l13787_8a4dca4d77_11, local_t2p_l13788_70bafe5327_12, local_t2p_l13789_a85ba9c063_13, local_t2p_l13790_b9869c68b1_14, local_t2p_l13791_e9c5cc5ce0_15, local_t2p_l13792_cc90361082_16, local_t2p_l13793_dff7196fd5_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13793_dff7196fd5_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("row_36075")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l13793_dff7196fd5_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l13793_dff7196fd5_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l13776_4b3db11033_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l13777_7b62cd9b52_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l13778_e4c276d921_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l13779_d4e3e841be_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l13780_9371ec1e38_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l13781_23271083b8_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l13782_d5ca96c646_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l13783_46be82e441_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l13784_b2b1255bfa_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l13785_beb8225738_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l13786_8513c0600a_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l13787_8a4dca4d77_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l13788_70bafe5327_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l13789_a85ba9c063_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l13790_b9869c68b1_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l13791_e9c5cc5ce0_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l13792_cc90361082_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_35927_36_7f74bc1db1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_35927_36_7f74bc1db1, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_35927_36_7f74bc1db1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_541a267d60 = False
def fn_boot_1_script_src_mjs_t2p_async_36500_36_541a267d60(state, local_t2p_l14227_fb72a66085_0, local_t2p_l14228_681e0a70a2_1, local_t2p_l14229_de132086eb_2, local_t2p_l14230_7ddebbb33f_3, local_t2p_l14231_d631fcc52c_4, local_t2p_l14232_b19718b30a_5, local_t2p_l14233_902e613360_6, local_t2p_l14234_1595c4244f_7, local_t2p_l14235_68e1a85124_8, local_t2p_l14236_2f52a13df9_9, local_t2p_l14237_61bc0fbded_10, local_t2p_l14238_f8f4ac217d_11, local_t2p_l14239_6afcf3c265_12, local_t2p_l14240_e9abb8ba4f_13, local_t2p_l14241_eb0c1691fb_14, local_t2p_l14242_56042e47cd_15, local_t2p_l14243_54bc937dc7_16, local_t2p_l14244_1a263e09f2_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36500_36_541a267d60"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_541a267d60, unit_232313f05355, unit_978244ecfe9e, unit_a1c2deaa9dde, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_541a267d60:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_541a267d60 = True
    with state._heap.frame(state, (local_t2p_l14227_fb72a66085_0, local_t2p_l14228_681e0a70a2_1, local_t2p_l14229_de132086eb_2, local_t2p_l14230_7ddebbb33f_3, local_t2p_l14231_d631fcc52c_4, local_t2p_l14232_b19718b30a_5, local_t2p_l14233_902e613360_6, local_t2p_l14234_1595c4244f_7, local_t2p_l14235_68e1a85124_8, local_t2p_l14236_2f52a13df9_9, local_t2p_l14237_61bc0fbded_10, local_t2p_l14238_f8f4ac217d_11, local_t2p_l14239_6afcf3c265_12, local_t2p_l14240_e9abb8ba4f_13, local_t2p_l14241_eb0c1691fb_14, local_t2p_l14242_56042e47cd_15, local_t2p_l14243_54bc937dc7_16, local_t2p_l14244_1a263e09f2_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l14244_1a263e09f2_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l14244_1a263e09f2_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("row_36602")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = 0.0
                                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_28)
                            value_29 = value_28
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_25, value_30)
                        value_32 = value_31
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l14245_34650b6e2c_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l14245_34650b6e2c_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = local_t2p_l14245_34650b6e2c_33
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_36)
                    if value_37:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l14244_1a263e09f2_17.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell("factories")
                                _stmt_stack[-1].append(value_43)
                                value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                                _stmt_stack[-1].append(value_44)
                                local_t2p_l14246_4bea4fe61a_44 = value_44
                                _roots.scopes[-1].append(local_t2p_l14246_4bea4fe61a_44)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_46 = local_t2p_l14246_4bea4fe61a_44
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = "has"
                                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_47, value_50)
                                _stmt_stack[-1].append(value_51)
                                local_t2p_l14247_6967dc9dac_51 = value_51
                                _roots.scopes[-1].append(local_t2p_l14247_6967dc9dac_51)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_53 = local_t2p_l14246_4bea4fe61a_44
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = local_t2p_l14247_6967dc9dac_51
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_54, value_56)
                                _stmt_stack[-1].append(value_57)
                                local_t2p_l14248_22f5598422_57 = value_57
                                _roots.scopes[-1].append(local_t2p_l14248_22f5598422_57)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_59 = local_t2p_l14248_22f5598422_57
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = local_t2p_l14246_4bea4fe61a_44
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = local_t2p_l14247_6967dc9dac_51
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_65 = local_t2p_l14244_1a263e09f2_17.get()
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell("normalized_36519")
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_66, value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _roots.keep(_Vector([value_69], 1))
                                    local_t2p_l14249_b03659d5be_70 = _roots.bind(_Cell(value_70))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_72 = _roots.keep(local_t2p_l14249_b03659d5be_70)
                                value_73 = value_72
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_60, value_62, value_64, value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = value_75
                        value_38 = value_76
                    else:
                        value_77 = local_t2p_l14245_34650b6e2c_33
                        value_38 = value_77
                    value_78 = _roots.keep(value_38)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l14244_1a263e09f2_17.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l14227_fb72a66085_0.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l14228_681e0a70a2_1.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l14229_de132086eb_2.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l14230_7ddebbb33f_3.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l14231_d631fcc52c_4.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l14232_b19718b30a_5.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l14233_902e613360_6.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = local_t2p_l14234_1595c4244f_7.get()
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = local_t2p_l14235_68e1a85124_8.get()
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = local_t2p_l14236_2f52a13df9_9.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = local_t2p_l14237_61bc0fbded_10.get()
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = local_t2p_l14238_f8f4ac217d_11.get()
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = local_t2p_l14239_6afcf3c265_12.get()
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = local_t2p_l14240_e9abb8ba4f_13.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = local_t2p_l14241_eb0c1691fb_14.get()
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = local_t2p_l14242_56042e47cd_15.get()
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = local_t2p_l14243_54bc937dc7_16.get()
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                def value_117(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_36500_36_09b67e23d7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_118 = capture0.get()
                        value_119 = _Cell(value_118)
                        value_120 = capture1.get()
                        value_121 = _Cell(value_120)
                        value_122 = capture2.get()
                        value_123 = _Cell(value_122)
                        value_124 = capture3.get()
                        value_125 = _Cell(value_124)
                        value_126 = capture4.get()
                        value_127 = _Cell(value_126)
                        value_128 = capture5.get()
                        value_129 = _Cell(value_128)
                        value_130 = capture6.get()
                        value_131 = _Cell(value_130)
                        value_132 = capture7.get()
                        value_133 = _Cell(value_132)
                        value_134 = capture8.get()
                        value_135 = _Cell(value_134)
                        value_136 = capture9.get()
                        value_137 = _Cell(value_136)
                        value_138 = capture10.get()
                        value_139 = _Cell(value_138)
                        value_140 = capture11.get()
                        value_141 = _Cell(value_140)
                        value_142 = capture12.get()
                        value_143 = _Cell(value_142)
                        value_144 = capture13.get()
                        value_145 = _Cell(value_144)
                        value_146 = capture14.get()
                        value_147 = _Cell(value_146)
                        value_148 = capture15.get()
                        value_149 = _Cell(value_148)
                        value_150 = capture16.get()
                        value_151 = _Cell(value_150)
                        return value_117(value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133, value_135, value_137, value_139, value_141, value_143, value_145, value_147, value_149, value_151)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_36500_36_09b67e23d7, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_36500_36_09b67e23d7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_152 = _roots.keep(value_117(value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114, value_116))
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_82, value_153)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_call_37321____633e145973 = False
def fn_boot_1_script_src_mjs_t2p_call_37321____633e145973(state, local_t2p_l14974_56e2ccd639_0, local_t2p_l14975_192e7f3532_1, local_t2p_l14976_10818962d9_2, local_t2p_l14977_f2b4a43ff2_3, local_t2p_l14978_18086c4cc5_4, local_t2p_l14979_ae64a0b314_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_37321____633e145973"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_37321____633e145973, unit_a1c2deaa9dde, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_37321____633e145973:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_37321____633e145973 = True
    with state._heap.frame(state, (local_t2p_l14974_56e2ccd639_0, local_t2p_l14975_192e7f3532_1, local_t2p_l14976_10818962d9_2, local_t2p_l14977_f2b4a43ff2_3, local_t2p_l14978_18086c4cc5_4, local_t2p_l14979_ae64a0b314_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l14974_56e2ccd639_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l14975_192e7f3532_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l14979_ae64a0b314_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l14976_10818962d9_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l14977_f2b4a43ff2_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l14979_ae64a0b314_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_fn_37321____a37214abca(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_call_37833____dec1ba7c74 = False
def fn_boot_1_script_src_mjs_t2p_call_37833____dec1ba7c74(state, local_t2p_l15146_4a26dd5247_0, local_t2p_l15147_cbf0ef2e00_1, local_t2p_l15148_60fc4b5480_2, local_t2p_l15149_7d60747189_3, local_t2p_l15150_48d0a01004_4, local_t2p_l15151_fbea70fe11_5, local_t2p_l15152_4f373c7bb8_6, local_t2p_l15153_57642ce418_7):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_37833____dec1ba7c74"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_37833____dec1ba7c74, unit_75a536f41d06, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_37833____dec1ba7c74:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_37833____dec1ba7c74 = True
    with state._heap.frame(state, (local_t2p_l15146_4a26dd5247_0, local_t2p_l15147_cbf0ef2e00_1, local_t2p_l15148_60fc4b5480_2, local_t2p_l15149_7d60747189_3, local_t2p_l15150_48d0a01004_4, local_t2p_l15151_fbea70fe11_5, local_t2p_l15152_4f373c7bb8_6, local_t2p_l15153_57642ce418_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l15146_4a26dd5247_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l15147_cbf0ef2e00_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l15148_60fc4b5480_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l15149_7d60747189_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l15153_57642ce418_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l15150_48d0a01004_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l15151_fbea70fe11_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l15153_57642ce418_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_fn_37833____521f4f2023(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_fn_24023____e363b3ae8f = False
def fn_boot_1_script_src_mjs_t2p_fn_24023____e363b3ae8f(state, local_t2p_l15510_f6a4a1ceb0_0, local_t2p_l15511_a792013514_1, local_t2p_l15512_32864e9fcf_2, local_t2p_l15513_7b17eb190f_3, local_t2p_l15514_9e4fb67ec5_4, local_t2p_l15515_9424c07110_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_24023____e363b3ae8f"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_24023____e363b3ae8f, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_24023____e363b3ae8f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_24023____e363b3ae8f = True
    with state._heap.frame(state, (local_t2p_l15510_f6a4a1ceb0_0, local_t2p_l15511_a792013514_1, local_t2p_l15512_32864e9fcf_2, local_t2p_l15513_7b17eb190f_3, local_t2p_l15514_9e4fb67ec5_4, local_t2p_l15515_9424c07110_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l15511_a792013514_1.get()
                        local_t2p_l15516_c5edc27818_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l15516_c5edc27818_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l15516_c5edc27818_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "prune"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l15517_c17b4add32_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l15517_c17b4add32_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l15516_c5edc27818_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l15517_c17b4add32_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l15518_9f6933f3bf_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l15518_9f6933f3bf_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l15518_9f6933f3bf_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l15516_c5edc27818_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l15517_c17b4add32_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = local_t2p_l15515_9424c07110_5.get()
                            value_29 = _Cell(value_28)
                            value_30 = _Vector([value_29], 1)
                            local_t2p_l15519_9ce35e7209_30 = _roots.bind(_Cell(value_30))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_32 = _roots.keep(local_t2p_l15519_9ce35e7209_30)
                        value_33 = value_32
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = value_35
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_37)
                return value_37
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
