# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_resource_0_mjs_t2p_top_7356____b246778f40 = False
def fn_resource_0_mjs_t2p_top_7356____b246778f40(state) -> None:
    "Generated function: fn_resource_0_mjs_t2p_top_7356____b246778f40"
    global _linked_fn_resource_0_mjs_t2p_top_7356____b246778f40, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_ea6b3ecffbf5, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_top_7356____b246778f40:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_top_7356____b246778f40 = True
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
                        value_6 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_4, value_5)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l18_8601e4b9fd_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_6)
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
                        value_8 = local_t2p_l18_8601e4b9fd_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "load"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l19_4c1a73dcb3_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_13)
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
                        value_15 = local_t2p_l18_8601e4b9fd_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l19_4c1a73dcb3_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l20_414de710bd_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l20_414de710bd_19)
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
                    value_21 = local_t2p_l20_414de710bd_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l18_8601e4b9fd_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l19_4c1a73dcb3_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_27)
                                    local_t2p_l21_5df930dc86_27 = value_27
                                    _roots.scopes[-1].append(local_t2p_l21_5df930dc86_27)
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
                                    value_29 = local_t2p_l21_5df930dc86_27
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell("id")
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = "@deepseek-ai/dsh-client-ui-slots"
                                    value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_32,))
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_30, value_31, value_34)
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
                                    value_36 = local_t2p_l21_5df930dc86_27
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell("factory")
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell("factory")
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell("require=>{var module={exports:{}};var exports=module.exports;Object.defineProperty(exports,Symbol.toStringTag,{value:`Module`});function standardHookPropName(name){return`use${name[0]?.toUpperCase()??``}${name.slice(1)}`}var StaleAuthorizationError=class extends Error{};var SlotOwnershipError=class extends Error{};function resolveSlotLabel(label){return typeof label===`function`?label():label}const NO_ENTRIES=Object.freeze([]);function hocCell(entry){return JSON.stringify([entry.options.key,entry.options.id])}var SlotCore=class{records=new Map;factories=new Map;mutateListeners=new Set;handleScopes=new Map;dirty=new Set;flushScheduled=false;abdicated=new WeakSet;entryErrorListeners=new Set;constructor(){const root=this.record(`root`);root.spec={kind:`single`,scope:`root`};root.declaredBy=`(built-in)`;root.declarationEpoch=1}registerFactory=((rawOptions,component)=>{const options=rawOptions;const record=this.factoryRecord(options.name);if(record.definition!==void 0)throw new Error(`slot factory \"${options.name}\" already has a definition`);for(const childKey of Object.keys(options.children??{})){const childRecord=this.records.get(childKey);if(childRecord?.spec!==void 0)throw new Error(`slot \"${childKey}\" is already declared (by ${childRecord.declaredBy??`an unknown entry`})`)}if(options.store!==void 0&&typeof options.store!==`function`){const pinned=this.handleScopes.get(options.store);if(pinned!==void 0&&pinned.scope!==options.scope)throw new Error(`store handle mounted under factory \"${options.name}\" (scope \"${options.scope}\") is already mounted under scope \"${pinned.scope}\" — one handle, one scope`);if(pinned!==void 0)pinned.count+=1;else this.handleScopes.set(options.store,{scope:options.scope,count:1})}const definition={name:options.name,component,scope:options.scope,...options.inline===void 0?{}:{inline:options.inline},...options.children===void 0?{}:{children:options.children},...options.store===void 0?{}:{store:options.store},...options.inject===void 0?{}:{inject:options.inject},...options.locale===void 0?{}:{locale:options.locale},...options.slots===void 0?{}:{slots:options.slots},...options.registrant===void 0?{}:{registrant:options.registrant},...options.module===void 0?{}:{module:options.module}};record.definition=definition;this.markFactoryDirty(record);const declarations=[];for(const[childKey,childSpec]of Object.entries(options.children??{})){const childRecord=this.record(childKey);childRecord.spec=childSpec;childRecord.declaredBy=`factory \"${options.name}\"${options.registrant?` (${options.registrant})`:``}`;childRecord.parent=`factory:${options.name}`;childRecord.declarationEpoch+=1;declarations.push([childKey,childRecord])}for(const[childKey,childRecord]of declarations)this.markDirty(childKey,childRecord);for(const[,childRecord]of declarations)this.notifyDeclaration(childRecord);return()=>{if(record.definition!==definition)return;record.definition=void 0;this.markFactoryDirty(record);if(definition.store!==void 0&&typeof definition.store!==`function`){const pinned=this.handleScopes.get(definition.store);if(pinned!==void 0&&--pinned.count===0)this.handleScopes.delete(definition.store)}this.releaseChildren(definition.children)}});factory(name){return this.factories.get(name)?.definition}factoryVersion(name){return this.factories.get(name)?.version??0}subscribeFactory(name,listener){const record=this.factoryRecord(name);record.listeners.add(listener);return()=>{record.listeners.delete(listener)}}isFactoryLive(definition){return this.factories.get(definition.name)?.definition===definition}register(options,component){const rec=this.records.get(options.name);if(!rec?.spec)throw new Error(`slot \"${options.name}\" is not declared (a parent entry's children table must declare it)`);const spec=rec.spec;const priority=options.priority??0;const occupantHint=occupant=>`at priority ${priority}${occupant.registrant!==void 0?` (registered by ${occupant.registrant})`:``} — register at a different priority to shadow it (lowest renders)`;switch(spec.kind){case`single`:{const occupant=rec.entries.find(e=>(e.options.priority??0)===priority);if(occupant)throw new Error(`single slot \"${options.name}\" already has a registration ${occupantHint(occupant)}`);break}case`keyed`:{if(options.key===void 0)throw new Error(`keyed slot \"${options.name}\" requires options.key`);const occupant=rec.entries.find(e=>e.options.key===options.key&&(e.options.priority??0)===priority);if(occupant)throw new Error(`keyed slot \"${options.name}\" already has an entry for key \"${options.key}\" ${occupantHint(occupant)}`);break}case`list`:{if(options.id===void 0)throw new Error(`list slot \"${options.name}\" requires options.id`);const occupant=rec.entries.find(e=>e.options.id===options.id&&(e.options.priority??0)===priority);if(occupant)throw new Error(`list slot \"${options.name}\" already has an entry with id \"${options.id}\" ${occupantHint(occupant)}`);break}case`hoc`:{if(options.id===void 0)throw new Error(`hoc slot \"${options.name}\" requires options.id`);const occupant=rec.entries.find(e=>e.options.id===options.id&&e.options.key===options.key&&(e.options.priority??0)===priority);if(occupant){const cell=options.key===void 0?`id \"${options.id}\"`:`id \"${options.id}\" for key \"${options.key}\"`;throw new Error(`hoc slot \"${options.name}\" already has an entry with ${cell} ${occupantHint(occupant)}`)}break}case`chain`:if(options.select===void 0)throw new Error(`chain slot \"${options.name}\" requires options.select`);break}if(options.children)for(const childKey of Object.keys(options.children)){const childRec=this.records.get(childKey);if(childRec?.spec)throw new Error(`slot \"${childKey}\" is already declared (by ${childRec.declaredBy??`an unknown entry`})`)}if(options.store!==void 0&&typeof options.store!==`function`){const pinned=this.handleScopes.get(options.store);if(pinned&&pinned.scope!==spec.scope)throw new Error(`store handle mounted under \"${options.name}\" (scope \"${spec.scope}\") is already mounted under scope \"${pinned.scope}\" — one handle, one scope`);if(pinned)pinned.count+=1;else this.handleScopes.set(options.store,{scope:spec.scope,count:1})}const entry={component,options:{...options.key!==void 0?{key:options.key}:{},...options.id!==void 0?{id:options.id}:{},...options.order!==void 0?{order:options.order}:{},...options.label!==void 0?{label:options.label}:{},...options.priority!==void 0?{priority:options.priority}:{}},...options.select!==void 0?{select:options.select}:{},...options.inject!==void 0?{inject:options.inject}:{},...options.children!==void 0?{children:options.children}:{},...options.store!==void 0?{store:options.store}:{},...options.locale!==void 0?{locale:options.locale}:{},...options.registrant!==void 0?{registrant:options.registrant}:{},...options.module!==void 0?{module:options.module}:{}};const next=[...rec.entries,entry];next.sort(spec.kind===`list`||spec.kind===`hoc`?(a,b)=>(a.options.priority??0)-(b.options.priority??0)||(a.options.order??0)-(b.options.order??0):(a,b)=>(a.options.priority??0)-(b.options.priority??0));rec.entries=next;this.markDirty(options.name,rec);if(options.children){const declarations=[];for(const[childKey,childSpec]of Object.entries(options.children)){const childRec=this.record(childKey);childRec.spec=childSpec;childRec.declaredBy=`an entry in \"${options.name}\"${options.registrant?` (${options.registrant})`:``}`;childRec.parent=options.name;childRec.declarationEpoch+=1;declarations.push([childKey,childRec])}for(const[childKey,childRec]of declarations)this.markDirty(childKey,childRec);for(const[,childRec]of declarations)this.notifyDeclaration(childRec)}return()=>{if(!rec.entries.includes(entry))return;rec.entries=rec.entries.filter(e=>e!==entry);this.markDirty(options.name,rec);this.releaseEntry(entry)}}isLive(entry){for(const rec of this.records.values())if(rec.entries.includes(entry))return true;return false}entries(key){return this.records.get(key)?.entries??NO_ENTRIES}entriesOfSlot(key){const rec=this.records.get(key);if(!rec?.spec)return NO_ENTRIES;const kind=rec.spec.kind;if(kind===`chain`)return rec.entries;const heads=[];const seenCells=new Set;for(const entry of rec.entries){if(this.abdicated.has(entry))continue;const cell=kind===`keyed`?entry.options.key:kind===`list`?entry.options.id:kind===`hoc`?hocCell(entry):void 0;if(seenCells.has(cell))continue;seenCells.add(cell);heads.push(entry)}return heads}spec(key){return this.records.get(key)?.spec}specDynamic(key){return this.records.get(key)?.spec}snapshot(root){const buildSlot=(name,seen)=>{const record=this.records.get(name);if(record?.spec===void 0||seen.has(name))return void 0;const branch=new Set(seen);branch.add(name);const active=new Set(this.entriesOfSlot(name));const children=[...this.records.entries()].filter(([,candidate])=>candidate.spec!==void 0&&candidate.parent===name).flatMap(([child])=>{const node=buildSlot(child,branch);return node===void 0?[]:[node]});return{type:`slot`,name,kind:record.spec.kind,scope:record.spec.scope,...record.declaredBy===void 0?{}:{declaredBy:record.declaredBy},occupants:record.entries.map(entry=>({...entry.registrant===void 0?{}:{registrant:entry.registrant},...entry.options.key===void 0?{}:{key:entry.options.key},...entry.options.id===void 0?{}:{id:entry.options.id},...entry.options.order===void 0?{}:{order:entry.options.order},priority:entry.options.priority??0,active:active.has(entry)})),children}};const buildFactory=name=>{const definition=this.factories.get(name)?.definition;if(definition===void 0)return void 0;const nodeName=`factory:${name}`;const children=[...this.records.entries()].filter(([,candidate])=>candidate.spec!==void 0&&candidate.parent===nodeName).flatMap(([child])=>{const node=buildSlot(child,new Set([nodeName]));return node===void 0?[]:[node]});return{type:`factory`,name,scope:definition.scope,...definition.registrant===void 0?{}:{registrant:definition.registrant},children}};if(root!==void 0){const node=root.startsWith(`factory:`)?buildFactory(root.slice(8)):buildSlot(root,new Set);return node===void 0?[]:[node]}const slots=[...this.records.entries()].filter(([,record])=>record.spec!==void 0&&record.parent===void 0).flatMap(([name])=>{const node=buildSlot(name,new Set);return node===void 0?[]:[node]});const factories=[...this.factories.keys()].flatMap(name=>{const node=buildFactory(name);return node===void 0?[]:[node]});return[...slots,...factories]}declarationEpoch(key){return this.records.get(key)?.declarationEpoch??0}subscribe(key,fn){const rec=this.record(key);rec.listeners.add(fn);return()=>{rec.listeners.delete(fn)}}subscribeDeclaration(key,fn){const rec=this.record(key);rec.declarationListeners.add(fn);return()=>{rec.declarationListeners.delete(fn)}}getVersion(key){return this.records.get(key)?.version??0}onMutate(fn){this.mutateListeners.add(fn);return()=>{this.mutateListeners.delete(fn)}}reportEntryError(key,entry,error,info){if(info.abdicate){if(this.abdicated.has(entry))return;this.abdicated.add(entry);const rec=this.records.get(key);if(rec!==void 0)this.markDirty(key,rec)}for(const fn of[...this.entryErrorListeners])fn(key,entry,error,{abdicated:info.abdicate})}reportFactoryError(name,registration,error){for(const fn of[...this.entryErrorListeners])fn(`factory:${name}`,registration,error,{abdicated:false})}onEntryError(fn){this.entryErrorListeners.add(fn);return()=>{this.entryErrorListeners.delete(fn)}}releaseEntry(entry){if(entry.store!==void 0&&typeof entry.store!==`function`){const pinned=this.handleScopes.get(entry.store);if(pinned&&--pinned.count===0)this.handleScopes.delete(entry.store)}this.releaseChildren(entry.children)}releaseChildren(children){if(children===void 0)return;for(const childKey of Object.keys(children)){const childRec=this.records.get(childKey);if(!childRec)continue;const doomed=childRec.entries;childRec.spec=void 0;childRec.declaredBy=void 0;childRec.parent=void 0;childRec.declarationEpoch+=1;childRec.entries=NO_ENTRIES;this.markDirty(childKey,childRec);this.notifyDeclaration(childRec);for(const dead of doomed)this.releaseEntry(dead)}}record(key){let rec=this.records.get(key);if(!rec){rec={spec:void 0,declaredBy:void 0,parent:void 0,declarationEpoch:0,entries:NO_ENTRIES,version:0,listeners:new Set,declarationListeners:new Set};this.records.set(key,rec)}return rec}factoryRecord(name){let record=this.factories.get(name);if(record===void 0){record={definition:void 0,version:0,listeners:new Set};this.factories.set(name,record)}return record}markFactoryDirty(record){record.version+=1;queueMicrotask(()=>{for(const listener of[...record.listeners])listener()})}markDirty(key,rec){rec.version+=1;for(const fn of[...this.mutateListeners])fn(key);this.dirty.add(rec);if(!this.flushScheduled){this.flushScheduled=true;queueMicrotask(()=>{this.flush()})}}notifyDeclaration(rec){for(const fn of[...rec.declarationListeners])fn()}flush(){this.flushScheduled=false;const dirty=[...this.dirty];this.dirty.clear();for(const rec of dirty)for(const fn of[...rec.listeners])fn()}};function apply(){}exports.SlotCore=SlotCore;exports.SlotOwnershipError=SlotOwnershipError;exports.StaleAuthorizationError=StaleAuthorizationError;exports.apply=apply;exports.resolveSlotLabel=resolveSlotLabel;exports.standardHookPropName=standardHookPropName;return module.exports}")
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(False)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(True)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    def value_46(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_7432____c2432f6e0f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_47 = capture0.get()
                                            value_48 = _storage._copy_1aae260824799b(value_47, True)
                                            value_49 = _Cell(value_48)
                                            return value_46(value_49)
                                        return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_7432____c2432f6e0f, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_7432____c2432f6e0f), (state, capture0,))
                                    value_50 = _roots.keep(value_46(value_45))
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_39, value_40, value_41, value_42, value_43, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_37, value_38, value_53)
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
                                value_55 = local_t2p_l21_5df930dc86_27
                                value_56 = value_55
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _roots.keep(_Vector([value_57], 1))
                            local_t2p_l22_ac72df1520_58 = _roots.bind(_Cell(value_58))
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
                        value_60 = _roots.keep(local_t2p_l22_ac72df1520_58)
                        value_61 = value_60
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_22, value_24, value_26, value_62)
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

_linked_fn_resource_0_mjs_t2p_construct_315____924893ad91 = False
def fn_resource_0_mjs_t2p_construct_315____924893ad91(state, local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1, local_t2p_l62_b3013a9588_2, local_t2p_l63_db453540ac_3, local_t2p_l64_adcd6ff785_4):
    "Generated function: fn_resource_0_mjs_t2p_construct_315____924893ad91"
    global _linked_fn_resource_0_mjs_t2p_construct_315____924893ad91, unit_8bbb157562b1, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_construct_315____924893ad91:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_construct_315____924893ad91 = True
    with state._heap.frame(state, (local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1, local_t2p_l62_b3013a9588_2, local_t2p_l63_db453540ac_3, local_t2p_l64_adcd6ff785_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l60_9f8a8b22eb_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l62_b3013a9588_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l61_2f58a2b6a6_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l63_db453540ac_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l64_adcd6ff785_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_ctor_315____f681c6f9bc(state, value_7, value_9, value_11, value_16, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn_resource_0_mjs_t2p_async_1100_1186_1319__b2c4789186 = False
def fn_resource_0_mjs_t2p_async_1100_1186_1319__b2c4789186(state, local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, local_t2p_l169_cfb1510321_2, local_t2p_l170_ee05324780_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_1100_1186_1319__b2c4789186"
    global _linked_fn_resource_0_mjs_t2p_async_1100_1186_1319__b2c4789186, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a75de213592d, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_1100_1186_1319__b2c4789186:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_1100_1186_1319__b2c4789186 = True
    with state._heap.frame(state, (local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, local_t2p_l169_cfb1510321_2, local_t2p_l170_ee05324780_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l170_ee05324780_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l169_cfb1510321_2.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_11)
                                local_t2p_l171_a234491217_11 = value_11
                                _roots.scopes[-1].append(local_t2p_l171_a234491217_11)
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
                                value_13 = local_t2p_l171_a234491217_11
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell("stage")
                                _stmt_stack[-1].append(value_15)
                                value_16 = "create"
                                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_16,))
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_14, value_15, value_18)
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
                                value_20 = local_t2p_l171_a234491217_11
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell("realmId")
                                _stmt_stack[-1].append(value_22)
                                value_23 = local_t2p_l170_ee05324780_3.get()
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell("options_1112")
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_24, value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell("id")
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_27, value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_21, value_22, value_30)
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
                                value_32 = local_t2p_l171_a234491217_11
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell("message")
                                _stmt_stack[-1].append(value_34)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_35 = _Cell("JSON")
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = _Cell(True)
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_35, value_36)
                                        _stmt_stack[-1].append(value_37)
                                        local_t2p_l172_329f1406cf_37 = value_37
                                        _roots.scopes[-1].append(local_t2p_l172_329f1406cf_37)
                                    with _roots.heap.statement_context:
                                        value_39 = local_t2p_l172_329f1406cf_37
                                        value_40 = _Cell(value_39)
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = "stringify"
                                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_41,))
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_40, value_43)
                                        _stmt_stack[-1].append(value_44)
                                        local_t2p_l173_06567c6827_44 = value_44
                                        _roots.scopes[-1].append(local_t2p_l173_06567c6827_44)
                                    with _roots.heap.statement_context:
                                        value_46 = local_t2p_l172_329f1406cf_37
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = local_t2p_l173_06567c6827_44
                                        value_49 = _Cell(value_48)
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_47, value_49)
                                        _stmt_stack[-1].append(value_50)
                                        local_t2p_l174_40543aba3e_50 = value_50
                                        _roots.scopes[-1].append(local_t2p_l174_40543aba3e_50)
                                    value_52 = local_t2p_l174_40543aba3e_50
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = local_t2p_l172_329f1406cf_37
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = local_t2p_l173_06567c6827_44
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_58 = local_t2p_l170_ee05324780_3.get()
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = _Cell(value_58)
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = _Cell("name_1107")
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_59, value_60)
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = _Cell(value_61)
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = _roots.keep(_Vector([value_62], 1))
                                            local_t2p_l175_9a4619eb6b_63 = _roots.bind(_Cell(value_63))
                                        value_65 = _roots.keep(local_t2p_l175_9a4619eb6b_63)
                                        value_66 = value_65
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_53, value_55, value_57, value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = value_68
                                value_70 = _Cell(value_69)
                                _stmt_stack[-1].append(value_70)
                                value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_70)
                                value_72 = value_71 + " is not registered"
                                value_73 = "script-realms: provider " + value_72
                                value_74 = value_73
                                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_74,))
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_33, value_34, value_76)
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
                            value_78 = local_t2p_l171_a234491217_11
                            value_79 = value_78
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _roots.keep(_Vector([value_80], 1))
                        local_t2p_l176_e12fe5541c_81 = _roots.bind(_Cell(value_81))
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
                    value_83 = _roots.keep(local_t2p_l176_e12fe5541c_81)
                    value_84 = value_83
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_10, value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_87)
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
                value_89 = local_t2p_l170_ee05324780_3.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l167_539316a31d_0.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l168_b0cb593167_1.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l169_cfb1510321_2.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                def value_97(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_a75de213592d.fn_resource_0_mjs_t2p_async_1100_1180_1320__d3494ea35f(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_98 = capture0.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture1.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture2.get()
                        value_103 = _Cell(value_102)
                        return value_97(value_99, value_101, value_103)
                    return _Function(unit_a75de213592d.fn_resource_0_mjs_t2p_async_1100_1180_1320__d3494ea35f, invoke, clone, state._function_code(unit_a75de213592d.fn_resource_0_mjs_t2p_async_1100_1180_1320__d3494ea35f), (state, capture0, capture1, capture2,))
                value_104 = _roots.keep(value_97(value_92, value_94, value_96))
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_90, value_105)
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

_linked_fn_resource_0_mjs_t2p_async_5497_5491_6369__5870b98db8 = False
def fn_resource_0_mjs_t2p_async_5497_5491_6369__5870b98db8(state, local_t2p_l306_e215249c92_0, local_t2p_l307_165bfd6498_1, local_t2p_l308_3e54626ab3_2, local_t2p_l309_1a90556cb8_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_5491_6369__5870b98db8"
    global _linked_fn_resource_0_mjs_t2p_async_5497_5491_6369__5870b98db8, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_async_5497_5491_6369__5870b98db8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_async_5497_5491_6369__5870b98db8 = True
    with state._heap.frame(state, (local_t2p_l306_e215249c92_0, local_t2p_l307_165bfd6498_1, local_t2p_l308_3e54626ab3_2, local_t2p_l309_1a90556cb8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l309_1a90556cb8_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_6, value_8)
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

_linked_fn_resource_0_mjs_t2p_async_5497_5902_5932__17893179c8 = False
def fn_resource_0_mjs_t2p_async_5497_5902_5932__17893179c8(state, local_t2p_l386_24bcf44e94_0, local_t2p_l387_4172b1a838_1, local_t2p_l388_6f31287587_2, local_t2p_l389_3da7494dc8_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_5902_5932__17893179c8"
    global _linked_fn_resource_0_mjs_t2p_async_5497_5902_5932__17893179c8, unit_3d0c4d3b503e, unit_a28d0c353178, unit_ad0ba3e4a0c1, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_async_5497_5902_5932__17893179c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_async_5497_5902_5932__17893179c8 = True
    with state._heap.frame(state, (local_t2p_l386_24bcf44e94_0, local_t2p_l387_4172b1a838_1, local_t2p_l388_6f31287587_2, local_t2p_l389_3da7494dc8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l389_3da7494dc8_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l389_3da7494dc8_3.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("window_5835")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_11, value_13)
                        value_15 = value_14
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l390_a7b6cdc305_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l390_a7b6cdc305_16)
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
                    value_18 = local_t2p_l390_a7b6cdc305_16
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_19)
                    if value_20:
                        value_22 = local_t2p_l390_a7b6cdc305_16
                        value_21 = value_22
                    else:
                        value_23 = local_t2p_l389_3da7494dc8_3.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("document_5868")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_27, value_29)
                        value_31 = value_30
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_21 = value_32
                    value_33 = _roots.keep(value_21)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_34)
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
                value_36 = local_t2p_l389_3da7494dc8_3.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l386_24bcf44e94_0.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l387_4172b1a838_1.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l388_6f31287587_2.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                def value_44(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_5497_5899_5991__efa08349ca(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_45 = capture0.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture1.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture2.get()
                        value_50 = _Cell(value_49)
                        return value_44(value_46, value_48, value_50)
                    return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_5497_5899_5991__efa08349ca, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_5497_5899_5991__efa08349ca), (state, capture0, capture1, capture2,))
                value_51 = _roots.keep(value_44(value_39, value_41, value_43))
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_37, value_52)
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

_linked_fn_resource_0_mjs_t2p_async_5497_5877_5898__e1c309b27f = False
def fn_resource_0_mjs_t2p_async_5497_5877_5898__e1c309b27f(state, local_t2p_l395_a63f6b0a08_0, local_t2p_l396_9ca710b6bd_1, local_t2p_l397_42544d1d8d_2, local_t2p_l398_6356d2a8f4_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_5877_5898__e1c309b27f"
    global _linked_fn_resource_0_mjs_t2p_async_5497_5877_5898__e1c309b27f, unit_508c2b477129, unit_a28d0c353178, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_5497_5877_5898__e1c309b27f:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_5497_5877_5898__e1c309b27f = True
    with state._heap.frame(state, (local_t2p_l395_a63f6b0a08_0, local_t2p_l396_9ca710b6bd_1, local_t2p_l397_42544d1d8d_2, local_t2p_l398_6356d2a8f4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l398_6356d2a8f4_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l398_6356d2a8f4_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("frame_5523")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("contentDocument")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_14)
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
                value_16 = local_t2p_l398_6356d2a8f4_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l395_a63f6b0a08_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l396_9ca710b6bd_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l397_42544d1d8d_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_508c2b477129.fn_resource_0_mjs_t2p_async_5497_5868_5876__9a13caf235(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture1.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture2.get()
                        value_30 = _Cell(value_29)
                        return value_24(value_26, value_28, value_30)
                    return _Function(unit_508c2b477129.fn_resource_0_mjs_t2p_async_5497_5868_5876__9a13caf235, invoke, clone, state._function_code(unit_508c2b477129.fn_resource_0_mjs_t2p_async_5497_5868_5876__9a13caf235), (state, capture0, capture1, capture2,))
                value_31 = _roots.keep(value_24(value_19, value_21, value_23))
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_32)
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

_linked_fn_resource_0_mjs_t2p_async_5497_5842_5861__dc2c13e48f = False
def fn_resource_0_mjs_t2p_async_5497_5842_5861__dc2c13e48f(state, local_t2p_l403_6b35d8057f_0, local_t2p_l404_5f22ac6c13_1, local_t2p_l405_1e5446f27f_2, local_t2p_l406_d8306e591d_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_5842_5861__dc2c13e48f"
    global _linked_fn_resource_0_mjs_t2p_async_5497_5842_5861__dc2c13e48f, unit_a28d0c353178, unit_e54da5a4103e, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_5497_5842_5861__dc2c13e48f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_5497_5842_5861__dc2c13e48f = True
    with state._heap.frame(state, (local_t2p_l403_6b35d8057f_0, local_t2p_l404_5f22ac6c13_1, local_t2p_l405_1e5446f27f_2, local_t2p_l406_d8306e591d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l406_d8306e591d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l406_d8306e591d_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("frame_5523")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("contentWindow")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_14)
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
                value_16 = local_t2p_l406_d8306e591d_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l403_6b35d8057f_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l404_5f22ac6c13_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l405_1e5446f27f_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_e54da5a4103e.fn_resource_0_mjs_t2p_async_5497_5835_5841__224700a826(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture1.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture2.get()
                        value_30 = _Cell(value_29)
                        return value_24(value_26, value_28, value_30)
                    return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_async_5497_5835_5841__224700a826, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_async_5497_5835_5841__224700a826), (state, capture0, capture1, capture2,))
                value_31 = _roots.keep(value_24(value_19, value_21, value_23))
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_32)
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

_linked_fn_resource_0_mjs_t2p_call_3331____fbad64745d = False
def fn_resource_0_mjs_t2p_call_3331____fbad64745d(state, local_t2p_l942_ac09700e8a_0, local_t2p_l943_4bfd2f2df0_1, local_t2p_l944_216d3a158f_2, local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4, local_t2p_l947_dfaeb78d22_5, local_t2p_l948_6a49b6293e_6):
    "Generated function: fn_resource_0_mjs_t2p_call_3331____fbad64745d"
    global _linked_fn_resource_0_mjs_t2p_call_3331____fbad64745d, unit_6f581fc356f0, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_3331____fbad64745d:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_3331____fbad64745d = True
    with state._heap.frame(state, (local_t2p_l942_ac09700e8a_0, local_t2p_l943_4bfd2f2df0_1, local_t2p_l944_216d3a158f_2, local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4, local_t2p_l947_dfaeb78d22_5, local_t2p_l948_6a49b6293e_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l942_ac09700e8a_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l943_4bfd2f2df0_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l944_216d3a158f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l948_6a49b6293e_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l945_8ae1cd3c16_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l946_98d75d0a2a_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l948_6a49b6293e_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l948_6a49b6293e_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_fn_3331____65b0ce5ae0(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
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

_linked_fn_resource_0_mjs_t2p_async_3134_3261_3266__3e321787e2 = False
def fn_resource_0_mjs_t2p_async_3134_3261_3266__3e321787e2(state, local_t2p_l974_6c445a6902_0, local_t2p_l975_343ca477a0_1, local_t2p_l976_f1addb610b_2, local_t2p_l977_5ddcbbd744_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3261_3266__3e321787e2"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3261_3266__3e321787e2, unit_a28d0c353178, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3261_3266__3e321787e2:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_async_3134_3261_3266__3e321787e2 = True
    with state._heap.frame(state, (local_t2p_l974_6c445a6902_0, local_t2p_l975_343ca477a0_1, local_t2p_l976_f1addb610b_2, local_t2p_l977_5ddcbbd744_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l977_5ddcbbd744_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("cause_3261")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l977_5ddcbbd744_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_6, value_7, value_11)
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
                value_13 = local_t2p_l977_5ddcbbd744_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l974_6c445a6902_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l975_343ca477a0_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l976_f1addb610b_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_3134_3267_3312__855ebd6990(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_3134_3267_3312__855ebd6990, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_3134_3267_3312__855ebd6990), (state, capture0, capture1, capture2,))
                value_28 = _roots.keep(value_21(value_16, value_18, value_20))
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_29)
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

_linked_fn_resource_0_mjs_t2p_method_4865____06fb904651 = False
def fn_resource_0_mjs_t2p_method_4865____06fb904651(state, local_t2p_l1088_6ec90a5108_0, local_t2p_l1089_a8052eb324_1, local_t2p_l1090_04032e6ced_2, local_t2p_l1091_b2f5ec971b_3, local_t2p_l1092_b1d9b8ff39_4, local_t2p_l1093_c475a4fb51_5):
    "Generated function: fn_resource_0_mjs_t2p_method_4865____06fb904651"
    global _linked_fn_resource_0_mjs_t2p_method_4865____06fb904651, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_4865____06fb904651:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_4865____06fb904651 = True
    with state._heap.frame(state, (local_t2p_l1088_6ec90a5108_0, local_t2p_l1089_a8052eb324_1, local_t2p_l1090_04032e6ced_2, local_t2p_l1091_b2f5ec971b_3, local_t2p_l1092_b1d9b8ff39_4, local_t2p_l1093_c475a4fb51_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l1091_b2f5ec971b_3.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("closed")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_11)
                        value_13 = not (value_12)
                        value_14 = value_13
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1094_94c0690383_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1094_94c0690383_15)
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
                    value_17 = local_t2p_l1094_94c0690383_15
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_18)
                    if value_19:
                        value_21 = local_t2p_l1091_b2f5ec971b_3.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("options")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("signal")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("aborted")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_28, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_31)
                        value_33 = not (value_32)
                        value_34 = value_33
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_34,))
                        _stmt_stack[-1].append(value_35)
                        value_20 = value_35
                    else:
                        value_36 = local_t2p_l1094_94c0690383_15
                        value_20 = value_36
                    value_37 = _roots.keep(value_20)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_38)
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_40)
                        raise _Return(value_40)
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
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l1089_a8052eb324_1.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("ScriptRealmError")
                _stmt_stack[-1].append(value_45)
                value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_48)
                                local_t2p_l1095_baf5403672_48 = value_48
                                _roots.scopes[-1].append(local_t2p_l1095_baf5403672_48)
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
                                value_50 = local_t2p_l1095_baf5403672_48
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell("stage")
                                _stmt_stack[-1].append(value_52)
                                value_53 = local_t2p_l1092_b1d9b8ff39_4.get()
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_51, value_52, value_54)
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
                                value_56 = local_t2p_l1095_baf5403672_48
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = _Cell("realmId")
                                _stmt_stack[-1].append(value_58)
                                value_59 = local_t2p_l1091_b2f5ec971b_3.get()
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell("id")
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_60, value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_57, value_58, value_63)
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
                                value_65 = local_t2p_l1095_baf5403672_48
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell("message")
                                _stmt_stack[-1].append(value_67)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_68 = _Cell("JSON")
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _Cell(True)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_68, value_69)
                                        _stmt_stack[-1].append(value_70)
                                        local_t2p_l1096_5d05e007d6_70 = value_70
                                        _roots.scopes[-1].append(local_t2p_l1096_5d05e007d6_70)
                                    with _roots.heap.statement_context:
                                        value_72 = local_t2p_l1096_5d05e007d6_70
                                        value_73 = _Cell(value_72)
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = "stringify"
                                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_74,))
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_73, value_76)
                                        _stmt_stack[-1].append(value_77)
                                        local_t2p_l1097_e0f447ecb2_77 = value_77
                                        _roots.scopes[-1].append(local_t2p_l1097_e0f447ecb2_77)
                                    with _roots.heap.statement_context:
                                        value_79 = local_t2p_l1096_5d05e007d6_70
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = local_t2p_l1097_e0f447ecb2_77
                                        value_82 = _Cell(value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_80, value_82)
                                        _stmt_stack[-1].append(value_83)
                                        local_t2p_l1098_5d247c8d0c_83 = value_83
                                        _roots.scopes[-1].append(local_t2p_l1098_5d247c8d0c_83)
                                    value_85 = local_t2p_l1098_5d247c8d0c_83
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = local_t2p_l1096_5d05e007d6_70
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = local_t2p_l1097_e0f447ecb2_77
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_91 = local_t2p_l1091_b2f5ec971b_3.get()
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = _Cell(value_91)
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = _Cell("id")
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_92, value_93)
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = _Cell(value_94)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = _roots.keep(_Vector([value_95], 1))
                                            local_t2p_l1099_8ad209721c_96 = _roots.bind(_Cell(value_96))
                                        value_98 = _roots.keep(local_t2p_l1099_8ad209721c_96)
                                        value_99 = value_98
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_86, value_88, value_90, value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = value_101
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_103)
                                value_105 = value_104 + " is disposed"
                                value_106 = "script-realms: " + value_105
                                value_107 = value_106
                                value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_107,))
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_66, value_67, value_109)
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
                                value_111 = local_t2p_l1095_baf5403672_48
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = local_t2p_l1093_c475a4fb51_5.get()
                                _stmt_stack[-1].append(value_113)
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                with _roots.heap.scope_context:
                                    try:
                                        value_115 = 0.0
                                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_115,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = value_117
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_114, value_119)
                                value_121 = value_120
                                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_121,))
                                _stmt_stack[-1].append(value_122)
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_123)
                                if value_124:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_126 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_126)
                                            local_t2p_l1100_f951e1fb31_126 = value_126
                                            _roots.scopes[-1].append(local_t2p_l1100_f951e1fb31_126)
                                        value_128 = local_t2p_l1100_f951e1fb31_126
                                        value_129 = value_128
                                    value_125 = value_129
                                else:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_130 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_130)
                                            local_t2p_l1101_34f40f1705_130 = value_130
                                            _roots.scopes[-1].append(local_t2p_l1101_34f40f1705_130)
                                        with _roots.heap.statement_context:
                                            value_132 = local_t2p_l1101_34f40f1705_130
                                            value_133 = _Cell(value_132)
                                            _stmt_stack[-1].append(value_133)
                                            value_134 = _Cell("url")
                                            _stmt_stack[-1].append(value_134)
                                            value_135 = local_t2p_l1093_c475a4fb51_5.get()
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = _Cell(value_135)
                                            _stmt_stack[-1].append(value_136)
                                            value_137 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_133, value_134, value_136)
                                        value_138 = local_t2p_l1101_34f40f1705_130
                                        value_139 = value_138
                                    value_125 = value_139
                                value_140 = _Cell(value_125)
                                _stmt_stack[-1].append(value_140)
                                value_141 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_112, value_140)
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
                                value_142 = local_t2p_l1095_baf5403672_48
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = _Cell("cause")
                                _stmt_stack[-1].append(value_144)
                                value_145 = local_t2p_l1091_b2f5ec971b_3.get()
                                _stmt_stack[-1].append(value_145)
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                value_147 = _Cell("options")
                                _stmt_stack[-1].append(value_147)
                                value_148 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_146, value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = _Cell(value_148)
                                _stmt_stack[-1].append(value_149)
                                value_150 = _Cell("signal")
                                _stmt_stack[-1].append(value_150)
                                value_151 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_149, value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = _Cell(value_151)
                                _stmt_stack[-1].append(value_152)
                                value_153 = _Cell("reason")
                                _stmt_stack[-1].append(value_153)
                                value_154 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_152, value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_143, value_144, value_155)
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
                            value_157 = local_t2p_l1095_baf5403672_48
                            value_158 = value_157
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = _roots.keep(_Vector([value_159], 1))
                        local_t2p_l1102_f3c56e2d52_160 = _roots.bind(_Cell(value_160))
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
                    value_162 = _roots.keep(local_t2p_l1102_f3c56e2d52_160)
                    value_163 = value_162
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_47, value_164)
                _stmt_stack[-1].append(value_165)
                raise _Thrown("_exception_1aae260824799b", value_165, True)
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
                value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_166)
                raise _Return(value_166)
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

_linked_fn_resource_0_mjs_t2p_fn_6968____4f280d2303 = False
def fn_resource_0_mjs_t2p_fn_6968____4f280d2303(state, local_t2p_l1234_31d2410eb2_0, local_t2p_l1235_32a929953e_1, local_t2p_l1236_b2972e2f1a_2, local_t2p_l1237_51684aa8a9_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_6968____4f280d2303"
    global _linked_fn_resource_0_mjs_t2p_fn_6968____4f280d2303, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_6968____4f280d2303:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_6968____4f280d2303 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1234_31d2410eb2_0, local_t2p_l1235_32a929953e_1, local_t2p_l1236_b2972e2f1a_2, local_t2p_l1237_51684aa8a9_3, _leaf_result))

_linked_fn_resource_0_mjs_t2p_call_7167____641e9e18d0 = False
def fn_resource_0_mjs_t2p_call_7167____641e9e18d0(state, local_t2p_l1286_6858a65314_0, local_t2p_l1287_6c91ae2312_1, local_t2p_l1288_bb17b16ab2_2, local_t2p_l1289_4acf7b4858_3):
    "Generated function: fn_resource_0_mjs_t2p_call_7167____641e9e18d0"
    global _linked_fn_resource_0_mjs_t2p_call_7167____641e9e18d0, unit_6f581fc356f0, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_7167____641e9e18d0:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_7167____641e9e18d0 = True
    with state._heap.frame(state, (local_t2p_l1286_6858a65314_0, local_t2p_l1287_6c91ae2312_1, local_t2p_l1288_bb17b16ab2_2, local_t2p_l1289_4acf7b4858_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1289_4acf7b4858_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1286_6858a65314_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1287_6c91ae2312_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1289_4acf7b4858_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_fn_7167____4c28c58cab(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn_resource_0_mjs_t2p_fn_7748____a447d88b1e = False
def fn_resource_0_mjs_t2p_fn_7748____a447d88b1e(state, local_t2p_l1327_535037eea0_0, local_t2p_l1328_df27689e03_1, local_t2p_l1329_27b9b079a7_2, local_t2p_l1330_c9453930cf_3, local_t2p_l1331_4485f46601_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_7748____a447d88b1e"
    global _linked_fn_resource_0_mjs_t2p_fn_7748____a447d88b1e, unit_3d0c4d3b503e, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_fn_7748____a447d88b1e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_fn_7748____a447d88b1e = True
    with state._heap.frame(state, (local_t2p_l1327_535037eea0_0, local_t2p_l1328_df27689e03_1, local_t2p_l1329_27b9b079a7_2, local_t2p_l1330_c9453930cf_3, local_t2p_l1331_4485f46601_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1331_4485f46601_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_129009____7c55b82138(state, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_9,))
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = "function"
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_11, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_18)
                if value_19:
                    value_21 = local_t2p_l1331_4485f46601_4.get()
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_23)
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    with _roots.heap.scope_context:
                        try:
                            value_25 = _Vector([], 0)
                            local_t2p_l1332_d3a753b02b_25 = _roots.bind(_Cell(value_25))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_27 = _roots.keep(local_t2p_l1332_d3a753b02b_25)
                        value_28 = value_27
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell("label")
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell(True)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_22, value_24, value_29, value_30, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_20 = value_32
                else:
                    value_33 = local_t2p_l1331_4485f46601_4.get()
                    _stmt_stack[-1].append(value_33)
                    value_20 = value_33
                _roots.operands[0].append(value_20)
                return value_20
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
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_34)
                return value_34
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_20396____d374745b9c = False
def fn_resource_0_mjs_t2p_fn_20396____d374745b9c(state, local_t2p_l1351_23c3010850_0, local_t2p_l1352_e7558644dc_1, local_t2p_l1353_bd557e7b70_2, local_t2p_l1354_a2d2b0bb8e_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_20396____d374745b9c"
    global _linked_fn_resource_0_mjs_t2p_fn_20396____d374745b9c, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_20396____d374745b9c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_20396____d374745b9c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1351_23c3010850_0, local_t2p_l1352_e7558644dc_1, local_t2p_l1353_bd557e7b70_2, local_t2p_l1354_a2d2b0bb8e_3, _leaf_result))

_linked_fn_resource_0_mjs_t2p_call_15906____b9d06963a1 = False
def fn_resource_0_mjs_t2p_call_15906____b9d06963a1(state, local_t2p_l2457_9f6f6f6ea3_0, local_t2p_l2458_3038aeeae7_1, local_t2p_l2459_fbdadc2596_2, local_t2p_l2460_906edaa89e_3, local_t2p_l2461_abb745b547_4):
    "Generated function: fn_resource_0_mjs_t2p_call_15906____b9d06963a1"
    global _linked_fn_resource_0_mjs_t2p_call_15906____b9d06963a1, unit_508c2b477129, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_15906____b9d06963a1:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_15906____b9d06963a1 = True
    with state._heap.frame(state, (local_t2p_l2457_9f6f6f6ea3_0, local_t2p_l2458_3038aeeae7_1, local_t2p_l2459_fbdadc2596_2, local_t2p_l2460_906edaa89e_3, local_t2p_l2461_abb745b547_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2457_9f6f6f6ea3_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2458_3038aeeae7_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2459_fbdadc2596_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2460_906edaa89e_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2461_abb745b547_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_508c2b477129.fn_resource_0_mjs_t2p_method_15906____f632e48a49(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn_resource_0_mjs_t2p_call_17983____d104f437f1 = False
def fn_resource_0_mjs_t2p_call_17983____d104f437f1(state, local_t2p_l2547_3033cc2a87_0, local_t2p_l2548_f7114f6555_1, local_t2p_l2549_8e839331d5_2, local_t2p_l2550_631005aba6_3, local_t2p_l2551_8c75d7a2aa_4):
    "Generated function: fn_resource_0_mjs_t2p_call_17983____d104f437f1"
    global _linked_fn_resource_0_mjs_t2p_call_17983____d104f437f1, unit_8bbb157562b1, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_call_17983____d104f437f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_call_17983____d104f437f1 = True
    with state._heap.frame(state, (local_t2p_l2547_3033cc2a87_0, local_t2p_l2548_f7114f6555_1, local_t2p_l2549_8e839331d5_2, local_t2p_l2550_631005aba6_3, local_t2p_l2551_8c75d7a2aa_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2547_3033cc2a87_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2548_f7114f6555_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2549_8e839331d5_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2550_631005aba6_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2551_8c75d7a2aa_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2551_8c75d7a2aa_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_method_17983____96f697bd07(state, value_7, value_9, value_11, value_13, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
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

_linked_fn_resource_0_mjs_t2p_call_18693____e99ee69264 = False
def fn_resource_0_mjs_t2p_call_18693____e99ee69264(state, local_t2p_l2683_2c4d508d0a_0, local_t2p_l2684_a256f8fb03_1, local_t2p_l2685_0a225134e0_2, local_t2p_l2686_8b4b91ee4f_3, local_t2p_l2687_833913b5b0_4):
    "Generated function: fn_resource_0_mjs_t2p_call_18693____e99ee69264"
    global _linked_fn_resource_0_mjs_t2p_call_18693____e99ee69264, unit_2d3b924127bd, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_18693____e99ee69264:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_18693____e99ee69264 = True
    with state._heap.frame(state, (local_t2p_l2683_2c4d508d0a_0, local_t2p_l2684_a256f8fb03_1, local_t2p_l2685_0a225134e0_2, local_t2p_l2686_8b4b91ee4f_3, local_t2p_l2687_833913b5b0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2683_2c4d508d0a_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2684_a256f8fb03_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2685_0a225134e0_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2686_8b4b91ee4f_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2687_833913b5b0_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_method_18693____1454691815(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn_resource_0_mjs_t2p_fn_25359____7ec5d890f7 = False
def fn_resource_0_mjs_t2p_fn_25359____7ec5d890f7(state, local_t2p_l3034_9f4bb6f805_0, local_t2p_l3035_32874fe6b3_1, local_t2p_l3036_ba51f21126_2, local_t2p_l3037_3ccd2fb82a_3, local_t2p_l3038_c15ea71d55_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_25359____7ec5d890f7"
    global _linked_fn_resource_0_mjs_t2p_fn_25359____7ec5d890f7, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_25359____7ec5d890f7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_25359____7ec5d890f7 = True
    with state._heap.frame(state, (local_t2p_l3034_9f4bb6f805_0, local_t2p_l3035_32874fe6b3_1, local_t2p_l3036_ba51f21126_2, local_t2p_l3037_3ccd2fb82a_3, local_t2p_l3038_c15ea71d55_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l3034_9f4bb6f805_0.get()
                        local_t2p_l3039_8ad486381d_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l3039_8ad486381d_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l3039_8ad486381d_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "subscribe"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l3040_8d4f556b85_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l3040_8d4f556b85_13)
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
                        value_15 = local_t2p_l3039_8ad486381d_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l3040_8d4f556b85_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l3041_22d1556d89_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l3041_22d1556d89_19)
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
                    value_21 = local_t2p_l3041_22d1556d89_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l3039_8ad486381d_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l3040_8d4f556b85_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        try:
                            value_27 = local_t2p_l3038_c15ea71d55_4.get()
                            value_28 = _Cell(value_27)
                            value_29 = _Vector([value_28], 1)
                            local_t2p_l3042_efd38612e3_29 = _roots.bind(_Cell(value_29))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_31 = _roots.keep(local_t2p_l3042_efd38612e3_29)
                        value_32 = value_31
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_22, value_24, value_26, value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = value_34
                _roots.operands[0].append(value_35)
                return value_35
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

_linked_fn_resource_0_mjs_t2p_call_25647____166e0ab430 = False
def fn_resource_0_mjs_t2p_call_25647____166e0ab430(state, local_t2p_l3102_e6b468c85a_0, local_t2p_l3103_a6426f0e42_1, local_t2p_l3104_9f7f2b62e2_2, local_t2p_l3105_6e629efb99_3, local_t2p_l3106_0b7e172603_4, local_t2p_l3107_3d5b985799_5, local_t2p_l3108_67448000dc_6):
    "Generated function: fn_resource_0_mjs_t2p_call_25647____166e0ab430"
    global _linked_fn_resource_0_mjs_t2p_call_25647____166e0ab430, unit_0f7ae018257e
    if not _linked_fn_resource_0_mjs_t2p_call_25647____166e0ab430:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        _linked_fn_resource_0_mjs_t2p_call_25647____166e0ab430 = True
    with state._heap.frame(state, (local_t2p_l3102_e6b468c85a_0, local_t2p_l3103_a6426f0e42_1, local_t2p_l3104_9f7f2b62e2_2, local_t2p_l3105_6e629efb99_3, local_t2p_l3106_0b7e172603_4, local_t2p_l3107_3d5b985799_5, local_t2p_l3108_67448000dc_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3102_e6b468c85a_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3103_a6426f0e42_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3104_9f7f2b62e2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3108_67448000dc_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3105_6e629efb99_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3106_0b7e172603_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3107_3d5b985799_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_0f7ae018257e.fn_resource_0_mjs_t2p_fn_25647____7f8a9bc276(state, value_9, value_11, value_13, value_15, value_17, value_19, value_21)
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

_linked_fn_resource_0_mjs_t2p_fn_26336____37b8d618f2 = False
def fn_resource_0_mjs_t2p_fn_26336____37b8d618f2(state, local_t2p_l3143_0c6658a7c8_0, local_t2p_l3144_61af49c519_1, local_t2p_l3145_8fe8ab4370_2, local_t2p_l3146_dd96ffb509_3, local_t2p_l3147_4b245c88ca_4, local_t2p_l3148_6f6045b7e7_5, local_t2p_l3149_b822c2e052_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_26336____37b8d618f2"
    global _linked_fn_resource_0_mjs_t2p_fn_26336____37b8d618f2, unit_51fda80c043a, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_26336____37b8d618f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_26336____37b8d618f2 = True
    with state._heap.frame(state, (local_t2p_l3143_0c6658a7c8_0, local_t2p_l3144_61af49c519_1, local_t2p_l3145_8fe8ab4370_2, local_t2p_l3146_dd96ffb509_3, local_t2p_l3147_4b245c88ca_4, local_t2p_l3148_6f6045b7e7_5, local_t2p_l3149_b822c2e052_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3149_b822c2e052_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructurable_381434___0017f20676(state, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l3150_e6c8b2b259_10 = value_10
                _roots.scopes[-1].append(local_t2p_l3150_e6c8b2b259_10)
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
                value_12 = local_t2p_l3150_e6c8b2b259_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("binding")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l3151_dfbaa1d4ad_15 = value_15
                _roots.scopes[-1].append(local_t2p_l3151_dfbaa1d4ad_15)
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
                value_17 = local_t2p_l3150_e6c8b2b259_10
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("children")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l3152_f7d00e373d_20 = value_20
                _roots.scopes[-1].append(local_t2p_l3152_f7d00e373d_20)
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
                        value_22 = 0.0
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_22,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l3143_0c6658a7c8_0.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell("jsx")
                    _stmt_stack[-1].append(value_28)
                    value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_27, value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l3144_61af49c519_1.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("Provider")
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_41)
                                local_t2p_l3153_374439c096_41 = value_41
                                _roots.scopes[-1].append(local_t2p_l3153_374439c096_41)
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
                                value_43 = local_t2p_l3153_374439c096_41
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell("value")
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l3151_dfbaa1d4ad_15
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_44, value_45, value_47)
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
                                value_49 = local_t2p_l3153_374439c096_41
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell("children")
                                _stmt_stack[-1].append(value_51)
                                value_52 = local_t2p_l3152_f7d00e373d_20
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_50, value_51, value_53)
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
                            value_55 = local_t2p_l3153_374439c096_41
                            value_56 = value_55
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _roots.keep(_Vector([value_40, value_57], 2))
                        local_t2p_l3154_7cdae9ef5a_58 = _roots.bind(_Cell(value_58))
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
                    value_60 = _roots.keep(local_t2p_l3154_7cdae9ef5a_58)
                    value_61 = value_60
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("")
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(False)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_31, value_33, value_62, value_63, value_64)
                _stmt_stack[-1].append(value_65)
                _roots.operands[0].append(value_65)
                return value_65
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
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_66)
                return value_66
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_26720____4b697e3a96 = False
def fn_resource_0_mjs_t2p_fn_26720____4b697e3a96(state, local_t2p_l3185_a63379f993_0, local_t2p_l3186_8ceb180a2d_1, local_t2p_l3187_dca8c4f939_2, local_t2p_l3188_4fe2df96cb_3, local_t2p_l3189_a2b5e28346_4, local_t2p_l3190_f6a9bad66b_5, local_t2p_l3191_8c5e46d609_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_26720____4b697e3a96"
    global _linked_fn_resource_0_mjs_t2p_fn_26720____4b697e3a96, unit_3d0c4d3b503e, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_resource_0_mjs_t2p_fn_26720____4b697e3a96:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_resource_0_mjs_t2p_fn_26720____4b697e3a96 = True
    with state._heap.frame(state, (local_t2p_l3185_a63379f993_0, local_t2p_l3186_8ceb180a2d_1, local_t2p_l3187_dca8c4f939_2, local_t2p_l3188_4fe2df96cb_3, local_t2p_l3189_a2b5e28346_4, local_t2p_l3190_f6a9bad66b_5, local_t2p_l3191_8c5e46d609_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3191_8c5e46d609_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    try:
                        value_10 = 0.0
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_10,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_12)
                    value_13 = value_12
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_9, value_14)
                value_16 = not (value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l3185_a63379f993_0.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        with _roots.heap.scope_context:
                            try:
                                value_27 = local_t2p_l3191_8c5e46d609_6.get()
                                value_28 = _Cell(value_27)
                                value_29 = _Vector([value_28], 1)
                                local_t2p_l3192_06a636a8fc_29 = _roots.bind(_Cell(value_29))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_31 = _roots.keep(local_t2p_l3192_06a636a8fc_29)
                            value_32 = value_31
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell("observableHook")
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(True)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_24, value_26, value_33, value_34, value_35)
                        _stmt_stack[-1].append(value_36)
                        _roots.operands[0].append(value_36)
                        return value_36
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
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l3186_8ceb180a2d_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                _stmt_stack[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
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
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_40)
                return value_40
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_30049____59ec66bcdd = False
def fn_resource_0_mjs_t2p_fn_30049____59ec66bcdd(state, local_t2p_l3505_0ef5cbbeff_0, local_t2p_l3506_929d39f650_1, local_t2p_l3507_bf992c9323_2, local_t2p_l3508_14f6fda606_3, local_t2p_l3509_788933d7f7_4, local_t2p_l3510_586e24daff_5, local_t2p_l3511_9738c226ab_6, local_t2p_l3512_a2e7c0e192_7, local_t2p_l3513_0910ba6052_8, local_t2p_l3514_2caed95f5c_9, local_t2p_l3515_b4677c6b58_10):
    "Generated function: fn_resource_0_mjs_t2p_fn_30049____59ec66bcdd"
    global _linked_fn_resource_0_mjs_t2p_fn_30049____59ec66bcdd, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_30049____59ec66bcdd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_30049____59ec66bcdd = True
    with state._heap.frame(state, (local_t2p_l3505_0ef5cbbeff_0, local_t2p_l3506_929d39f650_1, local_t2p_l3507_bf992c9323_2, local_t2p_l3508_14f6fda606_3, local_t2p_l3509_788933d7f7_4, local_t2p_l3510_586e24daff_5, local_t2p_l3511_9738c226ab_6, local_t2p_l3512_a2e7c0e192_7, local_t2p_l3513_0910ba6052_8, local_t2p_l3514_2caed95f5c_9, local_t2p_l3515_b4677c6b58_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = _Cell("declared")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l3516_e07b388e01_14 = value_14
                _roots.scopes[-1].append(local_t2p_l3516_e07b388e01_14)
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
                        value_16 = local_t2p_l3507_bf992c9323_2.get()
                        local_t2p_l3517_1f7079b303_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l3517_1f7079b303_16)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l3517_1f7079b303_16
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = "isLive"
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l3518_28d777ea8c_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l3518_28d777ea8c_23)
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
                        value_25 = local_t2p_l3517_1f7079b303_16
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l3518_28d777ea8c_23
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_26, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l3519_dbdc835dd2_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l3519_dbdc835dd2_29)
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
                    value_31 = local_t2p_l3519_dbdc835dd2_29
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l3517_1f7079b303_16
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l3518_28d777ea8c_23
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    with _roots.heap.scope_context:
                        try:
                            value_37 = local_t2p_l3508_14f6fda606_3.get()
                            value_38 = _Cell(value_37)
                            value_39 = _Vector([value_38], 1)
                            local_t2p_l3520_c02420ab6d_39 = _roots.bind(_Cell(value_39))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_41 = _roots.keep(local_t2p_l3520_c02420ab6d_39)
                        value_42 = value_41
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_32, value_34, value_36, value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_46)
                value_48 = not (value_47)
                value_49 = value_48
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_49,))
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_51)
                if value_52:
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l3505_0ef5cbbeff_0.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell("StaleAuthorizationError")
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_56, value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_60 = local_t2p_l3513_0910ba6052_8.get()
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_61)
                                value_63 = value_62 + "') from a disposed registration"
                                value_64 = "renderSlotChain('" + value_63
                                value_65 = value_64
                                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_65,))
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = _roots.keep(_Vector([value_67], 1))
                                local_t2p_l3521_fb1c2e12e7_68 = _roots.bind(_Cell(value_68))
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
                            value_70 = _roots.keep(local_t2p_l3521_fb1c2e12e7_68)
                            value_71 = value_70
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_59, value_72)
                        _stmt_stack[-1].append(value_73)
                        raise _Thrown("_exception_1aae260824799b", value_73, True)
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
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l3516_e07b388e01_14
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l3508_14f6fda606_3.get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell("children")
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_77, value_78)
                        _stmt_stack[-1].append(value_79)
                        local_t2p_l3522_5f6410ea34_79 = value_79
                        _roots.scopes[-1].append(local_t2p_l3522_5f6410ea34_79)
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
                    value_81 = local_t2p_l3522_5f6410ea34_79
                    value_82 = value_81.tag
                    value_83 = value_82 == 0
                    value_84 = value_83
                    if not value_83:
                        value_85 = local_t2p_l3522_5f6410ea34_79
                        value_86 = value_85.tag
                        value_87 = value_86 == 1
                        value_84 = value_87
                    if value_84:
                        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_89)
                        value_88 = value_89
                    else:
                        value_90 = local_t2p_l3522_5f6410ea34_79
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = local_t2p_l3513_0910ba6052_8.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_91, value_93)
                        _stmt_stack[-1].append(value_94)
                        value_88 = value_94
                    value_95 = _roots.keep(value_88)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_75, value_96)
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
                value_98 = local_t2p_l3516_e07b388e01_14
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                with _roots.heap.scope_context:
                    try:
                        value_102 = 0.0
                        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_102,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_104)
                    value_105 = value_104
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_101, value_106)
                value_108 = value_107
                value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_108,))
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_110)
                if value_111:
                    _stmt_stack.append([])
                    try:
                        value_112 = local_t2p_l3505_0ef5cbbeff_0.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell("SlotOwnershipError")
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_115, value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_119 = local_t2p_l3513_0910ba6052_8.get()
                                _stmt_stack[-1].append(value_119)
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_120)
                                value_122 = value_121 + "' is not declared by this entry's children"
                                value_123 = "slot '" + value_122
                                value_124 = value_123
                                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_124,))
                                _stmt_stack[-1].append(value_125)
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = _roots.keep(_Vector([value_126], 1))
                                local_t2p_l3523_aace615779_127 = _roots.bind(_Cell(value_127))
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
                            value_129 = _roots.keep(local_t2p_l3523_aace615779_127)
                            value_130 = value_129
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_118, value_131)
                        _stmt_stack[-1].append(value_132)
                        raise _Thrown("_exception_1aae260824799b", value_132, True)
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
            _stmt_stack.append([])
            try:
                value_133 = local_t2p_l3516_e07b388e01_14
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell("kind")
                _stmt_stack[-1].append(value_137)
                value_138 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_136, value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = "chain"
                value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_140,))
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_139, value_142)
                value_144 = not (value_143)
                value_145 = value_144
                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_145,))
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_147)
                if value_148:
                    _stmt_stack.append([])
                    try:
                        value_149 = local_t2p_l3505_0ef5cbbeff_0.get()
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(value_151)
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell("SlotOwnershipError")
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_152, value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_156 = local_t2p_l3513_0910ba6052_8.get()
                                _stmt_stack[-1].append(value_156)
                                value_157 = _Cell(value_156)
                                _stmt_stack[-1].append(value_157)
                                value_158 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_157)
                                value_159 = "slot '" + value_158
                                value_160 = local_t2p_l3516_e07b388e01_14
                                value_161 = _Cell(value_160)
                                _stmt_stack[-1].append(value_161)
                                value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = _Cell(value_162)
                                _stmt_stack[-1].append(value_163)
                                value_164 = _Cell("kind")
                                _stmt_stack[-1].append(value_164)
                                value_165 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_163, value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = _Cell(value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_166)
                                value_168 = value_167 + "', not 'chain' — use renderSlot"
                                value_169 = "' is declared '" + value_168
                                value_170 = value_159 + value_169
                                value_171 = value_170
                                value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_171,))
                                _stmt_stack[-1].append(value_172)
                                value_173 = _Cell(value_172)
                                _stmt_stack[-1].append(value_173)
                                value_174 = _roots.keep(_Vector([value_173], 1))
                                local_t2p_l3524_05413d4bbe_174 = _roots.bind(_Cell(value_174))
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
                            value_176 = _roots.keep(local_t2p_l3524_05413d4bbe_174)
                            value_177 = value_176
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_155, value_178)
                        _stmt_stack[-1].append(value_179)
                        raise _Thrown("_exception_1aae260824799b", value_179, True)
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_180 = 0.0
                        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_180,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_182 = local_t2p_l3506_929d39f650_1.get()
                    _stmt_stack[-1].append(value_182)
                    value_183 = _Cell(value_182)
                    _stmt_stack[-1].append(value_183)
                    value_184 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_183)
                    _stmt_stack[-1].append(value_184)
                    value_185 = _Cell(value_184)
                    _stmt_stack[-1].append(value_185)
                    value_186 = _Cell("jsx")
                    _stmt_stack[-1].append(value_186)
                    value_187 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_185, value_186)
                    _stmt_stack[-1].append(value_187)
                    value_188 = value_187
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(value_190)
                _stmt_stack[-1].append(value_191)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_192 = local_t2p_l3509_788933d7f7_4.get()
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_196 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_196)
                                local_t2p_l3525_593b4fd010_196 = value_196
                                _roots.scopes[-1].append(local_t2p_l3525_593b4fd010_196)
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
                                value_198 = local_t2p_l3525_593b4fd010_196
                                value_199 = _Cell(value_198)
                                _stmt_stack[-1].append(value_199)
                                value_200 = _Cell("slotKey")
                                _stmt_stack[-1].append(value_200)
                                value_201 = local_t2p_l3513_0910ba6052_8.get()
                                _stmt_stack[-1].append(value_201)
                                value_202 = _Cell(value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_199, value_200, value_202)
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
                                value_204 = local_t2p_l3525_593b4fd010_196
                                value_205 = _Cell(value_204)
                                _stmt_stack[-1].append(value_205)
                                value_206 = _Cell("ownerProps")
                                _stmt_stack[-1].append(value_206)
                                value_207 = local_t2p_l3514_2caed95f5c_9.get()
                                _stmt_stack[-1].append(value_207)
                                value_208 = _Cell(value_207)
                                _stmt_stack[-1].append(value_208)
                                value_209 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_205, value_206, value_208)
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
                                value_210 = local_t2p_l3525_593b4fd010_196
                                value_211 = _Cell(value_210)
                                _stmt_stack[-1].append(value_211)
                                value_212 = _Cell("opts")
                                _stmt_stack[-1].append(value_212)
                                value_213 = local_t2p_l3515_b4677c6b58_10.get()
                                _stmt_stack[-1].append(value_213)
                                value_214 = _Cell(value_213)
                                _stmt_stack[-1].append(value_214)
                                value_215 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_211, value_212, value_214)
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
                                value_216 = local_t2p_l3525_593b4fd010_196
                                value_217 = _Cell(value_216)
                                _stmt_stack[-1].append(value_217)
                                value_218 = _Cell("declaredInline")
                                _stmt_stack[-1].append(value_218)
                                value_219 = local_t2p_l3516_e07b388e01_14
                                value_220 = _Cell(value_219)
                                _stmt_stack[-1].append(value_220)
                                value_221 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_220)
                                _stmt_stack[-1].append(value_221)
                                value_222 = _Cell(value_221)
                                _stmt_stack[-1].append(value_222)
                                value_223 = _Cell("inline")
                                _stmt_stack[-1].append(value_223)
                                value_224 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_222, value_223)
                                _stmt_stack[-1].append(value_224)
                                value_225 = _Cell(value_224)
                                _stmt_stack[-1].append(value_225)
                                value_226 = True
                                value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_226,))
                                _stmt_stack[-1].append(value_227)
                                value_228 = _Cell(value_227)
                                _stmt_stack[-1].append(value_228)
                                value_229 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_225, value_228)
                                value_230 = value_229
                                value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_230,))
                                _stmt_stack[-1].append(value_231)
                                value_232 = _Cell(value_231)
                                _stmt_stack[-1].append(value_232)
                                value_233 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_217, value_218, value_232)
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
                                value_234 = local_t2p_l3525_593b4fd010_196
                                value_235 = _Cell(value_234)
                                _stmt_stack[-1].append(value_235)
                                value_236 = _Cell("moduleName")
                                _stmt_stack[-1].append(value_236)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_237 = local_t2p_l3508_14f6fda606_3.get()
                                        _stmt_stack[-1].append(value_237)
                                        value_238 = _Cell(value_237)
                                        _stmt_stack[-1].append(value_238)
                                        value_239 = _Cell("module")
                                        _stmt_stack[-1].append(value_239)
                                        value_240 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_238, value_239)
                                        _stmt_stack[-1].append(value_240)
                                        local_t2p_l3526_27624fa03f_240 = value_240
                                        _roots.scopes[-1].append(local_t2p_l3526_27624fa03f_240)
                                    value_242 = local_t2p_l3526_27624fa03f_240
                                    value_243 = value_242.tag
                                    value_244 = value_243 == 0
                                    value_245 = value_244
                                    if not value_244:
                                        value_246 = local_t2p_l3526_27624fa03f_240
                                        value_247 = value_246.tag
                                        value_248 = value_247 == 1
                                        value_245 = value_248
                                    if value_245:
                                        value_250 = ""
                                        value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_250,))
                                        _stmt_stack[-1].append(value_251)
                                        value_249 = value_251
                                    else:
                                        value_252 = local_t2p_l3526_27624fa03f_240
                                        value_249 = value_252
                                    value_253 = _roots.keep(value_249)
                                value_254 = _Cell(value_253)
                                _stmt_stack[-1].append(value_254)
                                value_255 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_235, value_236, value_254)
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
                            value_256 = local_t2p_l3525_593b4fd010_196
                            value_257 = value_256
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = _roots.keep(_Vector([value_195, value_258], 2))
                        local_t2p_l3527_7d4eef1602_259 = _roots.bind(_Cell(value_259))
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
                    value_261 = _roots.keep(local_t2p_l3527_7d4eef1602_259)
                    value_262 = value_261
                value_263 = _Cell(value_262)
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell("")
                _stmt_stack[-1].append(value_264)
                value_265 = _Cell(False)
                _stmt_stack[-1].append(value_265)
                value_266 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_189, value_191, value_263, value_264, value_265)
                _stmt_stack[-1].append(value_266)
                raise _Return(value_266)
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
                value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_267)
                raise _Return(value_267)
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

_linked_fn_resource_0_mjs_t2p_call_36468____461d06a6aa = False
def fn_resource_0_mjs_t2p_call_36468____461d06a6aa(state, local_t2p_l4164_58713f1c9c_0, local_t2p_l4165_ac2105b743_1, local_t2p_l4166_c48db76e68_2, local_t2p_l4167_de08d5752e_3, local_t2p_l4168_57de9573f2_4, local_t2p_l4169_1b4bcf0565_5):
    "Generated function: fn_resource_0_mjs_t2p_call_36468____461d06a6aa"
    global _linked_fn_resource_0_mjs_t2p_call_36468____461d06a6aa, unit_508c2b477129, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_36468____461d06a6aa:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_b as unit_508c2b477129
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_36468____461d06a6aa = True
    with state._heap.frame(state, (local_t2p_l4164_58713f1c9c_0, local_t2p_l4165_ac2105b743_1, local_t2p_l4166_c48db76e68_2, local_t2p_l4167_de08d5752e_3, local_t2p_l4168_57de9573f2_4, local_t2p_l4169_1b4bcf0565_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l4164_58713f1c9c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4165_ac2105b743_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4169_1b4bcf0565_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l4166_c48db76e68_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4167_de08d5752e_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4168_57de9573f2_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4169_1b4bcf0565_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_508c2b477129.fn_resource_0_mjs_t2p_fn_36468____b012e1df78(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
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

_linked_fn_resource_0_mjs_t2p_call_44334____9a71cbd471 = False
def fn_resource_0_mjs_t2p_call_44334____9a71cbd471(state, local_t2p_l4785_28fd8498b8_0, local_t2p_l4786_66378fbac0_1, local_t2p_l4787_b40804d4f5_2, local_t2p_l4788_39b74a836b_3, local_t2p_l4789_11122c4399_4, local_t2p_l4790_01d43a6452_5):
    "Generated function: fn_resource_0_mjs_t2p_call_44334____9a71cbd471"
    global _linked_fn_resource_0_mjs_t2p_call_44334____9a71cbd471, unit_36522bb3f655, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_44334____9a71cbd471:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_44334____9a71cbd471 = True
    with state._heap.frame(state, (local_t2p_l4785_28fd8498b8_0, local_t2p_l4786_66378fbac0_1, local_t2p_l4787_b40804d4f5_2, local_t2p_l4788_39b74a836b_3, local_t2p_l4789_11122c4399_4, local_t2p_l4790_01d43a6452_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l4785_28fd8498b8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4786_66378fbac0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4790_01d43a6452_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l4787_b40804d4f5_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4788_39b74a836b_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4789_11122c4399_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4790_01d43a6452_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_36522bb3f655.fn_resource_0_mjs_t2p_fn_44334____bceb8a2885(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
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

_linked_fn_resource_0_mjs_t2p_fn_46298____c307b4d2c1 = False
def fn_resource_0_mjs_t2p_fn_46298____c307b4d2c1(state, local_t2p_l4848_7e4efc549c_0, local_t2p_l4849_a78f045438_1, local_t2p_l4850_0f001422af_2, local_t2p_l4851_36d0339de4_3, local_t2p_l4852_b57aaf2bfe_4, local_t2p_l4853_e163f13481_5, local_t2p_l4854_e1d866f080_6, local_t2p_l4855_25cada338f_7, local_t2p_l4856_af654778d0_8, local_t2p_l4857_97918779c9_9, local_t2p_l4858_100dc5fad7_10, local_t2p_l4859_e5344d7d4f_11, local_t2p_l4860_678ff4e498_12, local_t2p_l4861_52fdc0f8e6_13, local_t2p_l4862_e63fd2945e_14, local_t2p_l4863_d0a4e54939_15, local_t2p_l4864_0bfcdc99e0_16, local_t2p_l4865_16bfa0e58b_17, local_t2p_l4866_f6f4008794_18, local_t2p_l4867_a8234e1415_19, local_t2p_l4868_19e87d6904_20, local_t2p_l4869_6e136328de_21, local_t2p_l4870_84406d2e43_22, local_t2p_l4871_f5fbb0fa9c_23, local_t2p_l4872_d5c9bf09f1_24, local_t2p_l4873_8423ebc60c_25, local_t2p_l4874_9c559fd729_26):
    "Generated function: fn_resource_0_mjs_t2p_fn_46298____c307b4d2c1"
    global _linked_fn_resource_0_mjs_t2p_fn_46298____c307b4d2c1, unit_232313f05355, unit_36522bb3f655, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_46298____c307b4d2c1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_46298____c307b4d2c1 = True
    with state._heap.frame(state, (local_t2p_l4848_7e4efc549c_0, local_t2p_l4849_a78f045438_1, local_t2p_l4850_0f001422af_2, local_t2p_l4851_36d0339de4_3, local_t2p_l4852_b57aaf2bfe_4, local_t2p_l4853_e163f13481_5, local_t2p_l4854_e1d866f080_6, local_t2p_l4855_25cada338f_7, local_t2p_l4856_af654778d0_8, local_t2p_l4857_97918779c9_9, local_t2p_l4858_100dc5fad7_10, local_t2p_l4859_e5344d7d4f_11, local_t2p_l4860_678ff4e498_12, local_t2p_l4861_52fdc0f8e6_13, local_t2p_l4862_e63fd2945e_14, local_t2p_l4863_d0a4e54939_15, local_t2p_l4864_0bfcdc99e0_16, local_t2p_l4865_16bfa0e58b_17, local_t2p_l4866_f6f4008794_18, local_t2p_l4867_a8234e1415_19, local_t2p_l4868_19e87d6904_20, local_t2p_l4869_6e136328de_21, local_t2p_l4870_84406d2e43_22, local_t2p_l4871_f5fbb0fa9c_23, local_t2p_l4872_d5c9bf09f1_24, local_t2p_l4873_8423ebc60c_25, local_t2p_l4874_9c559fd729_26,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_28 = local_t2p_l4871_f5fbb0fa9c_23.get()
                local_t2p_l4875_e2b7bce7f6_28 = value_28
                _roots.scopes[-1].append(local_t2p_l4875_e2b7bce7f6_28)
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = _Cell("current")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(False)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l4876_0a4aa37e51_32 = value_32
                _roots.scopes[-1].append(local_t2p_l4876_0a4aa37e51_32)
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
                value_34 = _Cell("localScopeBinding")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(False)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l4877_a223293d71_36 = value_36
                _roots.scopes[-1].append(local_t2p_l4877_a223293d71_36)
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
                value_38 = _Cell("localMaybeEpoch")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(False)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                local_t2p_l4878_053f4a50ce_40 = value_40
                _roots.scopes[-1].append(local_t2p_l4878_053f4a50ce_40)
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
                value_42 = _Cell("localOwner")
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(False)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                local_t2p_l4879_23018b4869_44 = _roots.bind(_Cell(value_44))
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
                value_46 = _Cell("localScopeIdentity")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(False)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                local_t2p_l4880_d467fd5f5f_48 = value_48
                _roots.scopes[-1].append(local_t2p_l4880_d467fd5f5f_48)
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
                value_50 = _Cell("localStandard")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(False)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                local_t2p_l4881_d323ad1819_52 = value_52
                _roots.scopes[-1].append(local_t2p_l4881_d323ad1819_52)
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
                value_54 = _Cell("localRegistrationKit")
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(False)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_54, value_55)
                _stmt_stack[-1].append(value_56)
                local_t2p_l4882_e9863786b3_56 = value_56
                _roots.scopes[-1].append(local_t2p_l4882_e9863786b3_56)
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
                value_58 = _Cell("provided")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(False)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_58, value_59)
                _stmt_stack[-1].append(value_60)
                local_t2p_l4883_0c3862572f_60 = _roots.bind(_Cell(value_60))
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
                value_62 = _Cell("content")
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(False)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_62, value_63)
                _stmt_stack[-1].append(value_64)
                local_t2p_l4884_27153daa53_64 = value_64
                _roots.scopes[-1].append(local_t2p_l4884_27153daa53_64)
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
                value_66 = local_t2p_l4876_0a4aa37e51_32
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                with _roots.heap.scope_context:
                    try:
                        value_68 = 0.0
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_68,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = local_t2p_l4848_7e4efc549c_0.get()
                    _stmt_stack[-1].append(value_70)
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = _Cell("useContext")
                    _stmt_stack[-1].append(value_74)
                    value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_73, value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = value_75
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l4859_e5344d7d4f_11.get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _roots.keep(_Vector([value_83], 1))
                        local_t2p_l4885_8d01d64fce_84 = _roots.bind(_Cell(value_84))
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
                    value_86 = _roots.keep(local_t2p_l4885_8d01d64fce_84)
                    value_87 = value_86
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell("")
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(False)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_77, value_79, value_88, value_89, value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_92)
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
                value_94 = local_t2p_l4877_a223293d71_36
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l4852_b57aaf2bfe_4.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                with _roots.heap.scope_context:
                    try:
                        value_102 = _Vector([], 0)
                        local_t2p_l4886_e07747d034_102 = _roots.bind(_Cell(value_102))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_104 = _roots.keep(local_t2p_l4886_e07747d034_102)
                    value_105 = value_104
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("useScopeBinding")
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(True)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_99, value_101, value_106, value_107, value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_95, value_110)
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
                value_112 = local_t2p_l4878_053f4a50ce_40
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = local_t2p_l4858_100dc5fad7_10.get()
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_120 = local_t2p_l4877_a223293d71_36
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = _roots.keep(_Vector([value_123], 1))
                        local_t2p_l4887_27d478ec9a_124 = _roots.bind(_Cell(value_124))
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
                    value_126 = _roots.keep(local_t2p_l4887_27d478ec9a_124)
                    value_127 = value_126
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell("useMaybeIncarnation")
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(True)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_117, value_119, value_128, value_129, value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_113, value_132)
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
                        value_134 = local_t2p_l4865_16bfa0e58b_17.get()
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135)
                        _stmt_stack[-1].append(value_136)
                        local_t2p_l4888_7ca8987f92_136 = value_136
                        _roots.scopes[-1].append(local_t2p_l4888_7ca8987f92_136)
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
                        value_138 = local_t2p_l4888_7ca8987f92_136
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = "isFactoryLive"
                        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_140,))
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_139, value_142)
                        _stmt_stack[-1].append(value_143)
                        local_t2p_l4889_63405aa59b_143 = value_143
                        _roots.scopes[-1].append(local_t2p_l4889_63405aa59b_143)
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
                        value_145 = local_t2p_l4888_7ca8987f92_136
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = local_t2p_l4889_63405aa59b_143
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_146, value_148)
                        _stmt_stack[-1].append(value_149)
                        local_t2p_l4890_1644340970_149 = value_149
                        _roots.scopes[-1].append(local_t2p_l4890_1644340970_149)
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
                    value_151 = local_t2p_l4890_1644340970_149
                    value_152 = _Cell(value_151)
                    _stmt_stack[-1].append(value_152)
                    value_153 = local_t2p_l4888_7ca8987f92_136
                    value_154 = _Cell(value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = local_t2p_l4889_63405aa59b_143
                    value_156 = _Cell(value_155)
                    _stmt_stack[-1].append(value_156)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_157 = local_t2p_l4864_0bfcdc99e0_16.get()
                            _stmt_stack[-1].append(value_157)
                            value_158 = _Cell(value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = _roots.keep(_Vector([value_160], 1))
                            local_t2p_l4891_3cbce3f29a_161 = _roots.bind(_Cell(value_161))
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
                        value_163 = _roots.keep(local_t2p_l4891_3cbce3f29a_161)
                        value_164 = value_163
                    value_165 = _Cell(value_164)
                    _stmt_stack[-1].append(value_165)
                    value_166 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_152, value_154, value_156, value_165)
                    _stmt_stack[-1].append(value_166)
                    value_167 = value_166
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_168)
                value_170 = not (value_169)
                value_171 = value_170
                value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_171,))
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_173)
                if value_174:
                    _stmt_stack.append([])
                    try:
                        value_175 = local_t2p_l4849_a78f045438_1.get()
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = _Cell("StaleAuthorizationError")
                        _stmt_stack[-1].append(value_179)
                        value_180 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_178, value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_182 = local_t2p_l4860_678ff4e498_12.get()
                                _stmt_stack[-1].append(value_182)
                                value_183 = _Cell(value_182)
                                _stmt_stack[-1].append(value_183)
                                value_184 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_183)
                                value_185 = value_184 + "' from a disposed Factory"
                                value_186 = "local slot '" + value_185
                                value_187 = value_186
                                value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_187,))
                                _stmt_stack[-1].append(value_188)
                                value_189 = _Cell(value_188)
                                _stmt_stack[-1].append(value_189)
                                value_190 = _roots.keep(_Vector([value_189], 1))
                                local_t2p_l4892_4899669424_190 = _roots.bind(_Cell(value_190))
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
                            value_192 = _roots.keep(local_t2p_l4892_4899669424_190)
                            value_193 = value_192
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_181, value_194)
                        _stmt_stack[-1].append(value_195)
                        raise _Thrown("_exception_1aae260824799b", value_195, True)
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_196 = local_t2p_l4876_0a4aa37e51_32
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_199, value_201)
                        value_203 = value_202
                        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_203,))
                        _stmt_stack[-1].append(value_204)
                        local_t2p_l4893_a11011b32d_204 = value_204
                        _roots.scopes[-1].append(local_t2p_l4893_a11011b32d_204)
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
                    value_206 = local_t2p_l4893_a11011b32d_204
                    value_207 = _Cell(value_206)
                    _stmt_stack[-1].append(value_207)
                    value_208 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_207)
                    if value_208:
                        value_210 = local_t2p_l4893_a11011b32d_204
                        value_209 = value_210
                    else:
                        value_211 = local_t2p_l4876_0a4aa37e51_32
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell("definition")
                        _stmt_stack[-1].append(value_215)
                        value_216 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_214, value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = local_t2p_l4864_0bfcdc99e0_16.get()
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell(value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_217, value_221)
                        value_223 = not (value_222)
                        value_224 = value_223
                        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_224,))
                        _stmt_stack[-1].append(value_225)
                        value_209 = value_225
                    value_226 = _roots.keep(value_209)
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                value_228 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_227)
                if value_228:
                    _stmt_stack.append([])
                    try:
                        value_229 = local_t2p_l4849_a78f045438_1.get()
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230)
                        _stmt_stack[-1].append(value_231)
                        value_232 = _Cell(value_231)
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell("SlotOwnershipError")
                        _stmt_stack[-1].append(value_233)
                        value_234 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_232, value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = _Cell(value_234)
                        _stmt_stack[-1].append(value_235)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_236 = local_t2p_l4860_678ff4e498_12.get()
                                _stmt_stack[-1].append(value_236)
                                value_237 = _Cell(value_236)
                                _stmt_stack[-1].append(value_237)
                                value_238 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_237)
                                value_239 = "local slot '" + value_238
                                value_240 = local_t2p_l4864_0bfcdc99e0_16.get()
                                _stmt_stack[-1].append(value_240)
                                value_241 = _Cell(value_240)
                                _stmt_stack[-1].append(value_241)
                                value_242 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_241)
                                _stmt_stack[-1].append(value_242)
                                value_243 = _Cell(value_242)
                                _stmt_stack[-1].append(value_243)
                                value_244 = _Cell("name")
                                _stmt_stack[-1].append(value_244)
                                value_245 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_243, value_244)
                                _stmt_stack[-1].append(value_245)
                                value_246 = _Cell(value_245)
                                _stmt_stack[-1].append(value_246)
                                value_247 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_246)
                                value_248 = value_247 + "'"
                                value_249 = "' rendered outside factory '" + value_248
                                value_250 = value_239 + value_249
                                value_251 = value_250
                                value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_251,))
                                _stmt_stack[-1].append(value_252)
                                value_253 = _Cell(value_252)
                                _stmt_stack[-1].append(value_253)
                                value_254 = _roots.keep(_Vector([value_253], 1))
                                local_t2p_l4894_ef1340cc76_254 = _roots.bind(_Cell(value_254))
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
                            value_256 = _roots.keep(local_t2p_l4894_ef1340cc76_254)
                            value_257 = value_256
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_235, value_258)
                        _stmt_stack[-1].append(value_259)
                        raise _Thrown("_exception_1aae260824799b", value_259, True)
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_260 = local_t2p_l4861_52fdc0f8e6_13.get()
                        _stmt_stack[-1].append(value_260)
                        value_261 = _Cell(value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_261)
                        _stmt_stack[-1].append(value_262)
                        value_263 = _Cell(value_262)
                        _stmt_stack[-1].append(value_263)
                        value_264 = _Cell("scope")
                        _stmt_stack[-1].append(value_264)
                        value_265 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_263, value_264)
                        _stmt_stack[-1].append(value_265)
                        value_266 = _Cell(value_265)
                        _stmt_stack[-1].append(value_266)
                        value_267 = "session"
                        value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_267,))
                        _stmt_stack[-1].append(value_268)
                        value_269 = _Cell(value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_266, value_269)
                        value_271 = value_270
                        value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_271,))
                        _stmt_stack[-1].append(value_272)
                        local_t2p_l4895_49a31a919b_272 = value_272
                        _roots.scopes[-1].append(local_t2p_l4895_49a31a919b_272)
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
                    value_274 = local_t2p_l4895_49a31a919b_272
                    value_275 = _Cell(value_274)
                    _stmt_stack[-1].append(value_275)
                    value_276 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_275)
                    if value_276:
                        value_278 = local_t2p_l4877_a223293d71_36
                        value_279 = _Cell(value_278)
                        _stmt_stack[-1].append(value_279)
                        value_280 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_279)
                        _stmt_stack[-1].append(value_280)
                        value_281 = _Cell(value_280)
                        _stmt_stack[-1].append(value_281)
                        value_282 = _Cell("key")
                        _stmt_stack[-1].append(value_282)
                        value_283 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_281, value_282)
                        _stmt_stack[-1].append(value_283)
                        value_284 = _Cell(value_283)
                        _stmt_stack[-1].append(value_284)
                        with _roots.heap.scope_context:
                            try:
                                value_285 = 0.0
                                value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_285,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_287)
                            value_288 = value_287
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_284, value_289)
                        value_291 = value_290
                        value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_291,))
                        _stmt_stack[-1].append(value_292)
                        value_277 = value_292
                    else:
                        value_293 = local_t2p_l4895_49a31a919b_272
                        value_277 = value_293
                    value_294 = _roots.keep(value_277)
                value_295 = _Cell(value_294)
                _stmt_stack[-1].append(value_295)
                value_296 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_295)
                if value_296:
                    _stmt_stack.append([])
                    try:
                        value_297 = local_t2p_l4851_36d0339de4_3.get()
                        _stmt_stack[-1].append(value_297)
                        value_298 = _Cell(value_297)
                        _stmt_stack[-1].append(value_298)
                        value_299 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_298)
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell(value_299)
                        _stmt_stack[-1].append(value_300)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_301 = local_t2p_l4860_678ff4e498_12.get()
                                _stmt_stack[-1].append(value_301)
                                value_302 = _Cell(value_301)
                                _stmt_stack[-1].append(value_302)
                                value_303 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_302)
                                value_304 = "strict session local slot '" + value_303
                                value_305 = local_t2p_l4864_0bfcdc99e0_16.get()
                                _stmt_stack[-1].append(value_305)
                                value_306 = _Cell(value_305)
                                _stmt_stack[-1].append(value_306)
                                value_307 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_306)
                                _stmt_stack[-1].append(value_307)
                                value_308 = _Cell(value_307)
                                _stmt_stack[-1].append(value_308)
                                value_309 = _Cell("name")
                                _stmt_stack[-1].append(value_309)
                                value_310 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_308, value_309)
                                _stmt_stack[-1].append(value_310)
                                value_311 = _Cell(value_310)
                                _stmt_stack[-1].append(value_311)
                                value_312 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_311)
                                value_313 = value_312 + "' rendered without a scope binding"
                                value_314 = "' from factory '" + value_313
                                value_315 = value_304 + value_314
                                value_316 = value_315
                                value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_316,))
                                _stmt_stack[-1].append(value_317)
                                value_318 = _Cell(value_317)
                                _stmt_stack[-1].append(value_318)
                                value_319 = _roots.keep(_Vector([value_318], 1))
                                local_t2p_l4896_41467340ac_319 = _roots.bind(_Cell(value_319))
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
                            value_321 = _roots.keep(local_t2p_l4896_41467340ac_319)
                            value_322 = value_321
                        value_323 = _Cell(value_322)
                        _stmt_stack[-1].append(value_323)
                        value_324 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_300, value_323)
                        _stmt_stack[-1].append(value_324)
                        raise _Thrown("_exception_1aae260824799b", value_324, True)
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
            _stmt_stack.append([])
            try:
                value_325 = local_t2p_l4879_23018b4869_44.get()
                _stmt_stack[-1].append(value_325)
                value_326 = _Cell(value_325)
                _stmt_stack[-1].append(value_326)
                value_327 = local_t2p_l4863_d0a4e54939_15.get()
                _stmt_stack[-1].append(value_327)
                value_328 = _Cell(value_327)
                _stmt_stack[-1].append(value_328)
                value_329 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_328)
                _stmt_stack[-1].append(value_329)
                value_330 = _Cell(value_329)
                _stmt_stack[-1].append(value_330)
                value_331 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_330)
                if value_331:
                    value_333 = local_t2p_l4864_0bfcdc99e0_16.get()
                    _stmt_stack[-1].append(value_333)
                    value_334 = _Cell(value_333)
                    _stmt_stack[-1].append(value_334)
                    value_335 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_334)
                    _stmt_stack[-1].append(value_335)
                    value_332 = value_335
                else:
                    value_336 = local_t2p_l4876_0a4aa37e51_32
                    value_337 = _Cell(value_336)
                    _stmt_stack[-1].append(value_337)
                    value_338 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_337)
                    _stmt_stack[-1].append(value_338)
                    value_339 = _Cell(value_338)
                    _stmt_stack[-1].append(value_339)
                    value_340 = _Cell("caller")
                    _stmt_stack[-1].append(value_340)
                    value_341 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_339, value_340)
                    _stmt_stack[-1].append(value_341)
                    value_332 = value_341
                value_342 = _Cell(value_332)
                _stmt_stack[-1].append(value_342)
                value_343 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_326, value_342)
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
                value_344 = local_t2p_l4880_d467fd5f5f_48
                value_345 = _Cell(value_344)
                _stmt_stack[-1].append(value_345)
                value_346 = local_t2p_l4861_52fdc0f8e6_13.get()
                _stmt_stack[-1].append(value_346)
                value_347 = _Cell(value_346)
                _stmt_stack[-1].append(value_347)
                value_348 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_347)
                _stmt_stack[-1].append(value_348)
                value_349 = _Cell(value_348)
                _stmt_stack[-1].append(value_349)
                value_350 = _Cell("scope")
                _stmt_stack[-1].append(value_350)
                value_351 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_349, value_350)
                _stmt_stack[-1].append(value_351)
                value_352 = _Cell(value_351)
                _stmt_stack[-1].append(value_352)
                value_353 = "root"
                value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_353,))
                _stmt_stack[-1].append(value_354)
                value_355 = _Cell(value_354)
                _stmt_stack[-1].append(value_355)
                value_356 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_352, value_355)
                value_357 = value_356
                value_358 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_357,))
                _stmt_stack[-1].append(value_358)
                value_359 = _Cell(value_358)
                _stmt_stack[-1].append(value_359)
                value_360 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_359)
                if value_360:
                    value_362 = "root"
                    value_363 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_362,))
                    _stmt_stack[-1].append(value_363)
                    value_361 = value_363
                else:
                    value_364 = local_t2p_l4861_52fdc0f8e6_13.get()
                    _stmt_stack[-1].append(value_364)
                    value_365 = _Cell(value_364)
                    _stmt_stack[-1].append(value_365)
                    value_366 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_365)
                    _stmt_stack[-1].append(value_366)
                    value_367 = _Cell(value_366)
                    _stmt_stack[-1].append(value_367)
                    value_368 = _Cell("scope")
                    _stmt_stack[-1].append(value_368)
                    value_369 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_367, value_368)
                    _stmt_stack[-1].append(value_369)
                    value_370 = _Cell(value_369)
                    _stmt_stack[-1].append(value_370)
                    value_371 = "session"
                    value_372 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_371,))
                    _stmt_stack[-1].append(value_372)
                    value_373 = _Cell(value_372)
                    _stmt_stack[-1].append(value_373)
                    value_374 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_370, value_373)
                    value_375 = value_374
                    value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_375,))
                    _stmt_stack[-1].append(value_376)
                    value_377 = _Cell(value_376)
                    _stmt_stack[-1].append(value_377)
                    value_378 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_377)
                    if value_378:
                        value_380 = local_t2p_l4855_25cada338f_7.get()
                        _stmt_stack[-1].append(value_380)
                        value_381 = _Cell(value_380)
                        _stmt_stack[-1].append(value_381)
                        value_382 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_381)
                        _stmt_stack[-1].append(value_382)
                        value_383 = _Cell(value_382)
                        _stmt_stack[-1].append(value_383)
                        value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_384)
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_386 = local_t2p_l4877_a223293d71_36
                                value_387 = _Cell(value_386)
                                _stmt_stack[-1].append(value_387)
                                value_388 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_387)
                                _stmt_stack[-1].append(value_388)
                                value_389 = _Cell(value_388)
                                _stmt_stack[-1].append(value_389)
                                value_390 = _roots.keep(_Vector([value_389], 1))
                                local_t2p_l4897_ff44e36c1f_390 = _roots.bind(_Cell(value_390))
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
                            value_392 = _roots.keep(local_t2p_l4897_ff44e36c1f_390)
                            value_393 = value_392
                        value_394 = _Cell(value_393)
                        _stmt_stack[-1].append(value_394)
                        value_395 = _Cell("sessionGenerationKeyOf")
                        _stmt_stack[-1].append(value_395)
                        value_396 = _Cell(True)
                        _stmt_stack[-1].append(value_396)
                        value_397 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_383, value_385, value_394, value_395, value_396)
                        _stmt_stack[-1].append(value_397)
                        value_398 = _Cell(value_397)
                        _stmt_stack[-1].append(value_398)
                        value_399 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_398)
                        value_400 = value_399 + ""
                        value_401 = "session:" + value_400
                        value_402 = value_401
                        value_403 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_402,))
                        _stmt_stack[-1].append(value_403)
                        value_379 = value_403
                    else:
                        value_404 = local_t2p_l4878_053f4a50ce_40
                        value_405 = _Cell(value_404)
                        _stmt_stack[-1].append(value_405)
                        value_406 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_405)
                        _stmt_stack[-1].append(value_406)
                        value_407 = _Cell(value_406)
                        _stmt_stack[-1].append(value_407)
                        value_408 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_407)
                        value_409 = value_408 + ""
                        value_410 = "session-maybe:" + value_409
                        value_411 = value_410
                        value_412 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_411,))
                        _stmt_stack[-1].append(value_412)
                        value_379 = value_412
                    value_361 = value_379
                value_413 = _Cell(value_361)
                _stmt_stack[-1].append(value_413)
                value_414 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_345, value_413)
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
                value_415 = local_t2p_l4881_d323ad1819_52
                value_416 = _Cell(value_415)
                _stmt_stack[-1].append(value_416)
                value_417 = local_t2p_l4857_97918779c9_9.get()
                _stmt_stack[-1].append(value_417)
                value_418 = _Cell(value_417)
                _stmt_stack[-1].append(value_418)
                value_419 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_418)
                _stmt_stack[-1].append(value_419)
                value_420 = _Cell(value_419)
                _stmt_stack[-1].append(value_420)
                value_421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_421)
                value_422 = _Cell(value_421)
                _stmt_stack[-1].append(value_422)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_423 = local_t2p_l4861_52fdc0f8e6_13.get()
                        _stmt_stack[-1].append(value_423)
                        value_424 = _Cell(value_423)
                        _stmt_stack[-1].append(value_424)
                        value_425 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_424)
                        _stmt_stack[-1].append(value_425)
                        value_426 = _Cell(value_425)
                        _stmt_stack[-1].append(value_426)
                        value_427 = _Cell("scope")
                        _stmt_stack[-1].append(value_427)
                        value_428 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_426, value_427)
                        _stmt_stack[-1].append(value_428)
                        value_429 = _Cell(value_428)
                        _stmt_stack[-1].append(value_429)
                        value_430 = local_t2p_l4876_0a4aa37e51_32
                        value_431 = _Cell(value_430)
                        _stmt_stack[-1].append(value_431)
                        value_432 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_431)
                        _stmt_stack[-1].append(value_432)
                        value_433 = _Cell(value_432)
                        _stmt_stack[-1].append(value_433)
                        value_434 = _Cell("rootBinding")
                        _stmt_stack[-1].append(value_434)
                        value_435 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_433, value_434)
                        _stmt_stack[-1].append(value_435)
                        value_436 = _Cell(value_435)
                        _stmt_stack[-1].append(value_436)
                        value_437 = local_t2p_l4877_a223293d71_36
                        value_438 = _Cell(value_437)
                        _stmt_stack[-1].append(value_438)
                        value_439 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_438)
                        _stmt_stack[-1].append(value_439)
                        value_440 = _Cell(value_439)
                        _stmt_stack[-1].append(value_440)
                        value_441 = _roots.keep(_Vector([value_429, value_436, value_440], 3))
                        local_t2p_l4898_f74b52ea0f_441 = _roots.bind(_Cell(value_441))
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
                    value_443 = _roots.keep(local_t2p_l4898_f74b52ea0f_441)
                    value_444 = value_443
                value_445 = _Cell(value_444)
                _stmt_stack[-1].append(value_445)
                value_446 = _Cell("standardProps")
                _stmt_stack[-1].append(value_446)
                value_447 = _Cell(True)
                _stmt_stack[-1].append(value_447)
                value_448 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_420, value_422, value_445, value_446, value_447)
                _stmt_stack[-1].append(value_448)
                value_449 = _Cell(value_448)
                _stmt_stack[-1].append(value_449)
                value_450 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_416, value_449)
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
                value_451 = local_t2p_l4882_e9863786b3_56
                value_452 = _Cell(value_451)
                _stmt_stack[-1].append(value_452)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_453 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_453)
                        local_t2p_l4899_7bdbeac09d_453 = value_453
                        _roots.scopes[-1].append(local_t2p_l4899_7bdbeac09d_453)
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
                        value_455 = local_t2p_l4899_7bdbeac09d_453
                        value_456 = _Cell(value_455)
                        _stmt_stack[-1].append(value_456)
                        value_457 = local_t2p_l4876_0a4aa37e51_32
                        value_458 = _Cell(value_457)
                        _stmt_stack[-1].append(value_458)
                        value_459 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_458)
                        _stmt_stack[-1].append(value_459)
                        value_460 = _Cell(value_459)
                        _stmt_stack[-1].append(value_460)
                        value_461 = _Cell("registrationKit")
                        _stmt_stack[-1].append(value_461)
                        value_462 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_460, value_461)
                        _stmt_stack[-1].append(value_462)
                        value_463 = _Cell(value_462)
                        _stmt_stack[-1].append(value_463)
                        value_464 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_456, value_463)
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
                        value_465 = local_t2p_l4899_7bdbeac09d_453
                        value_466 = _Cell(value_465)
                        _stmt_stack[-1].append(value_466)
                        value_467 = local_t2p_l4854_e1d866f080_6.get()
                        _stmt_stack[-1].append(value_467)
                        value_468 = _Cell(value_467)
                        _stmt_stack[-1].append(value_468)
                        value_469 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_468)
                        _stmt_stack[-1].append(value_469)
                        value_470 = _Cell(value_469)
                        _stmt_stack[-1].append(value_470)
                        value_471 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_471)
                        value_472 = _Cell(value_471)
                        _stmt_stack[-1].append(value_472)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_473 = local_t2p_l4865_16bfa0e58b_17.get()
                                _stmt_stack[-1].append(value_473)
                                value_474 = _Cell(value_473)
                                _stmt_stack[-1].append(value_474)
                                value_475 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_474)
                                _stmt_stack[-1].append(value_475)
                                value_476 = _Cell(value_475)
                                _stmt_stack[-1].append(value_476)
                                value_477 = local_t2p_l4864_0bfcdc99e0_16.get()
                                _stmt_stack[-1].append(value_477)
                                value_478 = _Cell(value_477)
                                _stmt_stack[-1].append(value_478)
                                value_479 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_478)
                                _stmt_stack[-1].append(value_479)
                                value_480 = _Cell(value_479)
                                _stmt_stack[-1].append(value_480)
                                value_481 = local_t2p_l4879_23018b4869_44.get()
                                _stmt_stack[-1].append(value_481)
                                value_482 = _Cell(value_481)
                                _stmt_stack[-1].append(value_482)
                                value_483 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_482)
                                _stmt_stack[-1].append(value_483)
                                value_484 = _Cell(value_483)
                                _stmt_stack[-1].append(value_484)
                                value_485 = _roots.keep(_Vector([value_476, value_480, value_484], 3))
                                local_t2p_l4900_ab49ce3fc1_485 = _roots.bind(_Cell(value_485))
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
                            value_487 = _roots.keep(local_t2p_l4900_ab49ce3fc1_485)
                            value_488 = value_487
                        value_489 = _Cell(value_488)
                        _stmt_stack[-1].append(value_489)
                        value_490 = _Cell("factoryChildKit")
                        _stmt_stack[-1].append(value_490)
                        value_491 = _Cell(True)
                        _stmt_stack[-1].append(value_491)
                        value_492 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_470, value_472, value_489, value_490, value_491)
                        _stmt_stack[-1].append(value_492)
                        value_493 = _Cell(value_492)
                        _stmt_stack[-1].append(value_493)
                        value_494 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_466, value_493)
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
                        value_495 = local_t2p_l4899_7bdbeac09d_453
                        value_496 = _Cell(value_495)
                        _stmt_stack[-1].append(value_496)
                        value_497 = _Cell("renderFactorySlot")
                        _stmt_stack[-1].append(value_497)
                        value_498 = local_t2p_l4853_e163f13481_5.get()
                        _stmt_stack[-1].append(value_498)
                        value_499 = _Cell(value_498)
                        _stmt_stack[-1].append(value_499)
                        value_500 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_499)
                        _stmt_stack[-1].append(value_500)
                        value_501 = _Cell(value_500)
                        _stmt_stack[-1].append(value_501)
                        value_502 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_502)
                        value_503 = _Cell(value_502)
                        _stmt_stack[-1].append(value_503)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_504 = local_t2p_l4879_23018b4869_44.get()
                                _stmt_stack[-1].append(value_504)
                                value_505 = _Cell(value_504)
                                _stmt_stack[-1].append(value_505)
                                value_506 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_505)
                                _stmt_stack[-1].append(value_506)
                                value_507 = _Cell(value_506)
                                _stmt_stack[-1].append(value_507)
                                value_508 = _roots.keep(_Vector([value_507], 1))
                                local_t2p_l4901_addf4de9f4_508 = _roots.bind(_Cell(value_508))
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
                            value_510 = _roots.keep(local_t2p_l4901_addf4de9f4_508)
                            value_511 = value_510
                        value_512 = _Cell(value_511)
                        _stmt_stack[-1].append(value_512)
                        value_513 = _Cell("boundRenderFactorySlot")
                        _stmt_stack[-1].append(value_513)
                        value_514 = _Cell(True)
                        _stmt_stack[-1].append(value_514)
                        value_515 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_501, value_503, value_512, value_513, value_514)
                        _stmt_stack[-1].append(value_515)
                        value_516 = _Cell(value_515)
                        _stmt_stack[-1].append(value_516)
                        value_517 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_496, value_497, value_516)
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
                    value_518 = local_t2p_l4899_7bdbeac09d_453
                    value_519 = value_518
                value_520 = _Cell(value_519)
                _stmt_stack[-1].append(value_520)
                value_521 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_452, value_520)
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
                value_522 = local_t2p_l4868_19e87d6904_20.get()
                _stmt_stack[-1].append(value_522)
                value_523 = _Cell(value_522)
                _stmt_stack[-1].append(value_523)
                value_524 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_523)
                _stmt_stack[-1].append(value_524)
                value_525 = _Cell(value_524)
                _stmt_stack[-1].append(value_525)
                value_526 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_526)
                value_527 = _Cell(value_526)
                _stmt_stack[-1].append(value_527)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_528 = local_t2p_l4864_0bfcdc99e0_16.get()
                        _stmt_stack[-1].append(value_528)
                        value_529 = _Cell(value_528)
                        _stmt_stack[-1].append(value_529)
                        value_530 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_529)
                        _stmt_stack[-1].append(value_530)
                        value_531 = _Cell(value_530)
                        _stmt_stack[-1].append(value_531)
                        value_532 = _Cell("name")
                        _stmt_stack[-1].append(value_532)
                        value_533 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_531, value_532)
                        _stmt_stack[-1].append(value_533)
                        value_534 = _Cell(value_533)
                        _stmt_stack[-1].append(value_534)
                        value_535 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_534)
                        value_536 = "factory '" + value_535
                        value_537 = local_t2p_l4860_678ff4e498_12.get()
                        _stmt_stack[-1].append(value_537)
                        value_538 = _Cell(value_537)
                        _stmt_stack[-1].append(value_538)
                        value_539 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_538)
                        value_540 = value_539 + "'"
                        value_541 = "' local slot '" + value_540
                        value_542 = value_536 + value_541
                        value_543 = value_542
                        value_544 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_543,))
                        _stmt_stack[-1].append(value_544)
                        value_545 = _Cell(value_544)
                        _stmt_stack[-1].append(value_545)
                        value_546 = local_t2p_l4882_e9863786b3_56
                        value_547 = _Cell(value_546)
                        _stmt_stack[-1].append(value_547)
                        value_548 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_547)
                        _stmt_stack[-1].append(value_548)
                        value_549 = _Cell(value_548)
                        _stmt_stack[-1].append(value_549)
                        value_550 = local_t2p_l4881_d323ad1819_52
                        value_551 = _Cell(value_550)
                        _stmt_stack[-1].append(value_551)
                        value_552 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_551)
                        _stmt_stack[-1].append(value_552)
                        value_553 = _Cell(value_552)
                        _stmt_stack[-1].append(value_553)
                        value_554 = _roots.keep(_Vector([value_545, value_549, value_553], 3))
                        local_t2p_l4902_4e03d7b109_554 = _roots.bind(_Cell(value_554))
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
                    value_556 = _roots.keep(local_t2p_l4902_4e03d7b109_554)
                    value_557 = value_556
                value_558 = _Cell(value_557)
                _stmt_stack[-1].append(value_558)
                value_559 = _Cell("assertNoPropOverlap")
                _stmt_stack[-1].append(value_559)
                value_560 = _Cell(True)
                _stmt_stack[-1].append(value_560)
                value_561 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_525, value_527, value_558, value_559, value_560)
                _stmt_stack[-1].append(value_561)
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
                value_562 = local_t2p_l4883_0c3862572f_60.get()
                _stmt_stack[-1].append(value_562)
                value_563 = _Cell(value_562)
                _stmt_stack[-1].append(value_563)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_564 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_564)
                        local_t2p_l4903_551a96ada0_564 = value_564
                        _roots.scopes[-1].append(local_t2p_l4903_551a96ada0_564)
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
                        value_566 = local_t2p_l4903_551a96ada0_564
                        value_567 = _Cell(value_566)
                        _stmt_stack[-1].append(value_567)
                        value_568 = local_t2p_l4882_e9863786b3_56
                        value_569 = _Cell(value_568)
                        _stmt_stack[-1].append(value_569)
                        value_570 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_569)
                        _stmt_stack[-1].append(value_570)
                        value_571 = _Cell(value_570)
                        _stmt_stack[-1].append(value_571)
                        value_572 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_567, value_571)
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
                        value_573 = local_t2p_l4903_551a96ada0_564
                        value_574 = _Cell(value_573)
                        _stmt_stack[-1].append(value_574)
                        value_575 = local_t2p_l4881_d323ad1819_52
                        value_576 = _Cell(value_575)
                        _stmt_stack[-1].append(value_576)
                        value_577 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_576)
                        _stmt_stack[-1].append(value_577)
                        value_578 = _Cell(value_577)
                        _stmt_stack[-1].append(value_578)
                        value_579 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_574, value_578)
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
                    value_580 = local_t2p_l4903_551a96ada0_564
                    value_581 = value_580
                value_582 = _Cell(value_581)
                _stmt_stack[-1].append(value_582)
                value_583 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_563, value_582)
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
                value_584 = local_t2p_l4868_19e87d6904_20.get()
                _stmt_stack[-1].append(value_584)
                value_585 = _Cell(value_584)
                _stmt_stack[-1].append(value_585)
                value_586 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_585)
                _stmt_stack[-1].append(value_586)
                value_587 = _Cell(value_586)
                _stmt_stack[-1].append(value_587)
                value_588 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_588)
                value_589 = _Cell(value_588)
                _stmt_stack[-1].append(value_589)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_590 = local_t2p_l4864_0bfcdc99e0_16.get()
                        _stmt_stack[-1].append(value_590)
                        value_591 = _Cell(value_590)
                        _stmt_stack[-1].append(value_591)
                        value_592 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_591)
                        _stmt_stack[-1].append(value_592)
                        value_593 = _Cell(value_592)
                        _stmt_stack[-1].append(value_593)
                        value_594 = _Cell("name")
                        _stmt_stack[-1].append(value_594)
                        value_595 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_593, value_594)
                        _stmt_stack[-1].append(value_595)
                        value_596 = _Cell(value_595)
                        _stmt_stack[-1].append(value_596)
                        value_597 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_596)
                        value_598 = "factory '" + value_597
                        value_599 = local_t2p_l4860_678ff4e498_12.get()
                        _stmt_stack[-1].append(value_599)
                        value_600 = _Cell(value_599)
                        _stmt_stack[-1].append(value_600)
                        value_601 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_600)
                        value_602 = value_601 + "'"
                        value_603 = "' local slot '" + value_602
                        value_604 = value_598 + value_603
                        value_605 = value_604
                        value_606 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_605,))
                        _stmt_stack[-1].append(value_606)
                        value_607 = _Cell(value_606)
                        _stmt_stack[-1].append(value_607)
                        value_608 = local_t2p_l4883_0c3862572f_60.get()
                        _stmt_stack[-1].append(value_608)
                        value_609 = _Cell(value_608)
                        _stmt_stack[-1].append(value_609)
                        value_610 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_609)
                        _stmt_stack[-1].append(value_610)
                        value_611 = _Cell(value_610)
                        _stmt_stack[-1].append(value_611)
                        value_612 = local_t2p_l4874_9c559fd729_26.get()
                        _stmt_stack[-1].append(value_612)
                        value_613 = _Cell(value_612)
                        _stmt_stack[-1].append(value_613)
                        value_614 = _roots.keep(_Vector([value_607, value_611, value_613], 3))
                        local_t2p_l4904_17f51e43d1_614 = _roots.bind(_Cell(value_614))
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
                    value_616 = _roots.keep(local_t2p_l4904_17f51e43d1_614)
                    value_617 = value_616
                value_618 = _Cell(value_617)
                _stmt_stack[-1].append(value_618)
                value_619 = _Cell("assertNoPropOverlap")
                _stmt_stack[-1].append(value_619)
                value_620 = _Cell(True)
                _stmt_stack[-1].append(value_620)
                value_621 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_587, value_589, value_618, value_619, value_620)
                _stmt_stack[-1].append(value_621)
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
                value_622 = local_t2p_l4884_27153daa53_64
                value_623 = _Cell(value_622)
                _stmt_stack[-1].append(value_623)
                with _roots.heap.scope_context:
                    try:
                        value_624 = 0.0
                        value_625 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_624,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_626 = local_t2p_l4850_0f001422af_2.get()
                    _stmt_stack[-1].append(value_626)
                    value_627 = _Cell(value_626)
                    _stmt_stack[-1].append(value_627)
                    value_628 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_627)
                    _stmt_stack[-1].append(value_628)
                    value_629 = _Cell(value_628)
                    _stmt_stack[-1].append(value_629)
                    value_630 = _Cell("jsx")
                    _stmt_stack[-1].append(value_630)
                    value_631 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_629, value_630)
                    _stmt_stack[-1].append(value_631)
                    value_632 = value_631
                value_633 = _Cell(value_632)
                _stmt_stack[-1].append(value_633)
                value_634 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_634)
                value_635 = _Cell(value_634)
                _stmt_stack[-1].append(value_635)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_636 = local_t2p_l4856_af654778d0_8.get()
                        _stmt_stack[-1].append(value_636)
                        value_637 = _Cell(value_636)
                        _stmt_stack[-1].append(value_637)
                        value_638 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_637)
                        _stmt_stack[-1].append(value_638)
                        value_639 = _Cell(value_638)
                        _stmt_stack[-1].append(value_639)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_640 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_640)
                                local_t2p_l4905_f1efc9a321_640 = value_640
                                _roots.scopes[-1].append(local_t2p_l4905_f1efc9a321_640)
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
                                value_642 = local_t2p_l4905_f1efc9a321_640
                                value_643 = _Cell(value_642)
                                _stmt_stack[-1].append(value_643)
                                value_644 = _Cell("name")
                                _stmt_stack[-1].append(value_644)
                                value_645 = local_t2p_l4867_a8234e1415_19.get()
                                _stmt_stack[-1].append(value_645)
                                value_646 = _Cell(value_645)
                                _stmt_stack[-1].append(value_646)
                                value_647 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_646)
                                _stmt_stack[-1].append(value_647)
                                value_648 = _Cell(value_647)
                                _stmt_stack[-1].append(value_648)
                                value_649 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_643, value_644, value_648)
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
                                value_650 = local_t2p_l4905_f1efc9a321_640
                                value_651 = _Cell(value_650)
                                _stmt_stack[-1].append(value_651)
                                value_652 = _Cell("anchor")
                                _stmt_stack[-1].append(value_652)
                                value_653 = local_t2p_l4866_f6f4008794_18.get()
                                _stmt_stack[-1].append(value_653)
                                value_654 = _Cell(value_653)
                                _stmt_stack[-1].append(value_654)
                                value_655 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_654)
                                _stmt_stack[-1].append(value_655)
                                value_656 = _Cell(value_655)
                                _stmt_stack[-1].append(value_656)
                                value_657 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_651, value_652, value_656)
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
                                value_658 = local_t2p_l4905_f1efc9a321_640
                                value_659 = _Cell(value_658)
                                _stmt_stack[-1].append(value_659)
                                value_660 = _Cell("onEntryError")
                                _stmt_stack[-1].append(value_660)
                                with _roots.heap.scope_context:
                                    try:
                                        value_661 = 0.0
                                        value_662 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_661,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_663 = local_t2p_l4848_7e4efc549c_0.get()
                                    _stmt_stack[-1].append(value_663)
                                    value_664 = _Cell(value_663)
                                    _stmt_stack[-1].append(value_664)
                                    value_665 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_664)
                                    _stmt_stack[-1].append(value_665)
                                    value_666 = _Cell(value_665)
                                    _stmt_stack[-1].append(value_666)
                                    value_667 = _Cell("useCallback")
                                    _stmt_stack[-1].append(value_667)
                                    value_668 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_666, value_667)
                                    _stmt_stack[-1].append(value_668)
                                    value_669 = value_668
                                value_670 = _Cell(value_669)
                                _stmt_stack[-1].append(value_670)
                                value_671 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_671)
                                value_672 = _Cell(value_671)
                                _stmt_stack[-1].append(value_672)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_673 = _Cell("")
                                        _stmt_stack[-1].append(value_673)
                                        value_674 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_674)
                                        value_675 = _Cell("error=>{host.reportFactoryError(definition.name,localOwner,error)}")
                                        _stmt_stack[-1].append(value_675)
                                        value_676 = _Cell(False)
                                        _stmt_stack[-1].append(value_676)
                                        value_677 = _Cell(True)
                                        _stmt_stack[-1].append(value_677)
                                        value_678 = local_t2p_l4864_0bfcdc99e0_16.get()
                                        _stmt_stack[-1].append(value_678)
                                        value_679 = _Cell(value_678)
                                        _stmt_stack[-1].append(value_679)
                                        value_680 = local_t2p_l4865_16bfa0e58b_17.get()
                                        _stmt_stack[-1].append(value_680)
                                        value_681 = _Cell(value_680)
                                        _stmt_stack[-1].append(value_681)
                                        value_682 = local_t2p_l4879_23018b4869_44.get()
                                        _stmt_stack[-1].append(value_682)
                                        value_683 = _Cell(value_682)
                                        _stmt_stack[-1].append(value_683)
                                        def value_684(capture0, capture1, capture2):
                                            def invoke(argument3, argument4, argument5, argument6):
                                                return unit_36522bb3f655.fn_resource_0_mjs_t2p_call_47914____08b9881847(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                            def clone():
                                                value_685 = capture0.get()
                                                value_686 = _Cell(value_685)
                                                value_687 = capture1.get()
                                                value_688 = _Cell(value_687)
                                                value_689 = capture2.get()
                                                value_690 = _Cell(value_689)
                                                return value_684(value_686, value_688, value_690)
                                            return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_47914____08b9881847, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_47914____08b9881847), (state, capture0, capture1, capture2,))
                                        value_691 = _roots.keep(value_684(value_679, value_681, value_683))
                                        value_692 = _Cell(value_691)
                                        _stmt_stack[-1].append(value_692)
                                        value_693 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_673, value_674, value_675, value_676, value_677, value_692)
                                        _stmt_stack[-1].append(value_693)
                                        value_694 = _Cell(value_693)
                                        _stmt_stack[-1].append(value_694)
                                        def value_695():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_696 = local_t2p_l4864_0bfcdc99e0_16.get()
                                                    _stmt_stack[-1].append(value_696)
                                                    value_697 = _Cell(value_696)
                                                    _stmt_stack[-1].append(value_697)
                                                    value_698 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_697)
                                                    _stmt_stack[-1].append(value_698)
                                                    value_699 = _Cell(value_698)
                                                    _stmt_stack[-1].append(value_699)
                                                    value_700 = _Cell("name")
                                                    _stmt_stack[-1].append(value_700)
                                                    value_701 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_699, value_700)
                                                    _stmt_stack[-1].append(value_701)
                                                    value_702 = _Cell(value_701)
                                                    _stmt_stack[-1].append(value_702)
                                                    value_703 = local_t2p_l4865_16bfa0e58b_17.get()
                                                    _stmt_stack[-1].append(value_703)
                                                    value_704 = _Cell(value_703)
                                                    _stmt_stack[-1].append(value_704)
                                                    value_705 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_704)
                                                    _stmt_stack[-1].append(value_705)
                                                    value_706 = _Cell(value_705)
                                                    _stmt_stack[-1].append(value_706)
                                                    value_707 = local_t2p_l4879_23018b4869_44.get()
                                                    _stmt_stack[-1].append(value_707)
                                                    value_708 = _Cell(value_707)
                                                    _stmt_stack[-1].append(value_708)
                                                    value_709 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_708)
                                                    _stmt_stack[-1].append(value_709)
                                                    value_710 = _Cell(value_709)
                                                    _stmt_stack[-1].append(value_710)
                                                    value_711 = _roots.keep(_Vector([value_702, value_706, value_710], 3))
                                                    local_t2p_l4906_8fe89ddadc_711 = _roots.bind(_Cell(value_711))
                                                value_713 = _roots.keep(local_t2p_l4906_8fe89ddadc_711)
                                                value_714 = value_713
                                            return value_714
                                        value_715 = _roots.keep(value_695())
                                        value_716 = _Cell(value_715)
                                        _stmt_stack[-1].append(value_716)
                                        value_717 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_716)
                                        _stmt_stack[-1].append(value_717)
                                        value_718 = _Cell(value_717)
                                        _stmt_stack[-1].append(value_718)
                                        value_719 = _roots.keep(_Vector([value_694, value_718], 2))
                                        local_t2p_l4907_db91ca009c_719 = _roots.bind(_Cell(value_719))
                                    value_721 = _roots.keep(local_t2p_l4907_db91ca009c_719)
                                    value_722 = value_721
                                value_723 = _Cell(value_722)
                                _stmt_stack[-1].append(value_723)
                                value_724 = _Cell("")
                                _stmt_stack[-1].append(value_724)
                                value_725 = _Cell(False)
                                _stmt_stack[-1].append(value_725)
                                value_726 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_670, value_672, value_723, value_724, value_725)
                                _stmt_stack[-1].append(value_726)
                                value_727 = _Cell(value_726)
                                _stmt_stack[-1].append(value_727)
                                value_728 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_659, value_660, value_727)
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
                                value_729 = local_t2p_l4905_f1efc9a321_640
                                value_730 = _Cell(value_729)
                                _stmt_stack[-1].append(value_730)
                                value_731 = _Cell("children")
                                _stmt_stack[-1].append(value_731)
                                with _roots.heap.scope_context:
                                    try:
                                        value_732 = 0.0
                                        value_733 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_732,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_734 = local_t2p_l4850_0f001422af_2.get()
                                    _stmt_stack[-1].append(value_734)
                                    value_735 = _Cell(value_734)
                                    _stmt_stack[-1].append(value_735)
                                    value_736 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_735)
                                    _stmt_stack[-1].append(value_736)
                                    value_737 = _Cell(value_736)
                                    _stmt_stack[-1].append(value_737)
                                    value_738 = _Cell("jsx")
                                    _stmt_stack[-1].append(value_738)
                                    value_739 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_737, value_738)
                                    _stmt_stack[-1].append(value_739)
                                    value_740 = value_739
                                value_741 = _Cell(value_740)
                                _stmt_stack[-1].append(value_741)
                                value_742 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_742)
                                value_743 = _Cell(value_742)
                                _stmt_stack[-1].append(value_743)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_744 = local_t2p_l4862_e63fd2945e_14.get()
                                        _stmt_stack[-1].append(value_744)
                                        value_745 = _Cell(value_744)
                                        _stmt_stack[-1].append(value_745)
                                        value_746 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_745)
                                        _stmt_stack[-1].append(value_746)
                                        value_747 = _Cell(value_746)
                                        _stmt_stack[-1].append(value_747)
                                        def value_748():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_749 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                    _stmt_stack[-1].append(value_749)
                                                    local_t2p_l4908_6ee451c835_749 = value_749
                                                    _roots.scopes[-1].append(local_t2p_l4908_6ee451c835_749)
                                                with _roots.heap.statement_context:
                                                    value_751 = local_t2p_l4908_6ee451c835_749
                                                    value_752 = _Cell(value_751)
                                                    _stmt_stack[-1].append(value_752)
                                                    value_753 = local_t2p_l4883_0c3862572f_60.get()
                                                    _stmt_stack[-1].append(value_753)
                                                    value_754 = _Cell(value_753)
                                                    _stmt_stack[-1].append(value_754)
                                                    value_755 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_754)
                                                    _stmt_stack[-1].append(value_755)
                                                    value_756 = _Cell(value_755)
                                                    _stmt_stack[-1].append(value_756)
                                                    value_757 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_752, value_756)
                                                with _roots.heap.statement_context:
                                                    value_758 = local_t2p_l4908_6ee451c835_749
                                                    value_759 = _Cell(value_758)
                                                    _stmt_stack[-1].append(value_759)
                                                    value_760 = local_t2p_l4874_9c559fd729_26.get()
                                                    _stmt_stack[-1].append(value_760)
                                                    value_761 = _Cell(value_760)
                                                    _stmt_stack[-1].append(value_761)
                                                    value_762 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_3777_dc807459d8(state, value_759, value_761)
                                                value_763 = local_t2p_l4908_6ee451c835_749
                                                value_764 = value_763
                                            return value_764
                                        value_765 = _roots.keep(value_748())
                                        value_766 = _Cell(value_765)
                                        _stmt_stack[-1].append(value_766)
                                        value_767 = _roots.keep(_Vector([value_747, value_766], 2))
                                        local_t2p_l4909_67e1ba13dd_767 = _roots.bind(_Cell(value_767))
                                    value_769 = _roots.keep(local_t2p_l4909_67e1ba13dd_767)
                                    value_770 = value_769
                                value_771 = _Cell(value_770)
                                _stmt_stack[-1].append(value_771)
                                value_772 = _Cell("")
                                _stmt_stack[-1].append(value_772)
                                value_773 = _Cell(False)
                                _stmt_stack[-1].append(value_773)
                                value_774 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_741, value_743, value_771, value_772, value_773)
                                _stmt_stack[-1].append(value_774)
                                value_775 = _Cell(value_774)
                                _stmt_stack[-1].append(value_775)
                                value_776 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_730, value_731, value_775)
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
                            value_777 = local_t2p_l4905_f1efc9a321_640
                            value_778 = value_777
                        value_779 = _Cell(value_778)
                        _stmt_stack[-1].append(value_779)
                        value_780 = local_t2p_l4867_a8234e1415_19.get()
                        _stmt_stack[-1].append(value_780)
                        value_781 = _Cell(value_780)
                        _stmt_stack[-1].append(value_781)
                        value_782 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_781)
                        _stmt_stack[-1].append(value_782)
                        value_783 = _Cell(value_782)
                        _stmt_stack[-1].append(value_783)
                        value_784 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_783)
                        value_785 = "" + value_784
                        value_786 = local_t2p_l4880_d467fd5f5f_48
                        value_787 = _Cell(value_786)
                        _stmt_stack[-1].append(value_787)
                        value_788 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_787)
                        _stmt_stack[-1].append(value_788)
                        value_789 = _Cell(value_788)
                        _stmt_stack[-1].append(value_789)
                        value_790 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_789)
                        value_791 = value_790 + ""
                        value_792 = ":" + value_791
                        value_793 = value_785 + value_792
                        value_794 = value_793
                        value_795 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_794,))
                        _stmt_stack[-1].append(value_795)
                        value_796 = _Cell(value_795)
                        _stmt_stack[-1].append(value_796)
                        value_797 = _roots.keep(_Vector([value_639, value_779, value_796], 3))
                        local_t2p_l4910_608496480d_797 = _roots.bind(_Cell(value_797))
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
                    value_799 = _roots.keep(local_t2p_l4910_608496480d_797)
                    value_800 = value_799
                value_801 = _Cell(value_800)
                _stmt_stack[-1].append(value_801)
                value_802 = _Cell("")
                _stmt_stack[-1].append(value_802)
                value_803 = _Cell(False)
                _stmt_stack[-1].append(value_803)
                value_804 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_633, value_635, value_801, value_802, value_803)
                _stmt_stack[-1].append(value_804)
                value_805 = _Cell(value_804)
                _stmt_stack[-1].append(value_805)
                value_806 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_623, value_805)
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
                value_807 = local_t2p_l4863_d0a4e54939_15.get()
                _stmt_stack[-1].append(value_807)
                value_808 = _Cell(value_807)
                _stmt_stack[-1].append(value_808)
                value_809 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_808)
                _stmt_stack[-1].append(value_809)
                value_810 = _Cell(value_809)
                _stmt_stack[-1].append(value_810)
                value_811 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_810)
                if value_811:
                    _stmt_stack.append([])
                    try:
                        value_812 = local_t2p_l4884_27153daa53_64
                        value_813 = _Cell(value_812)
                        _stmt_stack[-1].append(value_813)
                        value_814 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_813)
                        _stmt_stack[-1].append(value_814)
                        raise _Return(value_814)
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_815 = 0.0
                        value_816 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_815,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_817 = local_t2p_l4850_0f001422af_2.get()
                    _stmt_stack[-1].append(value_817)
                    value_818 = _Cell(value_817)
                    _stmt_stack[-1].append(value_818)
                    value_819 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_818)
                    _stmt_stack[-1].append(value_819)
                    value_820 = _Cell(value_819)
                    _stmt_stack[-1].append(value_820)
                    value_821 = _Cell("jsx")
                    _stmt_stack[-1].append(value_821)
                    value_822 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_820, value_821)
                    _stmt_stack[-1].append(value_822)
                    value_823 = value_822
                value_824 = _Cell(value_823)
                _stmt_stack[-1].append(value_824)
                value_825 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_825)
                value_826 = _Cell(value_825)
                _stmt_stack[-1].append(value_826)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_827 = local_t2p_l4866_f6f4008794_18.get()
                        _stmt_stack[-1].append(value_827)
                        value_828 = _Cell(value_827)
                        _stmt_stack[-1].append(value_828)
                        value_829 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_828)
                        _stmt_stack[-1].append(value_829)
                        value_830 = _Cell(value_829)
                        _stmt_stack[-1].append(value_830)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_831 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_831)
                                local_t2p_l4911_7491c6d8dd_831 = value_831
                                _roots.scopes[-1].append(local_t2p_l4911_7491c6d8dd_831)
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
                                value_833 = local_t2p_l4911_7491c6d8dd_831
                                value_834 = _Cell(value_833)
                                _stmt_stack[-1].append(value_834)
                                value_835 = _Cell("data-plugin")
                                _stmt_stack[-1].append(value_835)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_836 = local_t2p_l4879_23018b4869_44.get()
                                        _stmt_stack[-1].append(value_836)
                                        value_837 = _Cell(value_836)
                                        _stmt_stack[-1].append(value_837)
                                        value_838 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_837)
                                        _stmt_stack[-1].append(value_838)
                                        value_839 = _Cell(value_838)
                                        _stmt_stack[-1].append(value_839)
                                        value_840 = _Cell("module")
                                        _stmt_stack[-1].append(value_840)
                                        value_841 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_839, value_840)
                                        _stmt_stack[-1].append(value_841)
                                        local_t2p_l4912_917a45e32a_841 = value_841
                                        _roots.scopes[-1].append(local_t2p_l4912_917a45e32a_841)
                                    value_843 = local_t2p_l4912_917a45e32a_841
                                    value_844 = value_843.tag
                                    value_845 = value_844 == 0
                                    value_846 = value_845
                                    if not value_845:
                                        value_847 = local_t2p_l4912_917a45e32a_841
                                        value_848 = value_847.tag
                                        value_849 = value_848 == 1
                                        value_846 = value_849
                                    if value_846:
                                        value_851 = ""
                                        value_852 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_851,))
                                        _stmt_stack[-1].append(value_852)
                                        value_850 = value_852
                                    else:
                                        value_853 = local_t2p_l4912_917a45e32a_841
                                        value_850 = value_853
                                    value_854 = _roots.keep(value_850)
                                value_855 = _Cell(value_854)
                                _stmt_stack[-1].append(value_855)
                                value_856 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_834, value_835, value_855)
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
                                value_857 = local_t2p_l4911_7491c6d8dd_831
                                value_858 = _Cell(value_857)
                                _stmt_stack[-1].append(value_858)
                                value_859 = _Cell("data-slot-factory-children")
                                _stmt_stack[-1].append(value_859)
                                value_860 = local_t2p_l4867_a8234e1415_19.get()
                                _stmt_stack[-1].append(value_860)
                                value_861 = _Cell(value_860)
                                _stmt_stack[-1].append(value_861)
                                value_862 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_861)
                                _stmt_stack[-1].append(value_862)
                                value_863 = _Cell(value_862)
                                _stmt_stack[-1].append(value_863)
                                value_864 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_858, value_859, value_863)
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
                                value_865 = local_t2p_l4911_7491c6d8dd_831
                                value_866 = _Cell(value_865)
                                _stmt_stack[-1].append(value_866)
                                value_867 = _Cell("style")
                                _stmt_stack[-1].append(value_867)
                                value_868 = local_t2p_l4869_6e136328de_21.get()
                                _stmt_stack[-1].append(value_868)
                                value_869 = _Cell(value_868)
                                _stmt_stack[-1].append(value_869)
                                value_870 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_869)
                                _stmt_stack[-1].append(value_870)
                                value_871 = _Cell(value_870)
                                _stmt_stack[-1].append(value_871)
                                value_872 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_866, value_867, value_871)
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
                                value_873 = local_t2p_l4911_7491c6d8dd_831
                                value_874 = _Cell(value_873)
                                _stmt_stack[-1].append(value_874)
                                value_875 = _Cell("children")
                                _stmt_stack[-1].append(value_875)
                                value_876 = local_t2p_l4884_27153daa53_64
                                value_877 = _Cell(value_876)
                                _stmt_stack[-1].append(value_877)
                                value_878 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_877)
                                _stmt_stack[-1].append(value_878)
                                value_879 = _Cell(value_878)
                                _stmt_stack[-1].append(value_879)
                                value_880 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_874, value_875, value_879)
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
                            value_881 = local_t2p_l4911_7491c6d8dd_831
                            value_882 = value_881
                        value_883 = _Cell(value_882)
                        _stmt_stack[-1].append(value_883)
                        value_884 = _roots.keep(_Vector([value_830, value_883], 2))
                        local_t2p_l4913_ab1385467d_884 = _roots.bind(_Cell(value_884))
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
                    value_886 = _roots.keep(local_t2p_l4913_ab1385467d_884)
                    value_887 = value_886
                value_888 = _Cell(value_887)
                _stmt_stack[-1].append(value_888)
                value_889 = _Cell("")
                _stmt_stack[-1].append(value_889)
                value_890 = _Cell(False)
                _stmt_stack[-1].append(value_890)
                value_891 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_824, value_826, value_888, value_889, value_890)
                _stmt_stack[-1].append(value_891)
                raise _Return(value_891)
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
                value_892 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_892)
                raise _Return(value_892)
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

_linked_fn_resource_0_mjs_t2p_call_48388____15ae46d401 = False
def fn_resource_0_mjs_t2p_call_48388____15ae46d401(state, local_t2p_l5073_f8ae1e9f05_0, local_t2p_l5074_145c2843e1_1, local_t2p_l5075_8b65c283a6_2, local_t2p_l5076_7568308974_3, local_t2p_l5077_d01226cfad_4):
    "Generated function: fn_resource_0_mjs_t2p_call_48388____15ae46d401"
    global _linked_fn_resource_0_mjs_t2p_call_48388____15ae46d401, unit_05b0e11c6767, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_48388____15ae46d401:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_48388____15ae46d401 = True
    with state._heap.frame(state, (local_t2p_l5073_f8ae1e9f05_0, local_t2p_l5074_145c2843e1_1, local_t2p_l5075_8b65c283a6_2, local_t2p_l5076_7568308974_3, local_t2p_l5077_d01226cfad_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5073_f8ae1e9f05_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5077_d01226cfad_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5074_145c2843e1_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5075_8b65c283a6_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5076_7568308974_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5077_d01226cfad_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l5077_d01226cfad_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l5077_d01226cfad_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(2.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_05b0e11c6767.fn_resource_0_mjs_t2p_fn_48388____a96a310da4(state, value_7, value_9, value_11, value_13, value_15, value_20, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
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

_linked_fn_resource_0_mjs_t2p_call_55751____86bdb44fd7 = False
def fn_resource_0_mjs_t2p_call_55751____86bdb44fd7(state, local_t2p_l5648_1a3bf7e755_0, local_t2p_l5649_c8b5628372_1, local_t2p_l5650_f1c59628fc_2, local_t2p_l5651_629d56bf67_3, local_t2p_l5652_7d43ce5351_4, local_t2p_l5653_dc5ecb313b_5, local_t2p_l5654_5eb886ea7e_6, local_t2p_l5655_b5e73e330f_7, local_t2p_l5656_56e1e951be_8, local_t2p_l5657_e21418544e_9, local_t2p_l5658_62e05a2800_10, local_t2p_l5659_46da3095fc_11, local_t2p_l5660_6068fb6fec_12, local_t2p_l5661_be7456e688_13):
    "Generated function: fn_resource_0_mjs_t2p_call_55751____86bdb44fd7"
    global _linked_fn_resource_0_mjs_t2p_call_55751____86bdb44fd7, unit_8bbb157562b1, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_call_55751____86bdb44fd7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_call_55751____86bdb44fd7 = True
    with state._heap.frame(state, (local_t2p_l5648_1a3bf7e755_0, local_t2p_l5649_c8b5628372_1, local_t2p_l5650_f1c59628fc_2, local_t2p_l5651_629d56bf67_3, local_t2p_l5652_7d43ce5351_4, local_t2p_l5653_dc5ecb313b_5, local_t2p_l5654_5eb886ea7e_6, local_t2p_l5655_b5e73e330f_7, local_t2p_l5656_56e1e951be_8, local_t2p_l5657_e21418544e_9, local_t2p_l5658_62e05a2800_10, local_t2p_l5659_46da3095fc_11, local_t2p_l5660_6068fb6fec_12, local_t2p_l5661_be7456e688_13,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l5648_1a3bf7e755_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l5649_c8b5628372_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l5650_f1c59628fc_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l5651_629d56bf67_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l5652_7d43ce5351_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l5653_dc5ecb313b_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l5654_5eb886ea7e_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l5655_b5e73e330f_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l5656_56e1e951be_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l5657_e21418544e_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l5661_be7456e688_13.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l5658_62e05a2800_10.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l5659_46da3095fc_11.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l5661_be7456e688_13.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(0.0)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_fn_55751____841a186223(state, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_45)
                _stmt_stack[-1].append(value_46)
                _roots.operands[0].append(value_46)
                return value_46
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

_linked_fn_resource_0_mjs_t2p_call_54716____2a26bda287 = False
def fn_resource_0_mjs_t2p_call_54716____2a26bda287(state, local_t2p_l5762_d479b51dc4_0, local_t2p_l5763_69e50b1bc0_1, local_t2p_l5764_316d0e78a5_2, local_t2p_l5765_b295074edf_3, local_t2p_l5766_cc3715398d_4, local_t2p_l5767_e4ad6c7f9b_5, local_t2p_l5768_0c1fd50408_6, local_t2p_l5769_66696daa0d_7, local_t2p_l5770_8634c7357c_8, local_t2p_l5771_1d1e51aea6_9, local_t2p_l5772_3e1735670c_10, local_t2p_l5773_38ba8efb08_11):
    "Generated function: fn_resource_0_mjs_t2p_call_54716____2a26bda287"
    global _linked_fn_resource_0_mjs_t2p_call_54716____2a26bda287, unit_8bbb157562b1, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_54716____2a26bda287:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_54716____2a26bda287 = True
    with state._heap.frame(state, (local_t2p_l5762_d479b51dc4_0, local_t2p_l5763_69e50b1bc0_1, local_t2p_l5764_316d0e78a5_2, local_t2p_l5765_b295074edf_3, local_t2p_l5766_cc3715398d_4, local_t2p_l5767_e4ad6c7f9b_5, local_t2p_l5768_0c1fd50408_6, local_t2p_l5769_66696daa0d_7, local_t2p_l5770_8634c7357c_8, local_t2p_l5771_1d1e51aea6_9, local_t2p_l5772_3e1735670c_10, local_t2p_l5773_38ba8efb08_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l5762_d479b51dc4_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l5763_69e50b1bc0_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l5764_316d0e78a5_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l5765_b295074edf_3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l5766_cc3715398d_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l5767_e4ad6c7f9b_5.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l5768_0c1fd50408_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l5769_66696daa0d_7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l5773_38ba8efb08_11.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l5770_8634c7357c_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l5771_1d1e51aea6_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l5772_3e1735670c_10.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l5773_38ba8efb08_11.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(0.0)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l5773_38ba8efb08_11.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(1.0)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_43, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l5773_38ba8efb08_11.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(2.0)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l5773_38ba8efb08_11.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(3.0)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_53, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l5773_38ba8efb08_11.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(4.0)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_58, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_fn_54716____4568c28906(state, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_41, value_46, value_51, value_56, value_61)
                _stmt_stack[-1].append(value_62)
                _roots.operands[0].append(value_62)
                return value_62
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

_linked_fn_resource_0_mjs_t2p_call_60344____f7b9d6ce48 = False
def fn_resource_0_mjs_t2p_call_60344____f7b9d6ce48(state, local_t2p_l6206_81fd9314b8_0, local_t2p_l6207_f8b2ecca90_1, local_t2p_l6208_86c09f50de_2, local_t2p_l6209_35c971d0eb_3, local_t2p_l6210_03ff6ea5c9_4):
    "Generated function: fn_resource_0_mjs_t2p_call_60344____f7b9d6ce48"
    global _linked_fn_resource_0_mjs_t2p_call_60344____f7b9d6ce48, unit_4c2ce7d21b60, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_60344____f7b9d6ce48:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_60344____f7b9d6ce48 = True
    with state._heap.frame(state, (local_t2p_l6206_81fd9314b8_0, local_t2p_l6207_f8b2ecca90_1, local_t2p_l6208_86c09f50de_2, local_t2p_l6209_35c971d0eb_3, local_t2p_l6210_03ff6ea5c9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6206_81fd9314b8_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6210_03ff6ea5c9_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6207_f8b2ecca90_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6208_86c09f50de_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l6210_03ff6ea5c9_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_fn_60344____22dfd0cba1(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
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

_linked_fn_resource_0_mjs_t2p_fn_61039____a81451418c = False
def fn_resource_0_mjs_t2p_fn_61039____a81451418c(state, local_t2p_l6211_e9c476ead8_0, local_t2p_l6212_4b5d2f00ab_1, local_t2p_l6213_dc96cee669_2, local_t2p_l6214_0b9959b441_3):
    "Generated function: fn_resource_0_mjs_t2p_fn_61039____a81451418c"
    global _linked_fn_resource_0_mjs_t2p_fn_61039____a81451418c, unit_51fda80c043a, unit_73e301235121, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_61039____a81451418c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_61039____a81451418c = True
    with state._heap.frame(state, (local_t2p_l6211_e9c476ead8_0, local_t2p_l6212_4b5d2f00ab_1, local_t2p_l6213_dc96cee669_2, local_t2p_l6214_0b9959b441_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l6215_f7f59dc81c_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l6215_f7f59dc81c_5)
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
                        value_7 = local_t2p_l6215_f7f59dc81c_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("entry")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l6214_0b9959b441_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_8, value_9, value_11)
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
                        value_13 = local_t2p_l6215_f7f59dc81c_5
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("id")
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l6214_0b9959b441_3.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("options")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("id")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_14, value_15, value_23)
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
                        value_25 = local_t2p_l6215_f7f59dc81c_5
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("order")
                        _stmt_stack[-1].append(value_27)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l6214_0b9959b441_3.get()
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell("options")
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_29, value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell("order")
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_32, value_33)
                                _stmt_stack[-1].append(value_34)
                                local_t2p_l6216_e3f5550d7e_34 = value_34
                                _roots.scopes[-1].append(local_t2p_l6216_e3f5550d7e_34)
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
                            value_36 = local_t2p_l6216_e3f5550d7e_34
                            value_37 = value_36.tag
                            value_38 = value_37 == 0
                            value_39 = value_38
                            if not value_38:
                                value_40 = local_t2p_l6216_e3f5550d7e_34
                                value_41 = value_40.tag
                                value_42 = value_41 == 1
                                value_39 = value_42
                            if value_39:
                                value_44 = 0.0
                                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_44,))
                                _stmt_stack[-1].append(value_45)
                                value_43 = value_45
                            else:
                                value_46 = local_t2p_l6216_e3f5550d7e_34
                                value_43 = value_46
                            value_47 = _roots.keep(value_43)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_26, value_27, value_48)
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
                    value_50 = local_t2p_l6215_f7f59dc81c_5
                    value_51 = value_50
                _roots.operands[0].append(value_51)
                return value_51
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

_linked_fn_resource_0_mjs_t2p_call_61039____c079ca4a68 = False
def fn_resource_0_mjs_t2p_call_61039____c079ca4a68(state, local_t2p_l6217_a38fa8112f_0, local_t2p_l6218_e0c20059d9_1, local_t2p_l6219_5f016e8350_2, local_t2p_l6220_c3407b22d3_3):
    "Generated function: fn_resource_0_mjs_t2p_call_61039____c079ca4a68"
    global _linked_fn_resource_0_mjs_t2p_call_61039____c079ca4a68, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_61039____c079ca4a68:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_61039____c079ca4a68 = True
    with state._heap.frame(state, (local_t2p_l6217_a38fa8112f_0, local_t2p_l6218_e0c20059d9_1, local_t2p_l6219_5f016e8350_2, local_t2p_l6220_c3407b22d3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6220_c3407b22d3_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6217_a38fa8112f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6218_e0c20059d9_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6220_c3407b22d3_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_resource_0_mjs_t2p_fn_61039____a81451418c(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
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

_linked_fn_resource_0_mjs_t2p_call_84960____d9675c9372 = False
def fn_resource_0_mjs_t2p_call_84960____d9675c9372(state, local_t2p_l7269_d1d20a450f_0, local_t2p_l7270_b74047fc11_1, local_t2p_l7271_58f80ea82f_2, local_t2p_l7272_a1ab45c335_3, local_t2p_l7273_53d5e7ceaf_4, local_t2p_l7274_221f0a1396_5):
    "Generated function: fn_resource_0_mjs_t2p_call_84960____d9675c9372"
    global _linked_fn_resource_0_mjs_t2p_call_84960____d9675c9372, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_call_84960____d9675c9372:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_call_84960____d9675c9372 = True
    with state._heap.frame(state, (local_t2p_l7269_d1d20a450f_0, local_t2p_l7270_b74047fc11_1, local_t2p_l7271_58f80ea82f_2, local_t2p_l7272_a1ab45c335_3, local_t2p_l7273_53d5e7ceaf_4, local_t2p_l7274_221f0a1396_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l7269_d1d20a450f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7270_b74047fc11_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7274_221f0a1396_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l7271_58f80ea82f_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l7272_a1ab45c335_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a75de213592d.fn_resource_0_mjs_t2p_fn_84960____ba63f839d6(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_resource_0_mjs_t2p_generator_86947_87042_81f9bf7959 = False
def fn_resource_0_mjs_t2p_generator_86947_87042_81f9bf7959(state, local_t2p_l7348_6759dc18f0_0, local_t2p_l7349_3a7c2b1e07_1, local_t2p_l7350_450cd1398f_2) -> None:
    "Generated function: fn_resource_0_mjs_t2p_generator_86947_87042_81f9bf7959"
    global _linked_fn_resource_0_mjs_t2p_generator_86947_87042_81f9bf7959, unit_6f581fc356f0, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_generator_86947_87042_81f9bf7959:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_generator_86947_87042_81f9bf7959 = True
    with state._heap.frame(state, (local_t2p_l7348_6759dc18f0_0, local_t2p_l7349_3a7c2b1e07_1, local_t2p_l7350_450cd1398f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7350_450cd1398f_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7350_450cd1398f_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7348_6759dc18f0_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7349_3a7c2b1e07_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke(argument2):
                        return unit_6f581fc356f0.fn_resource_0_mjs_t2p_generator_86947_86947_d19ae4d2ca(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _storage._copy_1aae260824799b(value_15, True)
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _Cell(value_18)
                        return value_14(value_17, value_19)
                    return _Function(unit_6f581fc356f0.fn_resource_0_mjs_t2p_generator_86947_86947_d19ae4d2ca, invoke, clone, state._function_code(unit_6f581fc356f0.fn_resource_0_mjs_t2p_generator_86947_86947_d19ae4d2ca), (state, capture0, capture1,))
                value_20 = _roots.keep(value_14(value_11, value_13))
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPause_4614____a2da50e18f(state, value_5, value_9, value_21)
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

_linked_fn_resource_0_mjs_t2p_call_86980____1d697d5022 = False
def fn_resource_0_mjs_t2p_call_86980____1d697d5022(state, local_t2p_l7369_2dae9a01b8_0, local_t2p_l7370_193fc2074d_1, local_t2p_l7371_78187662fd_2, local_t2p_l7372_f36578489e_3, local_t2p_l7373_1c8260c291_4):
    "Generated function: fn_resource_0_mjs_t2p_call_86980____1d697d5022"
    global _linked_fn_resource_0_mjs_t2p_call_86980____1d697d5022, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_call_86980____1d697d5022:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_call_86980____1d697d5022 = True
    with state._heap.frame(state, (local_t2p_l7369_2dae9a01b8_0, local_t2p_l7370_193fc2074d_1, local_t2p_l7371_78187662fd_2, local_t2p_l7372_f36578489e_3, local_t2p_l7373_1c8260c291_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l7369_2dae9a01b8_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l7373_1c8260c291_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7370_193fc2074d_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7371_78187662fd_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_fn_86980____a4986cde5b(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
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

_linked_fn_resource_0_mjs_t2p_fn_22619____9670715bed = False
def fn_resource_0_mjs_t2p_fn_22619____9670715bed(state, local_t2p_l7582_c903678e7b_0, local_t2p_l7583_9ccda15f73_1, local_t2p_l7584_907de7d341_2, local_t2p_l7585_f540b50160_3, local_t2p_l7586_ecb1c87253_4, local_t2p_l7587_67abdcb9f0_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_22619____9670715bed"
    global _linked_fn_resource_0_mjs_t2p_fn_22619____9670715bed, unit_73e301235121, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_22619____9670715bed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_22619____9670715bed = True
    with state._heap.frame(state, (local_t2p_l7582_c903678e7b_0, local_t2p_l7583_9ccda15f73_1, local_t2p_l7584_907de7d341_2, local_t2p_l7585_f540b50160_3, local_t2p_l7586_ecb1c87253_4, local_t2p_l7587_67abdcb9f0_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l7587_67abdcb9f0_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = _Vector([], 0)
                        local_t2p_l7588_0cfd2555a3_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l7588_0cfd2555a3_11)
                    value_14 = value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("getSnapshot")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_8, value_10, value_15, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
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
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_19)
                return value_19
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_27962____d9490144ed = False
def fn_resource_0_mjs_t2p_fn_27962____d9490144ed(state, local_t2p_l7886_bb39c9787e_0, local_t2p_l7887_5cf7dc1257_1, local_t2p_l7888_dedd491cd2_2, local_t2p_l7889_6176ea02c3_3, local_t2p_l7890_aafe8921c2_4, local_t2p_l7891_525eedefd9_5, local_t2p_l7892_026e3d49ec_6, local_t2p_l7893_e0b9b6113a_7, local_t2p_l7894_f3b6bc4f1a_8, local_t2p_l7895_6e2b04ea0f_9):
    "Generated function: fn_resource_0_mjs_t2p_fn_27962____d9490144ed"
    global _linked_fn_resource_0_mjs_t2p_fn_27962____d9490144ed, unit_73e301235121, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_fn_27962____d9490144ed:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_fn_27962____d9490144ed = True
    with state._heap.frame(state, (local_t2p_l7886_bb39c9787e_0, local_t2p_l7887_5cf7dc1257_1, local_t2p_l7888_dedd491cd2_2, local_t2p_l7889_6176ea02c3_3, local_t2p_l7890_aafe8921c2_4, local_t2p_l7891_525eedefd9_5, local_t2p_l7892_026e3d49ec_6, local_t2p_l7893_e0b9b6113a_7, local_t2p_l7894_f3b6bc4f1a_8, local_t2p_l7895_6e2b04ea0f_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = _Cell("call")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l7896_7babcdbc96_13 = value_13
                _roots.scopes[-1].append(local_t2p_l7896_7babcdbc96_13)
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
                value_15 = local_t2p_l7896_7babcdbc96_13
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l7888_dedd491cd2_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_23 = 0.0
                                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_23,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_25)
                            value_26 = value_25
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l7893_e0b9b6113a_7.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l7894_f3b6bc4f1a_8.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l7895_6e2b04ea0f_9.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _roots.keep(_Vector([value_27, value_29, value_31, value_33], 4))
                        local_t2p_l7897_fbfd529249_34 = _roots.bind(_Cell(value_34))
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
                    value_36 = _roots.keep(local_t2p_l7897_fbfd529249_34)
                    value_37 = value_36
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("keyedHookCall")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_20, value_22, value_38, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_42)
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
                value_44 = local_t2p_l7886_bb39c9787e_0.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l7887_5cf7dc1257_1.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _roots.keep(_Vector([value_53], 1))
                        local_t2p_l7898_d71f8a9997_54 = _roots.bind(_Cell(value_54))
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
                    value_56 = _roots.keep(local_t2p_l7898_d71f8a9997_54)
                    value_57 = value_56
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("observableHook")
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(True)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_47, value_49, value_58, value_59, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_65 = local_t2p_l7896_7babcdbc96_13
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell("selector")
                                _stmt_stack[-1].append(value_69)
                                value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_68, value_69)
                                _stmt_stack[-1].append(value_70)
                                local_t2p_l7899_217670f3ae_70 = value_70
                                _roots.scopes[-1].append(local_t2p_l7899_217670f3ae_70)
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
                            value_72 = local_t2p_l7899_217670f3ae_70
                            value_73 = value_72.tag
                            value_74 = value_73 == 0
                            value_75 = value_74
                            if not value_74:
                                value_76 = local_t2p_l7899_217670f3ae_70
                                value_77 = value_76.tag
                                value_78 = value_77 == 1
                                value_75 = value_78
                            if value_75:
                                value_80 = local_t2p_l7889_6176ea02c3_3.get()
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81)
                                _stmt_stack[-1].append(value_82)
                                value_79 = value_82
                            else:
                                value_83 = local_t2p_l7899_217670f3ae_70
                                value_79 = value_83
                            value_84 = _roots.keep(value_79)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = local_t2p_l7896_7babcdbc96_13
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell("equal")
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_89, value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _roots.keep(_Vector([value_85, value_92], 2))
                        local_t2p_l7900_e65dae2fbb_93 = _roots.bind(_Cell(value_93))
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
                    value_95 = _roots.keep(local_t2p_l7900_e65dae2fbb_93)
                    value_96 = value_95
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell("observableHook(...)")
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(True)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_62, value_64, value_97, value_98, value_99)
                _stmt_stack[-1].append(value_100)
                _roots.operands[0].append(value_100)
                return value_100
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
                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_101)
                return value_101
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_35896____924d6fd82c = False
def fn_resource_0_mjs_t2p_fn_35896____924d6fd82c(state, local_t2p_l7916_57c5b37271_0, local_t2p_l7917_cee87fd5d2_1, local_t2p_l7918_81b08305a5_2):
    "Generated function: fn_resource_0_mjs_t2p_fn_35896____924d6fd82c"
    global _linked_fn_resource_0_mjs_t2p_fn_35896____924d6fd82c, unit_4c2ce7d21b60, unit_978244ecfe9e
    if not _linked_fn_resource_0_mjs_t2p_fn_35896____924d6fd82c:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_resource_0_mjs_t2p_fn_35896____924d6fd82c = True
    with state._heap.frame(state, (local_t2p_l7916_57c5b37271_0, local_t2p_l7917_cee87fd5d2_1, local_t2p_l7918_81b08305a5_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("()=>{}")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                def value_9():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_35900____33a72d82d7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_9()
                    return _Function(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_35900____33a72d82d7, invoke, clone, state._function_code(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_35900____33a72d82d7), (state, ))
                value_10 = _roots.keep(value_9())
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_4, value_5, value_6, value_7, value_8, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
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

_linked_fn_resource_0_mjs_t2p_fn_35926____23276e033e = False
def fn_resource_0_mjs_t2p_fn_35926____23276e033e(state, local_t2p_l7923_ca83d715b7_0, local_t2p_l7924_deac328816_1, local_t2p_l7925_ba6dc60d32_2):
    "Generated function: fn_resource_0_mjs_t2p_fn_35926____23276e033e"
    global _linked_fn_resource_0_mjs_t2p_fn_35926____23276e033e, unit_d79bc5f7d0bd
    if not _linked_fn_resource_0_mjs_t2p_fn_35926____23276e033e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_resource_0_mjs_t2p_fn_35926____23276e033e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = 0.0
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_4,))
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l7923_ca83d715b7_0, local_t2p_l7924_deac328816_1, local_t2p_l7925_ba6dc60d32_2, _leaf_result))

_linked_fn_resource_0_mjs_t2p_class_expression_3687_c6685d9134 = False
def fn_resource_0_mjs_t2p_class_expression_3687_c6685d9134(state):
    "Generated function: fn_resource_0_mjs_t2p_class_expression_3687_c6685d9134"
    global _linked_fn_resource_0_mjs_t2p_class_expression_3687_c6685d9134, unit_3d0c4d3b503e, unit_9cf40e83cb9a, unit_f3e69b8f1871, unit_fa6768f26563, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_class_expression_3687_c6685d9134:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_class_expression_3687_c6685d9134 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1 = _Cell("HocContentError")
                        _stmt_stack[-1].append(value_1)
                        value_2 = _Cell(False)
                        _stmt_stack[-1].append(value_2)
                        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                        _stmt_stack[-1].append(value_3)
                        local_t2p_l7945_f8797a448f_3 = value_3
                        _roots.scopes[-1].append(local_t2p_l7945_f8797a448f_3)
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
                        value_5 = _Cell("Error")
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(True)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l7946_5fce14ce4f_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l7946_5fce14ce4f_7)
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
                        value_9 = _Cell("HocContentError")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l7945_f8797a448f_3
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l7946_5fce14ce4f_7
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        def value_14(capture0, capture1):
                            def invoke(argument2, argument3, argument4):
                                return unit_fbeb2080251a.fn_resource_0_mjs_t2p_construct_36877____0f5b78dccb(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_15 = capture0.get()
                                value_16 = _Cell(value_15)
                                value_17 = capture1.get()
                                value_18 = _storage._copy_1aae260824799b(value_17, True)
                                value_19 = _Cell(value_18)
                                return value_14(value_16, value_19)
                            return _Function(unit_fbeb2080251a.fn_resource_0_mjs_t2p_construct_36877____0f5b78dccb, invoke, clone, state._function_code(unit_fbeb2080251a.fn_resource_0_mjs_t2p_construct_36877____0f5b78dccb), (state, capture0, capture1,))
                        value_20 = _roots.keep(value_14(value_11, value_13))
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l7946_5fce14ce4f_7
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_dc9e4d571b(state, value_9, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l7947_6abe2f98c8_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l7947_6abe2f98c8_24)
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
                        value_26 = local_t2p_l7947_6abe2f98c8_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("prototype")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l7948_0ec0de14a6_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l7948_0ec0de14a6_29)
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
                        value_31 = local_t2p_l7945_f8797a448f_3
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l7947_6abe2f98c8_24
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_34)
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
                    value_36 = local_t2p_l7947_6abe2f98c8_24
                    value_37 = value_36
                _roots.operands[0].append(value_37)
                return value_37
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

_linked_fn_resource_0_mjs_t2p_construct_37416____8973cd9738 = False
def fn_resource_0_mjs_t2p_construct_37416____8973cd9738(state, local_t2p_l8107_3c2f4f19d0_0, local_t2p_l8108_696df4668b_1, local_t2p_l8109_bd923cf01f_2, local_t2p_l8110_6a08bcba4a_3, local_t2p_l8111_573d3b88f9_4, local_t2p_l8112_faa877ff70_5, local_t2p_l8113_cbf84c01b8_6, local_t2p_l8114_ac99f83a7e_7, local_t2p_l8115_73c5487922_8):
    "Generated function: fn_resource_0_mjs_t2p_construct_37416____8973cd9738"
    global _linked_fn_resource_0_mjs_t2p_construct_37416____8973cd9738, unit_05b0e11c6767
    if not _linked_fn_resource_0_mjs_t2p_construct_37416____8973cd9738:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        _linked_fn_resource_0_mjs_t2p_construct_37416____8973cd9738 = True
    with state._heap.frame(state, (local_t2p_l8107_3c2f4f19d0_0, local_t2p_l8108_696df4668b_1, local_t2p_l8109_bd923cf01f_2, local_t2p_l8110_6a08bcba4a_3, local_t2p_l8111_573d3b88f9_4, local_t2p_l8112_faa877ff70_5, local_t2p_l8113_cbf84c01b8_6, local_t2p_l8114_ac99f83a7e_7, local_t2p_l8115_73c5487922_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l8107_3c2f4f19d0_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l8108_696df4668b_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8109_bd923cf01f_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8110_6a08bcba4a_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8111_573d3b88f9_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8113_cbf84c01b8_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l8112_faa877ff70_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l8114_ac99f83a7e_7.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l8115_73c5487922_8.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_05b0e11c6767.fn_resource_0_mjs_t2p_ctor_37416____7aecddab6b(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27)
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

_linked_fn_resource_0_mjs_t2p_fn_65287____5b1f1d903b = False
def fn_resource_0_mjs_t2p_fn_65287____5b1f1d903b(state, local_t2p_l8257_c1ad064def_0, local_t2p_l8258_7a6fa46bec_1, local_t2p_l8259_4ae1ce8a02_2, local_t2p_l8260_3546d7764b_3, local_t2p_l8261_b8cf099be3_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_65287____5b1f1d903b"
    global _linked_fn_resource_0_mjs_t2p_fn_65287____5b1f1d903b, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_65287____5b1f1d903b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_65287____5b1f1d903b = True
    with state._heap.frame(state, (local_t2p_l8257_c1ad064def_0, local_t2p_l8258_7a6fa46bec_1, local_t2p_l8259_4ae1ce8a02_2, local_t2p_l8260_3546d7764b_3, local_t2p_l8261_b8cf099be3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l8258_7a6fa46bec_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("_scopeRevision")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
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

_linked_fn_resource_0_mjs_t2p_fn_65373____335ef3bf0c = False
def fn_resource_0_mjs_t2p_fn_65373____335ef3bf0c(state, local_t2p_l8268_0d1281f83c_0, local_t2p_l8269_acc55aca3c_1, local_t2p_l8270_93f8590b5b_2, local_t2p_l8271_90ac9e1c71_3, local_t2p_l8272_26abd4095d_4, local_t2p_l8273_575fe03841_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_65373____335ef3bf0c"
    global _linked_fn_resource_0_mjs_t2p_fn_65373____335ef3bf0c, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_65373____335ef3bf0c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_65373____335ef3bf0c = True
    with state._heap.frame(state, (local_t2p_l8268_0d1281f83c_0, local_t2p_l8269_acc55aca3c_1, local_t2p_l8270_93f8590b5b_2, local_t2p_l8271_90ac9e1c71_3, local_t2p_l8272_26abd4095d_4, local_t2p_l8273_575fe03841_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l8269_acc55aca3c_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("_scopeListeners")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l8274_6089229ccd_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l8274_6089229ccd_10)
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
                        value_12 = local_t2p_l8274_6089229ccd_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "delete"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l8275_32cb1273a0_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l8275_32cb1273a0_17)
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
                        value_19 = local_t2p_l8274_6089229ccd_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l8275_32cb1273a0_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l8276_d536732219_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l8276_d536732219_23)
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
                    value_25 = local_t2p_l8276_d536732219_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l8274_6089229ccd_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l8275_32cb1273a0_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l8270_93f8590b5b_2.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l8277_89e88540da_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l8277_89e88540da_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_26, value_28, value_30, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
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
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_40)
                return value_40
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_65588____bfe0a6d34d = False
def fn_resource_0_mjs_t2p_call_65588____bfe0a6d34d(state, local_t2p_l8452_91a314dcf4_0, local_t2p_l8453_42fec50b52_1, local_t2p_l8454_7d51282dda_2, local_t2p_l8455_a7990e5c36_3, local_t2p_l8456_901ff1dab0_4, local_t2p_l8457_e8473b9fd2_5, local_t2p_l8458_e2ea164a08_6, local_t2p_l8459_ceeb49a925_7, local_t2p_l8460_b427d13e9f_8):
    "Generated function: fn_resource_0_mjs_t2p_call_65588____bfe0a6d34d"
    global _linked_fn_resource_0_mjs_t2p_call_65588____bfe0a6d34d, unit_6f581fc356f0
    if not _linked_fn_resource_0_mjs_t2p_call_65588____bfe0a6d34d:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        _linked_fn_resource_0_mjs_t2p_call_65588____bfe0a6d34d = True
    with state._heap.frame(state, (local_t2p_l8452_91a314dcf4_0, local_t2p_l8453_42fec50b52_1, local_t2p_l8454_7d51282dda_2, local_t2p_l8455_a7990e5c36_3, local_t2p_l8456_901ff1dab0_4, local_t2p_l8457_e8473b9fd2_5, local_t2p_l8458_e2ea164a08_6, local_t2p_l8459_ceeb49a925_7, local_t2p_l8460_b427d13e9f_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l8452_91a314dcf4_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l8453_42fec50b52_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8454_7d51282dda_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8455_a7990e5c36_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8456_901ff1dab0_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8460_b427d13e9f_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l8457_e8473b9fd2_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l8458_e2ea164a08_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_fn_65588____f6aef1c2bf(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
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

_linked_fn_resource_0_mjs_t2p_method_67832____4805975fb2 = False
def fn_resource_0_mjs_t2p_method_67832____4805975fb2(state, local_t2p_l8839_01bf41a9e1_0, local_t2p_l8840_162e2d16e6_1, local_t2p_l8841_d2b3b538ec_2, local_t2p_l8842_53b060dcd6_3, local_t2p_l8843_7d8bd9af51_4, local_t2p_l8844_82d88812f5_5, local_t2p_l8845_56adaeb0af_6, local_t2p_l8846_8a3573c1ea_7, local_t2p_l8847_579a1412e9_8, local_t2p_l8848_944070670e_9, local_t2p_l8849_bcb9e690c1_10):
    "Generated function: fn_resource_0_mjs_t2p_method_67832____4805975fb2"
    global _linked_fn_resource_0_mjs_t2p_method_67832____4805975fb2, unit_3d0c4d3b503e, unit_48257737a064, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_67832____4805975fb2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_67832____4805975fb2 = True
    with state._heap.frame(state, (local_t2p_l8839_01bf41a9e1_0, local_t2p_l8840_162e2d16e6_1, local_t2p_l8841_d2b3b538ec_2, local_t2p_l8842_53b060dcd6_3, local_t2p_l8843_7d8bd9af51_4, local_t2p_l8844_82d88812f5_5, local_t2p_l8845_56adaeb0af_6, local_t2p_l8846_8a3573c1ea_7, local_t2p_l8847_579a1412e9_8, local_t2p_l8848_944070670e_9, local_t2p_l8849_bcb9e690c1_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = _Cell("current")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l8850_915130b124_14 = value_14
                _roots.scopes[-1].append(local_t2p_l8850_915130b124_14)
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
                value_16 = local_t2p_l8850_915130b124_14
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l8847_579a1412e9_8.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell("_storeScopeOwners")
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_19, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l8851_d0ed73ee43_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l8851_d0ed73ee43_21)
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
                        value_23 = local_t2p_l8851_d0ed73ee43_21
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = "get"
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_24, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l8852_76050e32d5_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l8852_76050e32d5_28)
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
                        value_30 = local_t2p_l8851_d0ed73ee43_21
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l8852_76050e32d5_28
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_31, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l8853_3cfe891136_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l8853_3cfe891136_34)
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
                    value_36 = local_t2p_l8853_3cfe891136_34
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = local_t2p_l8851_d0ed73ee43_21
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l8852_76050e32d5_28
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_42 = local_t2p_l8849_bcb9e690c1_10.get()
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell("key")
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_43, value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _roots.keep(_Vector([value_46], 1))
                            local_t2p_l8854_6f762ec920_47 = _roots.bind(_Cell(value_47))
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
                        value_49 = _roots.keep(local_t2p_l8854_6f762ec920_47)
                        value_50 = value_49
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_37, value_39, value_41, value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_54)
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
                value_56 = local_t2p_l8850_915130b124_14
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l8849_bcb9e690c1_10.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("ctx")
                _stmt_stack[-1].append(value_62)
                value_63 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_61, value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_59, value_64)
                value_66 = value_65
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_66,))
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_68)
                if value_69:
                    try:
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_70)
                        return value_70
                    finally:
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
            _stmt_stack.append([])
            try:
                value_71 = local_t2p_l8850_915130b124_14
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                with _roots.heap.scope_context:
                    try:
                        value_75 = 0.0
                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_75,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_74, value_79)
                value_81 = not (value_80)
                value_82 = value_81
                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_82,))
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_84)
                if value_85:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_86 = local_t2p_l8847_579a1412e9_8.get()
                                local_t2p_l8855_b960797f1f_86 = value_86
                                _roots.scopes[-1].append(local_t2p_l8855_b960797f1f_86)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_88 = local_t2p_l8855_b960797f1f_86
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = "releaseStoreScope"
                                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_90,))
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_89, value_92)
                                _stmt_stack[-1].append(value_93)
                                local_t2p_l8856_9e0c5c2e63_93 = value_93
                                _roots.scopes[-1].append(local_t2p_l8856_9e0c5c2e63_93)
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
                                value_95 = local_t2p_l8855_b960797f1f_86
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = local_t2p_l8856_9e0c5c2e63_93
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_96, value_98)
                                _stmt_stack[-1].append(value_99)
                                local_t2p_l8857_8b21c7fead_99 = value_99
                                _roots.scopes[-1].append(local_t2p_l8857_8b21c7fead_99)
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
                            value_101 = local_t2p_l8857_8b21c7fead_99
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l8855_b960797f1f_86
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l8856_9e0c5c2e63_93
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_107 = local_t2p_l8849_bcb9e690c1_10.get()
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell("key")
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_108, value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _roots.keep(_Vector([value_111], 1))
                                    local_t2p_l8858_714f868961_112 = _roots.bind(_Cell(value_112))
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
                                value_114 = _roots.keep(local_t2p_l8858_714f868961_112)
                                value_115 = value_114
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_102, value_104, value_106, value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = value_117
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_119 = local_t2p_l8847_579a1412e9_8.get()
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell("_storeScopeOwners")
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_120, value_121)
                        _stmt_stack[-1].append(value_122)
                        local_t2p_l8859_69db63dd95_122 = value_122
                        _roots.scopes[-1].append(local_t2p_l8859_69db63dd95_122)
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
                        value_124 = local_t2p_l8859_69db63dd95_122
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = "set"
                        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_126,))
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_125, value_128)
                        _stmt_stack[-1].append(value_129)
                        local_t2p_l8860_3ace6910ef_129 = value_129
                        _roots.scopes[-1].append(local_t2p_l8860_3ace6910ef_129)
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
                        value_131 = local_t2p_l8859_69db63dd95_122
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = local_t2p_l8860_3ace6910ef_129
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_132, value_134)
                        _stmt_stack[-1].append(value_135)
                        local_t2p_l8861_a8c67baa1f_135 = value_135
                        _roots.scopes[-1].append(local_t2p_l8861_a8c67baa1f_135)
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
                    value_137 = local_t2p_l8861_a8c67baa1f_135
                    value_138 = _Cell(value_137)
                    _stmt_stack[-1].append(value_138)
                    value_139 = local_t2p_l8859_69db63dd95_122
                    value_140 = _Cell(value_139)
                    _stmt_stack[-1].append(value_140)
                    value_141 = local_t2p_l8860_3ace6910ef_129
                    value_142 = _Cell(value_141)
                    _stmt_stack[-1].append(value_142)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_143 = local_t2p_l8849_bcb9e690c1_10.get()
                            _stmt_stack[-1].append(value_143)
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell("key")
                            _stmt_stack[-1].append(value_145)
                            value_146 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_144, value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = local_t2p_l8849_bcb9e690c1_10.get()
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = _Cell("ctx")
                            _stmt_stack[-1].append(value_150)
                            value_151 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_149, value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = _Cell(value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = _roots.keep(_Vector([value_147, value_152], 2))
                            local_t2p_l8862_b13428b4bd_153 = _roots.bind(_Cell(value_153))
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
                        value_155 = _roots.keep(local_t2p_l8862_b13428b4bd_153)
                        value_156 = value_155
                    value_157 = _Cell(value_156)
                    _stmt_stack[-1].append(value_157)
                    value_158 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_138, value_140, value_142, value_157)
                    _stmt_stack[-1].append(value_158)
                    value_159 = value_158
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
                        value_160 = local_t2p_l8849_bcb9e690c1_10.get()
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell("ctx")
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_161, value_162)
                        _stmt_stack[-1].append(value_163)
                        local_t2p_l8863_b532afab04_163 = value_163
                        _roots.scopes[-1].append(local_t2p_l8863_b532afab04_163)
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
                        value_165 = local_t2p_l8863_b532afab04_163
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = "effect"
                        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_167,))
                        _stmt_stack[-1].append(value_168)
                        value_169 = _Cell(value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_166, value_169)
                        _stmt_stack[-1].append(value_170)
                        local_t2p_l8864_2f6146a932_170 = value_170
                        _roots.scopes[-1].append(local_t2p_l8864_2f6146a932_170)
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
                        value_172 = local_t2p_l8863_b532afab04_163
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = local_t2p_l8864_2f6146a932_170
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_173, value_175)
                        _stmt_stack[-1].append(value_176)
                        local_t2p_l8865_6c28eeb2cb_176 = value_176
                        _roots.scopes[-1].append(local_t2p_l8865_6c28eeb2cb_176)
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
                    value_178 = local_t2p_l8865_6c28eeb2cb_176
                    value_179 = _Cell(value_178)
                    _stmt_stack[-1].append(value_179)
                    value_180 = local_t2p_l8863_b532afab04_163
                    value_181 = _Cell(value_180)
                    _stmt_stack[-1].append(value_181)
                    value_182 = local_t2p_l8864_2f6146a932_170
                    value_183 = _Cell(value_182)
                    _stmt_stack[-1].append(value_183)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_184 = _Cell("")
                            _stmt_stack[-1].append(value_184)
                            value_185 = _Cell(0.0)
                            _stmt_stack[-1].append(value_185)
                            value_186 = _Cell("()=>()=>{if(this._storeScopeOwners.get(binding.key)!==binding.ctx)return;this._storeScopeOwners.delete(binding.key);this.releaseStoreScope(binding.key)}")
                            _stmt_stack[-1].append(value_186)
                            value_187 = _Cell(False)
                            _stmt_stack[-1].append(value_187)
                            value_188 = _Cell(True)
                            _stmt_stack[-1].append(value_188)
                            value_189 = local_t2p_l8839_01bf41a9e1_0.get()
                            _stmt_stack[-1].append(value_189)
                            value_190 = _Cell(value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = local_t2p_l8847_579a1412e9_8.get()
                            _stmt_stack[-1].append(value_191)
                            value_192 = _Cell(value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = local_t2p_l8849_bcb9e690c1_10.get()
                            _stmt_stack[-1].append(value_193)
                            value_194 = _Cell(value_193)
                            _stmt_stack[-1].append(value_194)
                            def value_195(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_48257737a064.fn_resource_0_mjs_t2p_call_68069____f844061935(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_196 = capture0.get()
                                    value_197 = _Cell(value_196)
                                    value_198 = capture1.get()
                                    value_199 = _storage._copy_1aae260824799b(value_198, True)
                                    value_200 = _Cell(value_199)
                                    value_201 = capture2.get()
                                    value_202 = _storage._copy_1aae260824799b(value_201, True)
                                    value_203 = _Cell(value_202)
                                    return value_195(value_197, value_200, value_203)
                                return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_call_68069____f844061935, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_call_68069____f844061935), (state, capture0, capture1, capture2,))
                            value_204 = _roots.keep(value_195(value_190, value_192, value_194))
                            value_205 = _Cell(value_204)
                            _stmt_stack[-1].append(value_205)
                            value_206 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_184, value_185, value_186, value_187, value_188, value_205)
                            _stmt_stack[-1].append(value_206)
                            value_207 = _Cell(value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = local_t2p_l8849_bcb9e690c1_10.get()
                            _stmt_stack[-1].append(value_208)
                            value_209 = _Cell(value_208)
                            _stmt_stack[-1].append(value_209)
                            value_210 = _Cell("key")
                            _stmt_stack[-1].append(value_210)
                            value_211 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_209, value_210)
                            _stmt_stack[-1].append(value_211)
                            value_212 = _Cell(value_211)
                            _stmt_stack[-1].append(value_212)
                            value_213 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_212)
                            value_214 = value_213 + ""
                            value_215 = "slots: store scope " + value_214
                            value_216 = value_215
                            value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_216,))
                            _stmt_stack[-1].append(value_217)
                            value_218 = _Cell(value_217)
                            _stmt_stack[-1].append(value_218)
                            value_219 = _roots.keep(_Vector([value_207, value_218], 2))
                            local_t2p_l8866_5dae375da6_219 = _roots.bind(_Cell(value_219))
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
                        value_221 = _roots.keep(local_t2p_l8866_5dae375da6_219)
                        value_222 = value_221
                    value_223 = _Cell(value_222)
                    _stmt_stack[-1].append(value_223)
                    value_224 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_179, value_181, value_183, value_223)
                    _stmt_stack[-1].append(value_224)
                    value_225 = value_224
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
                value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_226)
                return value_226
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_fn_70801____15118765a2 = False
def fn_resource_0_mjs_t2p_fn_70801____15118765a2(state, local_t2p_l9322_735cefe206_0, local_t2p_l9323_d367667964_1, local_t2p_l9324_d958ad92e6_2, local_t2p_l9325_98d00a77dd_3, local_t2p_l9326_5453479b4a_4, local_t2p_l9327_6b13289177_5, local_t2p_l9328_7a6ca016d6_6, local_t2p_l9329_e0d7827c94_7, local_t2p_l9330_cda4d99a90_8):
    "Generated function: fn_resource_0_mjs_t2p_fn_70801____15118765a2"
    global _linked_fn_resource_0_mjs_t2p_fn_70801____15118765a2, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_70801____15118765a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_70801____15118765a2 = True
    with state._heap.frame(state, (local_t2p_l9322_735cefe206_0, local_t2p_l9323_d367667964_1, local_t2p_l9324_d958ad92e6_2, local_t2p_l9325_98d00a77dd_3, local_t2p_l9326_5453479b4a_4, local_t2p_l9327_6b13289177_5, local_t2p_l9328_7a6ca016d6_6, local_t2p_l9329_e0d7827c94_7, local_t2p_l9330_cda4d99a90_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l9323_d367667964_1.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("_core")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l9331_d0abc7ef93_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l9331_d0abc7ef93_13)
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
                        value_15 = local_t2p_l9331_d0abc7ef93_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "reportEntryError"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l9332_3ebe42585f_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l9332_3ebe42585f_20)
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
                        value_22 = local_t2p_l9331_d0abc7ef93_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l9332_3ebe42585f_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l9333_21ab36bba2_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l9333_21ab36bba2_26)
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
                    value_28 = local_t2p_l9333_21ab36bba2_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l9331_d0abc7ef93_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l9332_3ebe42585f_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = local_t2p_l9327_6b13289177_5.get()
                            value_35 = _Cell(value_34)
                            value_36 = local_t2p_l9328_7a6ca016d6_6.get()
                            value_37 = _Cell(value_36)
                            value_38 = local_t2p_l9329_e0d7827c94_7.get()
                            value_39 = _Cell(value_38)
                            value_40 = local_t2p_l9330_cda4d99a90_8.get()
                            value_41 = _Cell(value_40)
                            value_42 = _Vector([value_35, value_37, value_39, value_41], 4)
                            local_t2p_l9334_28629a63b6_42 = _roots.bind(_Cell(value_42))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l9334_28629a63b6_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_29, value_31, value_33, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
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
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_49)
                return value_49
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_71793____1d29bceb0a = False
def fn_resource_0_mjs_t2p_call_71793____1d29bceb0a(state, local_t2p_l9614_753bbb1d1f_0, local_t2p_l9615_ffe7761819_1, local_t2p_l9616_09dcd09e8b_2, local_t2p_l9617_f809325e2a_3, local_t2p_l9618_48aeb9fa21_4, local_t2p_l9619_2d3ca77753_5, local_t2p_l9620_f73597e8b6_6, local_t2p_l9621_4ad2054c92_7, local_t2p_l9622_cf1e337cdf_8, local_t2p_l9623_79b62870fb_9, local_t2p_l9624_9d201b5a8d_10):
    "Generated function: fn_resource_0_mjs_t2p_call_71793____1d29bceb0a"
    global _linked_fn_resource_0_mjs_t2p_call_71793____1d29bceb0a, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_71793____1d29bceb0a:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_71793____1d29bceb0a = True
    with state._heap.frame(state, (local_t2p_l9614_753bbb1d1f_0, local_t2p_l9615_ffe7761819_1, local_t2p_l9616_09dcd09e8b_2, local_t2p_l9617_f809325e2a_3, local_t2p_l9618_48aeb9fa21_4, local_t2p_l9619_2d3ca77753_5, local_t2p_l9620_f73597e8b6_6, local_t2p_l9621_4ad2054c92_7, local_t2p_l9622_cf1e337cdf_8, local_t2p_l9623_79b62870fb_9, local_t2p_l9624_9d201b5a8d_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l9614_753bbb1d1f_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l9615_ffe7761819_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l9616_09dcd09e8b_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l9617_f809325e2a_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l9618_48aeb9fa21_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9619_2d3ca77753_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l9620_f73597e8b6_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l9621_4ad2054c92_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l9623_79b62870fb_9.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l9622_cf1e337cdf_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_method_71793____b40daeaf6a(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31)
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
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

_linked_fn_resource_0_mjs_t2p_method_72624____ca6e90d283 = False
def fn_resource_0_mjs_t2p_method_72624____ca6e90d283(state, local_t2p_l9662_79f93c8201_0, local_t2p_l9663_7548c6862e_1, local_t2p_l9664_e24008852c_2, local_t2p_l9665_c6f5081782_3, local_t2p_l9666_f0333fcb70_4, local_t2p_l9667_7406981690_5, local_t2p_l9668_81415c4a10_6, local_t2p_l9669_1f5f2171b8_7, local_t2p_l9670_075c78e0de_8, local_t2p_l9671_22b8c11383_9, local_t2p_l9672_51519d2703_10, local_t2p_l9673_a8c0cf46db_11):
    "Generated function: fn_resource_0_mjs_t2p_method_72624____ca6e90d283"
    global _linked_fn_resource_0_mjs_t2p_method_72624____ca6e90d283, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_72624____ca6e90d283:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_72624____ca6e90d283 = True
    with state._heap.frame(state, (local_t2p_l9662_79f93c8201_0, local_t2p_l9663_7548c6862e_1, local_t2p_l9664_e24008852c_2, local_t2p_l9665_c6f5081782_3, local_t2p_l9666_f0333fcb70_4, local_t2p_l9667_7406981690_5, local_t2p_l9668_81415c4a10_6, local_t2p_l9669_1f5f2171b8_7, local_t2p_l9670_075c78e0de_8, local_t2p_l9671_22b8c11383_9, local_t2p_l9672_51519d2703_10, local_t2p_l9673_a8c0cf46db_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = _Cell("record")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l9674_a6b74f4c25_15 = value_15
                _roots.scopes[-1].append(local_t2p_l9674_a6b74f4c25_15)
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
                value_17 = _Cell("key")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l9675_810da82a1d_19 = _roots.bind(_Cell(value_19))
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
                value_21 = _Cell("instance")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l9676_962fca6f0a_23 = value_23
                _roots.scopes[-1].append(local_t2p_l9676_962fca6f0a_23)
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
                value_25 = local_t2p_l9674_a6b74f4c25_15
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l9670_075c78e0de_8.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("_stores")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_28, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l9677_781eab052d_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l9677_781eab052d_30)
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
                        value_32 = local_t2p_l9677_781eab052d_30
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = "get"
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_34,))
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_33, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l9678_36e807c093_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l9678_36e807c093_37)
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
                        value_39 = local_t2p_l9677_781eab052d_30
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l9678_36e807c093_37
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_40, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l9679_e5ce4b2083_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l9679_e5ce4b2083_43)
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
                    value_45 = local_t2p_l9679_e5ce4b2083_43
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = local_t2p_l9677_781eab052d_30
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l9678_36e807c093_37
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    with _roots.heap.scope_context:
                        try:
                            value_51 = local_t2p_l9672_51519d2703_10.get()
                            value_52 = _Cell(value_51)
                            value_53 = _Vector([value_52], 1)
                            local_t2p_l9680_baa2c24bad_53 = _roots.bind(_Cell(value_53))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_55 = _roots.keep(local_t2p_l9680_baa2c24bad_53)
                        value_56 = value_55
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_46, value_48, value_50, value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = value_58
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_60)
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
                value_62 = local_t2p_l9674_a6b74f4c25_15
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                with _roots.heap.scope_context:
                    try:
                        value_66 = 0.0
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_66,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_68)
                    value_69 = value_68
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_65, value_70)
                value_72 = value_71
                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_72,))
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_74)
                if value_75:
                    _stmt_stack.append([])
                    try:
                        value_76 = _Cell("Error")
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(True)
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_76, value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        with _roots.heap.scope_context:
                            try:
                                value_80 = "store handle is not registered (entry unloaded, or the handle never went through register)"
                                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_80,))
                                value_82 = _Cell(value_81)
                                value_83 = _Vector([value_82], 1)
                                local_t2p_l9681_a9c8bde7ce_83 = _roots.bind(_Cell(value_83))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_85 = _roots.keep(local_t2p_l9681_a9c8bde7ce_83)
                            value_86 = value_85
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_79, value_87)
                        _stmt_stack[-1].append(value_88)
                        raise _Thrown("_exception_1aae260824799b", value_88, True)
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
            _stmt_stack.append([])
            try:
                value_89 = local_t2p_l9675_810da82a1d_19.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_90, value_92)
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
                value_94 = local_t2p_l9674_a6b74f4c25_15
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell("scope")
                _stmt_stack[-1].append(value_98)
                value_99 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_97, value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = "root"
                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_101,))
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_100, value_103)
                value_105 = value_104
                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_105,))
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_107)
                if value_108:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_109 = local_t2p_l9666_f0333fcb70_4.get()
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_110)
                                    _stmt_stack[-1].append(value_111)
                                    local_t2p_l9682_078fa7f0bb_111 = value_111
                                    _roots.scopes[-1].append(local_t2p_l9682_078fa7f0bb_111)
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
                                    value_113 = local_t2p_l9675_810da82a1d_19.get()
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = local_t2p_l9682_078fa7f0bb_111
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_114, value_116)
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
                                value_118 = local_t2p_l9682_078fa7f0bb_111
                                value_119 = value_118
                            value_120 = _roots.keep(value_119)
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
                        value_121 = local_t2p_l9673_a8c0cf46db_11.get()
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        with _roots.heap.scope_context:
                            try:
                                value_123 = 0.0
                                value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_123,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_125)
                            value_126 = value_125
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_122, value_127)
                        value_129 = value_128
                        value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_129,))
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_131)
                        if value_132:
                            _stmt_stack.append([])
                            try:
                                value_133 = _Cell("Error")
                                _stmt_stack[-1].append(value_133)
                                value_134 = _Cell(True)
                                _stmt_stack[-1].append(value_134)
                                value_135 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_133, value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_137 = local_t2p_l9674_a6b74f4c25_15
                                        value_138 = _Cell(value_137)
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = _Cell(value_139)
                                        _stmt_stack[-1].append(value_140)
                                        value_141 = _Cell("scope")
                                        _stmt_stack[-1].append(value_141)
                                        value_142 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_140, value_141)
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = _Cell(value_142)
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_143)
                                        value_145 = value_144 + " store resolution requires a session id"
                                        value_146 = "" + value_145
                                        value_147 = value_146
                                        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_147,))
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = _Cell(value_148)
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = _roots.keep(_Vector([value_149], 1))
                                        local_t2p_l9683_46b9e3415b_150 = _roots.bind(_Cell(value_150))
                                    value_152 = _roots.keep(local_t2p_l9683_46b9e3415b_150)
                                    value_153 = value_152
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_136, value_154)
                                _stmt_stack[-1].append(value_155)
                                raise _Thrown("_exception_1aae260824799b", value_155, True)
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_156 = local_t2p_l9673_a8c0cf46db_11.get()
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = _Cell("key")
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_157, value_158)
                                    _stmt_stack[-1].append(value_159)
                                    local_t2p_l9684_415a6ead42_159 = value_159
                                    _roots.scopes[-1].append(local_t2p_l9684_415a6ead42_159)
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
                                    value_161 = local_t2p_l9675_810da82a1d_19.get()
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = _Cell(value_161)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = local_t2p_l9684_415a6ead42_159
                                    value_164 = _Cell(value_163)
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_162, value_164)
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
                                value_166 = local_t2p_l9684_415a6ead42_159
                                value_167 = value_166
                            value_168 = _roots.keep(value_167)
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
                                value_169 = local_t2p_l9670_075c78e0de_8.get()
                                local_t2p_l9685_8542712f49_169 = value_169
                                _roots.scopes[-1].append(local_t2p_l9685_8542712f49_169)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_171 = local_t2p_l9685_8542712f49_169
                                value_172 = _Cell(value_171)
                                _stmt_stack[-1].append(value_172)
                                value_173 = "bindStoreScope"
                                value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_173,))
                                _stmt_stack[-1].append(value_174)
                                value_175 = _Cell(value_174)
                                _stmt_stack[-1].append(value_175)
                                value_176 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_172, value_175)
                                _stmt_stack[-1].append(value_176)
                                local_t2p_l9686_4d44f280d7_176 = value_176
                                _roots.scopes[-1].append(local_t2p_l9686_4d44f280d7_176)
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
                                value_178 = local_t2p_l9685_8542712f49_169
                                value_179 = _Cell(value_178)
                                _stmt_stack[-1].append(value_179)
                                value_180 = local_t2p_l9686_4d44f280d7_176
                                value_181 = _Cell(value_180)
                                _stmt_stack[-1].append(value_181)
                                value_182 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_179, value_181)
                                _stmt_stack[-1].append(value_182)
                                local_t2p_l9687_5739d23c93_182 = value_182
                                _roots.scopes[-1].append(local_t2p_l9687_5739d23c93_182)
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
                            value_184 = local_t2p_l9687_5739d23c93_182
                            value_185 = _Cell(value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = local_t2p_l9685_8542712f49_169
                            value_187 = _Cell(value_186)
                            _stmt_stack[-1].append(value_187)
                            value_188 = local_t2p_l9686_4d44f280d7_176
                            value_189 = _Cell(value_188)
                            _stmt_stack[-1].append(value_189)
                            with _roots.heap.scope_context:
                                try:
                                    value_190 = local_t2p_l9673_a8c0cf46db_11.get()
                                    value_191 = _Cell(value_190)
                                    value_192 = _Vector([value_191], 1)
                                    local_t2p_l9688_1c5dbbe921_192 = _roots.bind(_Cell(value_192))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_194 = _roots.keep(local_t2p_l9688_1c5dbbe921_192)
                                value_195 = value_194
                            value_196 = _Cell(value_195)
                            _stmt_stack[-1].append(value_196)
                            value_197 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_185, value_187, value_189, value_196)
                            _stmt_stack[-1].append(value_197)
                            value_198 = value_197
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
            _stmt_stack.append([])
            try:
                value_199 = local_t2p_l9676_962fca6f0a_23
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_201 = local_t2p_l9674_a6b74f4c25_15
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = _Cell("instances")
                        _stmt_stack[-1].append(value_205)
                        value_206 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_204, value_205)
                        _stmt_stack[-1].append(value_206)
                        local_t2p_l9689_03827097c6_206 = value_206
                        _roots.scopes[-1].append(local_t2p_l9689_03827097c6_206)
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
                        value_208 = local_t2p_l9689_03827097c6_206
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = "get"
                        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_210,))
                        _stmt_stack[-1].append(value_211)
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_209, value_212)
                        _stmt_stack[-1].append(value_213)
                        local_t2p_l9690_7721a6d5cb_213 = value_213
                        _roots.scopes[-1].append(local_t2p_l9690_7721a6d5cb_213)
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
                        value_215 = local_t2p_l9689_03827097c6_206
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = local_t2p_l9690_7721a6d5cb_213
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_216, value_218)
                        _stmt_stack[-1].append(value_219)
                        local_t2p_l9691_0b49e63d09_219 = value_219
                        _roots.scopes[-1].append(local_t2p_l9691_0b49e63d09_219)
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
                    value_221 = local_t2p_l9691_0b49e63d09_219
                    value_222 = _Cell(value_221)
                    _stmt_stack[-1].append(value_222)
                    value_223 = local_t2p_l9689_03827097c6_206
                    value_224 = _Cell(value_223)
                    _stmt_stack[-1].append(value_224)
                    value_225 = local_t2p_l9690_7721a6d5cb_213
                    value_226 = _Cell(value_225)
                    _stmt_stack[-1].append(value_226)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_227 = local_t2p_l9675_810da82a1d_19.get()
                            _stmt_stack[-1].append(value_227)
                            value_228 = _Cell(value_227)
                            _stmt_stack[-1].append(value_228)
                            value_229 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_228)
                            _stmt_stack[-1].append(value_229)
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = _roots.keep(_Vector([value_230], 1))
                            local_t2p_l9692_d5fd143175_231 = _roots.bind(_Cell(value_231))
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
                        value_233 = _roots.keep(local_t2p_l9692_d5fd143175_231)
                        value_234 = value_233
                    value_235 = _Cell(value_234)
                    _stmt_stack[-1].append(value_235)
                    value_236 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_222, value_224, value_226, value_235)
                    _stmt_stack[-1].append(value_236)
                    value_237 = value_236
                value_238 = _Cell(value_237)
                _stmt_stack[-1].append(value_238)
                value_239 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_200, value_238)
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
                value_240 = local_t2p_l9676_962fca6f0a_23
                value_241 = _Cell(value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                with _roots.heap.scope_context:
                    try:
                        value_244 = 0.0
                        value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_244,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_246)
                    value_247 = value_246
                value_248 = _Cell(value_247)
                _stmt_stack[-1].append(value_248)
                value_249 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_243, value_248)
                value_250 = value_249
                value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_250,))
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell(value_251)
                _stmt_stack[-1].append(value_252)
                value_253 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_252)
                if value_253:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_254 = local_t2p_l9674_a6b74f4c25_15
                                    value_255 = _Cell(value_254)
                                    _stmt_stack[-1].append(value_255)
                                    value_256 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_255)
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = _Cell(value_256)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = _Cell("scope")
                                    _stmt_stack[-1].append(value_258)
                                    value_259 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_257, value_258)
                                    _stmt_stack[-1].append(value_259)
                                    value_260 = _Cell(value_259)
                                    _stmt_stack[-1].append(value_260)
                                    value_261 = "root"
                                    value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_261,))
                                    _stmt_stack[-1].append(value_262)
                                    value_263 = _Cell(value_262)
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_260, value_263)
                                    value_265 = value_264
                                    value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_265,))
                                    _stmt_stack[-1].append(value_266)
                                    value_267 = _Cell(value_266)
                                    _stmt_stack[-1].append(value_267)
                                    value_268 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_267)
                                    if value_268:
                                        def value_270():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_271 = local_t2p_l9672_51519d2703_10.get()
                                                    local_t2p_l9693_351ad3ab2c_271 = value_271
                                                    _roots.scopes[-1].append(local_t2p_l9693_351ad3ab2c_271)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_273 = local_t2p_l9693_351ad3ab2c_271
                                                    value_274 = _Cell(value_273)
                                                    _stmt_stack[-1].append(value_274)
                                                    value_275 = "create"
                                                    value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_275,))
                                                    _stmt_stack[-1].append(value_276)
                                                    value_277 = _Cell(value_276)
                                                    _stmt_stack[-1].append(value_277)
                                                    value_278 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_274, value_277)
                                                    _stmt_stack[-1].append(value_278)
                                                    local_t2p_l9694_d7cd46d49f_278 = value_278
                                                    _roots.scopes[-1].append(local_t2p_l9694_d7cd46d49f_278)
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
                                                    value_280 = local_t2p_l9693_351ad3ab2c_271
                                                    value_281 = _Cell(value_280)
                                                    _stmt_stack[-1].append(value_281)
                                                    value_282 = local_t2p_l9694_d7cd46d49f_278
                                                    value_283 = _Cell(value_282)
                                                    _stmt_stack[-1].append(value_283)
                                                    value_284 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_281, value_283)
                                                    _stmt_stack[-1].append(value_284)
                                                    local_t2p_l9695_aab024753f_284 = value_284
                                                    _roots.scopes[-1].append(local_t2p_l9695_aab024753f_284)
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
                                                value_286 = local_t2p_l9695_aab024753f_284
                                                value_287 = _Cell(value_286)
                                                _stmt_stack[-1].append(value_287)
                                                value_288 = local_t2p_l9693_351ad3ab2c_271
                                                value_289 = _Cell(value_288)
                                                _stmt_stack[-1].append(value_289)
                                                value_290 = local_t2p_l9694_d7cd46d49f_278
                                                value_291 = _Cell(value_290)
                                                _stmt_stack[-1].append(value_291)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_292 = _Vector([], 0)
                                                        local_t2p_l9696_b7e6ac0d8c_292 = _roots.bind(_Cell(value_292))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_294 = _roots.keep(local_t2p_l9696_b7e6ac0d8c_292)
                                                    value_295 = value_294
                                                value_296 = _Cell(value_295)
                                                _stmt_stack[-1].append(value_296)
                                                value_297 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_287, value_289, value_291, value_296)
                                                _stmt_stack[-1].append(value_297)
                                                value_298 = value_297
                                            return value_298
                                        value_299 = _roots.keep(value_270())
                                        value_269 = value_299
                                    else:
                                        def value_300():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_301 = local_t2p_l9672_51519d2703_10.get()
                                                    local_t2p_l9697_229bc46a09_301 = value_301
                                                    _roots.scopes[-1].append(local_t2p_l9697_229bc46a09_301)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_303 = local_t2p_l9697_229bc46a09_301
                                                    value_304 = _Cell(value_303)
                                                    _stmt_stack[-1].append(value_304)
                                                    value_305 = "create"
                                                    value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_305,))
                                                    _stmt_stack[-1].append(value_306)
                                                    value_307 = _Cell(value_306)
                                                    _stmt_stack[-1].append(value_307)
                                                    value_308 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_304, value_307)
                                                    _stmt_stack[-1].append(value_308)
                                                    local_t2p_l9698_d01a0ed497_308 = value_308
                                                    _roots.scopes[-1].append(local_t2p_l9698_d01a0ed497_308)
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
                                                    value_310 = local_t2p_l9697_229bc46a09_301
                                                    value_311 = _Cell(value_310)
                                                    _stmt_stack[-1].append(value_311)
                                                    value_312 = local_t2p_l9698_d01a0ed497_308
                                                    value_313 = _Cell(value_312)
                                                    _stmt_stack[-1].append(value_313)
                                                    value_314 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_311, value_313)
                                                    _stmt_stack[-1].append(value_314)
                                                    local_t2p_l9699_8ba86a4020_314 = value_314
                                                    _roots.scopes[-1].append(local_t2p_l9699_8ba86a4020_314)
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
                                                value_316 = local_t2p_l9699_8ba86a4020_314
                                                value_317 = _Cell(value_316)
                                                _stmt_stack[-1].append(value_317)
                                                value_318 = local_t2p_l9697_229bc46a09_301
                                                value_319 = _Cell(value_318)
                                                _stmt_stack[-1].append(value_319)
                                                value_320 = local_t2p_l9698_d01a0ed497_308
                                                value_321 = _Cell(value_320)
                                                _stmt_stack[-1].append(value_321)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_322 = local_t2p_l9675_810da82a1d_19.get()
                                                        _stmt_stack[-1].append(value_322)
                                                        value_323 = _Cell(value_322)
                                                        _stmt_stack[-1].append(value_323)
                                                        value_324 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_323)
                                                        _stmt_stack[-1].append(value_324)
                                                        value_325 = _Cell(value_324)
                                                        _stmt_stack[-1].append(value_325)
                                                        value_326 = _roots.keep(_Vector([value_325], 1))
                                                        local_t2p_l9700_988d5850b9_326 = _roots.bind(_Cell(value_326))
                                                    value_328 = _roots.keep(local_t2p_l9700_988d5850b9_326)
                                                    value_329 = value_328
                                                value_330 = _Cell(value_329)
                                                _stmt_stack[-1].append(value_330)
                                                value_331 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_317, value_319, value_321, value_330)
                                                _stmt_stack[-1].append(value_331)
                                                value_332 = value_331
                                            return value_332
                                        value_333 = _roots.keep(value_300())
                                        value_269 = value_333
                                    local_t2p_l9701_7a8a13fd93_333 = value_269
                                    _roots.scopes[-1].append(local_t2p_l9701_7a8a13fd93_333)
                                _stmt_stack.append([])
                                try:
                                    value_335 = local_t2p_l9676_962fca6f0a_23
                                    value_336 = _Cell(value_335)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = local_t2p_l9701_7a8a13fd93_333
                                    value_338 = _Cell(value_337)
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_336, value_338)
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
                                value_340 = local_t2p_l9701_7a8a13fd93_333
                                value_341 = value_340
                            value_342 = _roots.keep(value_341)
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_343 = local_t2p_l9674_a6b74f4c25_15
                                value_344 = _Cell(value_343)
                                _stmt_stack[-1].append(value_344)
                                value_345 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_344)
                                _stmt_stack[-1].append(value_345)
                                value_346 = _Cell(value_345)
                                _stmt_stack[-1].append(value_346)
                                value_347 = _Cell("instances")
                                _stmt_stack[-1].append(value_347)
                                value_348 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_346, value_347)
                                _stmt_stack[-1].append(value_348)
                                local_t2p_l9702_1da37b5e07_348 = value_348
                                _roots.scopes[-1].append(local_t2p_l9702_1da37b5e07_348)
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
                                value_350 = local_t2p_l9702_1da37b5e07_348
                                value_351 = _Cell(value_350)
                                _stmt_stack[-1].append(value_351)
                                value_352 = "set"
                                value_353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_352,))
                                _stmt_stack[-1].append(value_353)
                                value_354 = _Cell(value_353)
                                _stmt_stack[-1].append(value_354)
                                value_355 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_351, value_354)
                                _stmt_stack[-1].append(value_355)
                                local_t2p_l9703_d251da7b5e_355 = value_355
                                _roots.scopes[-1].append(local_t2p_l9703_d251da7b5e_355)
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
                                value_357 = local_t2p_l9702_1da37b5e07_348
                                value_358 = _Cell(value_357)
                                _stmt_stack[-1].append(value_358)
                                value_359 = local_t2p_l9703_d251da7b5e_355
                                value_360 = _Cell(value_359)
                                _stmt_stack[-1].append(value_360)
                                value_361 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_358, value_360)
                                _stmt_stack[-1].append(value_361)
                                local_t2p_l9704_62687e6d43_361 = value_361
                                _roots.scopes[-1].append(local_t2p_l9704_62687e6d43_361)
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
                            value_363 = local_t2p_l9704_62687e6d43_361
                            value_364 = _Cell(value_363)
                            _stmt_stack[-1].append(value_364)
                            value_365 = local_t2p_l9702_1da37b5e07_348
                            value_366 = _Cell(value_365)
                            _stmt_stack[-1].append(value_366)
                            value_367 = local_t2p_l9703_d251da7b5e_355
                            value_368 = _Cell(value_367)
                            _stmt_stack[-1].append(value_368)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_369 = local_t2p_l9675_810da82a1d_19.get()
                                    _stmt_stack[-1].append(value_369)
                                    value_370 = _Cell(value_369)
                                    _stmt_stack[-1].append(value_370)
                                    value_371 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_370)
                                    _stmt_stack[-1].append(value_371)
                                    value_372 = _Cell(value_371)
                                    _stmt_stack[-1].append(value_372)
                                    value_373 = local_t2p_l9676_962fca6f0a_23
                                    value_374 = _Cell(value_373)
                                    _stmt_stack[-1].append(value_374)
                                    value_375 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_374)
                                    _stmt_stack[-1].append(value_375)
                                    value_376 = _Cell(value_375)
                                    _stmt_stack[-1].append(value_376)
                                    value_377 = _roots.keep(_Vector([value_372, value_376], 2))
                                    local_t2p_l9705_f6e4c01756_377 = _roots.bind(_Cell(value_377))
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
                                value_379 = _roots.keep(local_t2p_l9705_f6e4c01756_377)
                                value_380 = value_379
                            value_381 = _Cell(value_380)
                            _stmt_stack[-1].append(value_381)
                            value_382 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_364, value_366, value_368, value_381)
                            _stmt_stack[-1].append(value_382)
                            value_383 = value_382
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
            _stmt_stack.append([])
            try:
                value_384 = local_t2p_l9676_962fca6f0a_23
                value_385 = _Cell(value_384)
                _stmt_stack[-1].append(value_385)
                value_386 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_385)
                _stmt_stack[-1].append(value_386)
                raise _Return(value_386)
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
                value_387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_387)
                raise _Return(value_387)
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

_linked_fn_resource_0_mjs_t2p_method_73217____b78a866d40 = False
def fn_resource_0_mjs_t2p_method_73217____b78a866d40(state, local_t2p_l9717_d072180e87_0, local_t2p_l9718_e189d08fd9_1, local_t2p_l9719_49cc60a26a_2, local_t2p_l9720_56f23eb6d1_3, local_t2p_l9721_3536af5863_4, local_t2p_l9722_7fc1bc3de0_5, local_t2p_l9723_4d0cbfbeab_6, local_t2p_l9724_f2eb4bfcc8_7, local_t2p_l9725_ef2ce5b6b1_8, local_t2p_l9726_08bf2b26a9_9, local_t2p_l9727_b953ab9487_10, local_t2p_l9728_827aaf292b_11, local_t2p_l9729_acd3e2fc73_12):
    "Generated function: fn_resource_0_mjs_t2p_method_73217____b78a866d40"
    global _linked_fn_resource_0_mjs_t2p_method_73217____b78a866d40, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_73217____b78a866d40:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_73217____b78a866d40 = True
    with state._heap.frame(state, (local_t2p_l9717_d072180e87_0, local_t2p_l9718_e189d08fd9_1, local_t2p_l9719_49cc60a26a_2, local_t2p_l9720_56f23eb6d1_3, local_t2p_l9721_3536af5863_4, local_t2p_l9722_7fc1bc3de0_5, local_t2p_l9723_4d0cbfbeab_6, local_t2p_l9724_f2eb4bfcc8_7, local_t2p_l9725_ef2ce5b6b1_8, local_t2p_l9726_08bf2b26a9_9, local_t2p_l9727_b953ab9487_10, local_t2p_l9728_827aaf292b_11, local_t2p_l9729_acd3e2fc73_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = _Cell("declaration")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l9730_23c1671c54_16 = value_16
                _roots.scopes[-1].append(local_t2p_l9730_23c1671c54_16)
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
                value_18 = _Cell("axis")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l9731_f5599e465b_20 = value_20
                _roots.scopes[-1].append(local_t2p_l9731_f5599e465b_20)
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
                value_22 = _Cell("scopeKey")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l9732_9997e04384_24 = value_24
                _roots.scopes[-1].append(local_t2p_l9732_9997e04384_24)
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
                value_26 = _Cell("record")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(True)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l9733_71af90a1df_28 = value_28
                _roots.scopes[-1].append(local_t2p_l9733_71af90a1df_28)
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
                value_30 = _Cell("existing")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(False)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l9734_20abaf145d_32 = value_32
                _roots.scopes[-1].append(local_t2p_l9734_20abaf145d_32)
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
                value_34 = _Cell("instance")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(False)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l9735_17c59889e0_36 = value_36
                _roots.scopes[-1].append(local_t2p_l9735_17c59889e0_36)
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
                        value_38 = local_t2p_l9725_ef2ce5b6b1_8.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("_core")
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        local_t2p_l9736_95a212f01a_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l9736_95a212f01a_41)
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
                        value_43 = local_t2p_l9736_95a212f01a_41
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = "isFactoryLive"
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_45,))
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_44, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l9737_4abce5e651_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l9737_4abce5e651_48)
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
                        value_50 = local_t2p_l9736_95a212f01a_41
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l9737_4abce5e651_48
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_51, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l9738_8be0b7b034_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l9738_8be0b7b034_54)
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
                    value_56 = local_t2p_l9738_8be0b7b034_54
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = local_t2p_l9736_95a212f01a_41
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = local_t2p_l9737_4abce5e651_48
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    with _roots.heap.scope_context:
                        try:
                            value_62 = local_t2p_l9727_b953ab9487_10.get()
                            value_63 = _Cell(value_62)
                            value_64 = _Vector([value_63], 1)
                            local_t2p_l9739_dace57e27e_64 = _roots.bind(_Cell(value_64))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_66 = _roots.keep(local_t2p_l9739_dace57e27e_64)
                        value_67 = value_66
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_57, value_59, value_61, value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = value_69
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_71)
                value_73 = not (value_72)
                value_74 = value_73
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_74,))
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_76)
                if value_77:
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l9718_e189d08fd9_1.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell("StaleAuthorizationError")
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_81, value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_85 = local_t2p_l9727_b953ab9487_10.get()
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = _Cell("name")
                                _stmt_stack[-1].append(value_87)
                                value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_86, value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_89)
                                value_91 = value_90 + "\" is not registered"
                                value_92 = "slot factory \"" + value_91
                                value_93 = value_92
                                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_93,))
                                _stmt_stack[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = _roots.keep(_Vector([value_95], 1))
                                local_t2p_l9740_a895ada979_96 = _roots.bind(_Cell(value_96))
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
                            value_98 = _roots.keep(local_t2p_l9740_a895ada979_96)
                            value_99 = value_98
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_84, value_100)
                        _stmt_stack[-1].append(value_101)
                        raise _Thrown("_exception_1aae260824799b", value_101, True)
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
            _stmt_stack.append([])
            try:
                value_102 = local_t2p_l9730_23c1671c54_16
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = local_t2p_l9727_b953ab9487_10.get()
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell("store")
                _stmt_stack[-1].append(value_106)
                value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_105, value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_103, value_108)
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
                value_110 = local_t2p_l9730_23c1671c54_16
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                with _roots.heap.scope_context:
                    try:
                        value_114 = 0.0
                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_114,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_116)
                    value_117 = value_116
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_113, value_118)
                value_120 = value_119
                value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_120,))
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_122)
                if value_123:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_124 = 0.0
                                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_124,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_126)
                            value_127 = value_126
                        raise _Return(value_127)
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
            _stmt_stack.append([])
            try:
                value_128 = local_t2p_l9730_23c1671c54_16
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsTypeof_129009____7c55b82138(state, value_131)
                value_133 = value_132
                value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_133,))
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = "function"
                value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_136,))
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_135, value_138)
                value_140 = not (value_139)
                value_141 = value_140
                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_141,))
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_143)
                if value_144:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_145 = local_t2p_l9725_ef2ce5b6b1_8.get()
                                local_t2p_l9741_db6846ac31_145 = value_145
                                _roots.scopes[-1].append(local_t2p_l9741_db6846ac31_145)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_147 = local_t2p_l9741_db6846ac31_145
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = "resolveStore"
                                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_149,))
                                _stmt_stack[-1].append(value_150)
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_148, value_151)
                                _stmt_stack[-1].append(value_152)
                                local_t2p_l9742_57c01e29e9_152 = value_152
                                _roots.scopes[-1].append(local_t2p_l9742_57c01e29e9_152)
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
                                value_154 = local_t2p_l9741_db6846ac31_145
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = local_t2p_l9742_57c01e29e9_152
                                value_157 = _Cell(value_156)
                                _stmt_stack[-1].append(value_157)
                                value_158 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_155, value_157)
                                _stmt_stack[-1].append(value_158)
                                local_t2p_l9743_260b7d964f_158 = value_158
                                _roots.scopes[-1].append(local_t2p_l9743_260b7d964f_158)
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
                            value_160 = local_t2p_l9743_260b7d964f_158
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = local_t2p_l9741_db6846ac31_145
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = local_t2p_l9742_57c01e29e9_152
                            value_165 = _Cell(value_164)
                            _stmt_stack[-1].append(value_165)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_166 = local_t2p_l9730_23c1671c54_16
                                    value_167 = _Cell(value_166)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_167)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = _Cell(value_168)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = local_t2p_l9728_827aaf292b_11.get()
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = _Cell(value_170)
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _roots.keep(_Vector([value_169, value_171], 2))
                                    local_t2p_l9744_f80982f2d5_172 = _roots.bind(_Cell(value_172))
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
                                value_174 = _roots.keep(local_t2p_l9744_f80982f2d5_172)
                                value_175 = value_174
                            value_176 = _Cell(value_175)
                            _stmt_stack[-1].append(value_176)
                            value_177 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_161, value_163, value_165, value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = value_177
                        raise _Return(value_178)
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
            _stmt_stack.append([])
            try:
                value_179 = local_t2p_l9731_f5599e465b_20
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_181 = local_t2p_l9725_ef2ce5b6b1_8.get()
                        _stmt_stack[-1].append(value_181)
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell("_factoryStores")
                        _stmt_stack[-1].append(value_183)
                        value_184 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_182, value_183)
                        _stmt_stack[-1].append(value_184)
                        local_t2p_l9745_7c50ace3a6_184 = value_184
                        _roots.scopes[-1].append(local_t2p_l9745_7c50ace3a6_184)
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
                        value_186 = local_t2p_l9745_7c50ace3a6_184
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = "get"
                        value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_188,))
                        _stmt_stack[-1].append(value_189)
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_187, value_190)
                        _stmt_stack[-1].append(value_191)
                        local_t2p_l9746_e7eaa7a05d_191 = value_191
                        _roots.scopes[-1].append(local_t2p_l9746_e7eaa7a05d_191)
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
                        value_193 = local_t2p_l9745_7c50ace3a6_184
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = local_t2p_l9746_e7eaa7a05d_191
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_194, value_196)
                        _stmt_stack[-1].append(value_197)
                        local_t2p_l9747_103827251b_197 = value_197
                        _roots.scopes[-1].append(local_t2p_l9747_103827251b_197)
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
                    value_199 = local_t2p_l9747_103827251b_197
                    value_200 = _Cell(value_199)
                    _stmt_stack[-1].append(value_200)
                    value_201 = local_t2p_l9745_7c50ace3a6_184
                    value_202 = _Cell(value_201)
                    _stmt_stack[-1].append(value_202)
                    value_203 = local_t2p_l9746_e7eaa7a05d_191
                    value_204 = _Cell(value_203)
                    _stmt_stack[-1].append(value_204)
                    with _roots.heap.scope_context:
                        try:
                            value_205 = local_t2p_l9727_b953ab9487_10.get()
                            value_206 = _Cell(value_205)
                            value_207 = _Vector([value_206], 1)
                            local_t2p_l9748_fe5f4db511_207 = _roots.bind(_Cell(value_207))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_209 = _roots.keep(local_t2p_l9748_fe5f4db511_207)
                        value_210 = value_209
                    value_211 = _Cell(value_210)
                    _stmt_stack[-1].append(value_211)
                    value_212 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_200, value_202, value_204, value_211)
                    _stmt_stack[-1].append(value_212)
                    value_213 = value_212
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_180, value_214)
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
                value_216 = local_t2p_l9732_9997e04384_24
                value_217 = _Cell(value_216)
                _stmt_stack[-1].append(value_217)
                value_218 = local_t2p_l9727_b953ab9487_10.get()
                _stmt_stack[-1].append(value_218)
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = _Cell("scope")
                _stmt_stack[-1].append(value_220)
                value_221 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_219, value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = "root"
                value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_223,))
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_222, value_225)
                value_227 = value_226
                value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_227,))
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_229)
                if value_230:
                    value_232 = local_t2p_l9721_3536af5863_4.get()
                    _stmt_stack[-1].append(value_232)
                    value_233 = _Cell(value_232)
                    _stmt_stack[-1].append(value_233)
                    value_234 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_233)
                    _stmt_stack[-1].append(value_234)
                    value_231 = value_234
                else:
                    value_235 = local_t2p_l9724_f2eb4bfcc8_7.get()
                    _stmt_stack[-1].append(value_235)
                    value_236 = _Cell(value_235)
                    _stmt_stack[-1].append(value_236)
                    value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236)
                    _stmt_stack[-1].append(value_237)
                    value_238 = _Cell(value_237)
                    _stmt_stack[-1].append(value_238)
                    value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_239)
                    value_240 = _Cell(value_239)
                    _stmt_stack[-1].append(value_240)
                    with _roots.heap.scope_context:
                        try:
                            value_241 = local_t2p_l9727_b953ab9487_10.get()
                            value_242 = _Cell(value_241)
                            value_243 = local_t2p_l9728_827aaf292b_11.get()
                            value_244 = _Cell(value_243)
                            value_245 = _Vector([value_242, value_244], 2)
                            local_t2p_l9749_a4987a6bda_245 = _roots.bind(_Cell(value_245))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_247 = _roots.keep(local_t2p_l9749_a4987a6bda_245)
                        value_248 = value_247
                    value_249 = _Cell(value_248)
                    _stmt_stack[-1].append(value_249)
                    value_250 = _Cell("requireScopeKey")
                    _stmt_stack[-1].append(value_250)
                    value_251 = _Cell(True)
                    _stmt_stack[-1].append(value_251)
                    value_252 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_238, value_240, value_249, value_250, value_251)
                    _stmt_stack[-1].append(value_252)
                    value_231 = value_252
                value_253 = _Cell(value_231)
                _stmt_stack[-1].append(value_253)
                value_254 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_217, value_253)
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
                        value_255 = local_t2p_l9728_827aaf292b_11.get()
                        _stmt_stack[-1].append(value_255)
                        value_256 = _Cell(value_255)
                        _stmt_stack[-1].append(value_256)
                        with _roots.heap.scope_context:
                            try:
                                value_257 = 0.0
                                value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_257,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_259)
                            value_260 = value_259
                        value_261 = _Cell(value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_256, value_261)
                        value_263 = not (value_262)
                        value_264 = value_263
                        value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_264,))
                        _stmt_stack[-1].append(value_265)
                        local_t2p_l9750_00188bf2c8_265 = value_265
                        _roots.scopes[-1].append(local_t2p_l9750_00188bf2c8_265)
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
                    value_267 = local_t2p_l9750_00188bf2c8_265
                    value_268 = _Cell(value_267)
                    _stmt_stack[-1].append(value_268)
                    value_269 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_268)
                    if value_269:
                        value_271 = local_t2p_l9727_b953ab9487_10.get()
                        _stmt_stack[-1].append(value_271)
                        value_272 = _Cell(value_271)
                        _stmt_stack[-1].append(value_272)
                        value_273 = _Cell("scope")
                        _stmt_stack[-1].append(value_273)
                        value_274 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_272, value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        value_276 = "root"
                        value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_276,))
                        _stmt_stack[-1].append(value_277)
                        value_278 = _Cell(value_277)
                        _stmt_stack[-1].append(value_278)
                        value_279 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_275, value_278)
                        value_280 = not (value_279)
                        value_281 = value_280
                        value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_281,))
                        _stmt_stack[-1].append(value_282)
                        value_270 = value_282
                    else:
                        value_283 = local_t2p_l9750_00188bf2c8_265
                        value_270 = value_283
                    value_284 = _roots.keep(value_270)
                value_285 = _Cell(value_284)
                _stmt_stack[-1].append(value_285)
                value_286 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_285)
                if value_286:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_287 = local_t2p_l9725_ef2ce5b6b1_8.get()
                                local_t2p_l9751_5ae3392702_287 = value_287
                                _roots.scopes[-1].append(local_t2p_l9751_5ae3392702_287)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_289 = local_t2p_l9751_5ae3392702_287
                                value_290 = _Cell(value_289)
                                _stmt_stack[-1].append(value_290)
                                value_291 = "bindStoreScope"
                                value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_291,))
                                _stmt_stack[-1].append(value_292)
                                value_293 = _Cell(value_292)
                                _stmt_stack[-1].append(value_293)
                                value_294 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_290, value_293)
                                _stmt_stack[-1].append(value_294)
                                local_t2p_l9752_bf661d5525_294 = value_294
                                _roots.scopes[-1].append(local_t2p_l9752_bf661d5525_294)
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
                                value_296 = local_t2p_l9751_5ae3392702_287
                                value_297 = _Cell(value_296)
                                _stmt_stack[-1].append(value_297)
                                value_298 = local_t2p_l9752_bf661d5525_294
                                value_299 = _Cell(value_298)
                                _stmt_stack[-1].append(value_299)
                                value_300 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_297, value_299)
                                _stmt_stack[-1].append(value_300)
                                local_t2p_l9753_a594321d88_300 = value_300
                                _roots.scopes[-1].append(local_t2p_l9753_a594321d88_300)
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
                            value_302 = local_t2p_l9753_a594321d88_300
                            value_303 = _Cell(value_302)
                            _stmt_stack[-1].append(value_303)
                            value_304 = local_t2p_l9751_5ae3392702_287
                            value_305 = _Cell(value_304)
                            _stmt_stack[-1].append(value_305)
                            value_306 = local_t2p_l9752_bf661d5525_294
                            value_307 = _Cell(value_306)
                            _stmt_stack[-1].append(value_307)
                            with _roots.heap.scope_context:
                                try:
                                    value_308 = local_t2p_l9728_827aaf292b_11.get()
                                    value_309 = _Cell(value_308)
                                    value_310 = _Vector([value_309], 1)
                                    local_t2p_l9754_03fd90a20b_310 = _roots.bind(_Cell(value_310))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_312 = _roots.keep(local_t2p_l9754_03fd90a20b_310)
                                value_313 = value_312
                            value_314 = _Cell(value_313)
                            _stmt_stack[-1].append(value_314)
                            value_315 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_303, value_305, value_307, value_314)
                            _stmt_stack[-1].append(value_315)
                            value_316 = value_315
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
            _stmt_stack.append([])
            try:
                value_317 = local_t2p_l9733_71af90a1df_28
                value_318 = _Cell(value_317)
                _stmt_stack[-1].append(value_318)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_319 = local_t2p_l9731_f5599e465b_20
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        value_321 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_320)
                        _stmt_stack[-1].append(value_321)
                        value_322 = _Cell(value_321)
                        _stmt_stack[-1].append(value_322)
                        value_323 = _Cell("occurrences")
                        _stmt_stack[-1].append(value_323)
                        value_324 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_322, value_323)
                        _stmt_stack[-1].append(value_324)
                        local_t2p_l9755_0085091bf3_324 = value_324
                        _roots.scopes[-1].append(local_t2p_l9755_0085091bf3_324)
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
                        value_326 = local_t2p_l9755_0085091bf3_324
                        value_327 = _Cell(value_326)
                        _stmt_stack[-1].append(value_327)
                        value_328 = "get"
                        value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_328,))
                        _stmt_stack[-1].append(value_329)
                        value_330 = _Cell(value_329)
                        _stmt_stack[-1].append(value_330)
                        value_331 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_327, value_330)
                        _stmt_stack[-1].append(value_331)
                        local_t2p_l9756_ff7bb24b63_331 = value_331
                        _roots.scopes[-1].append(local_t2p_l9756_ff7bb24b63_331)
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
                        value_333 = local_t2p_l9755_0085091bf3_324
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = local_t2p_l9756_ff7bb24b63_331
                        value_336 = _Cell(value_335)
                        _stmt_stack[-1].append(value_336)
                        value_337 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_334, value_336)
                        _stmt_stack[-1].append(value_337)
                        local_t2p_l9757_d242948c32_337 = value_337
                        _roots.scopes[-1].append(local_t2p_l9757_d242948c32_337)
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
                    value_339 = local_t2p_l9757_d242948c32_337
                    value_340 = _Cell(value_339)
                    _stmt_stack[-1].append(value_340)
                    value_341 = local_t2p_l9755_0085091bf3_324
                    value_342 = _Cell(value_341)
                    _stmt_stack[-1].append(value_342)
                    value_343 = local_t2p_l9756_ff7bb24b63_331
                    value_344 = _Cell(value_343)
                    _stmt_stack[-1].append(value_344)
                    with _roots.heap.scope_context:
                        try:
                            value_345 = local_t2p_l9729_acd3e2fc73_12.get()
                            value_346 = _Cell(value_345)
                            value_347 = _Vector([value_346], 1)
                            local_t2p_l9758_5513250c55_347 = _roots.bind(_Cell(value_347))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_349 = _roots.keep(local_t2p_l9758_5513250c55_347)
                        value_350 = value_349
                    value_351 = _Cell(value_350)
                    _stmt_stack[-1].append(value_351)
                    value_352 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_340, value_342, value_344, value_351)
                    _stmt_stack[-1].append(value_352)
                    value_353 = value_352
                value_354 = _Cell(value_353)
                _stmt_stack[-1].append(value_354)
                value_355 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_318, value_354)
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
                value_356 = local_t2p_l9733_71af90a1df_28
                value_357 = _Cell(value_356)
                _stmt_stack[-1].append(value_357)
                value_358 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_357)
                _stmt_stack[-1].append(value_358)
                value_359 = _Cell(value_358)
                _stmt_stack[-1].append(value_359)
                with _roots.heap.scope_context:
                    try:
                        value_360 = 0.0
                        value_361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_360,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_362 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_362)
                    value_363 = value_362
                value_364 = _Cell(value_363)
                _stmt_stack[-1].append(value_364)
                value_365 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_359, value_364)
                value_366 = value_365
                value_367 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_366,))
                _stmt_stack[-1].append(value_367)
                value_368 = _Cell(value_367)
                _stmt_stack[-1].append(value_368)
                value_369 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_368)
                if value_369:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_370 = _Cell("handle")
                            _stmt_stack[-1].append(value_370)
                            value_371 = _Cell(False)
                            _stmt_stack[-1].append(value_371)
                            value_372 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_370, value_371)
                            _stmt_stack[-1].append(value_372)
                            local_t2p_l9759_ac07cf291e_372 = _roots.bind(_Cell(value_372))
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
                            value_374 = local_t2p_l9759_ac07cf291e_372.get()
                            _stmt_stack[-1].append(value_374)
                            value_375 = _Cell(value_374)
                            _stmt_stack[-1].append(value_375)
                            value_376 = local_t2p_l9730_23c1671c54_16
                            value_377 = _Cell(value_376)
                            _stmt_stack[-1].append(value_377)
                            value_378 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_377)
                            _stmt_stack[-1].append(value_378)
                            value_379 = _Cell(value_378)
                            _stmt_stack[-1].append(value_379)
                            value_380 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_380)
                            value_381 = _Cell(value_380)
                            _stmt_stack[-1].append(value_381)
                            with _roots.heap.scope_context:
                                try:
                                    value_382 = _Vector([], 0)
                                    local_t2p_l9760_a6f4ea1704_382 = _roots.bind(_Cell(value_382))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_384 = _roots.keep(local_t2p_l9760_a6f4ea1704_382)
                                value_385 = value_384
                            value_386 = _Cell(value_385)
                            _stmt_stack[-1].append(value_386)
                            value_387 = _Cell("declaration")
                            _stmt_stack[-1].append(value_387)
                            value_388 = _Cell(True)
                            _stmt_stack[-1].append(value_388)
                            value_389 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_379, value_381, value_386, value_387, value_388)
                            _stmt_stack[-1].append(value_389)
                            value_390 = _Cell(value_389)
                            _stmt_stack[-1].append(value_390)
                            value_391 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_375, value_390)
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
                            value_392 = local_t2p_l9759_ac07cf291e_372.get()
                            _stmt_stack[-1].append(value_392)
                            value_393 = _Cell(value_392)
                            _stmt_stack[-1].append(value_393)
                            value_394 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_393)
                            _stmt_stack[-1].append(value_394)
                            value_395 = _Cell(value_394)
                            _stmt_stack[-1].append(value_395)
                            value_396 = _Cell("spec")
                            _stmt_stack[-1].append(value_396)
                            value_397 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_395, value_396)
                            _stmt_stack[-1].append(value_397)
                            value_398 = _Cell(value_397)
                            _stmt_stack[-1].append(value_398)
                            value_399 = _Cell("persist")
                            _stmt_stack[-1].append(value_399)
                            value_400 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_398, value_399)
                            _stmt_stack[-1].append(value_400)
                            value_401 = _Cell(value_400)
                            _stmt_stack[-1].append(value_401)
                            with _roots.heap.scope_context:
                                try:
                                    value_402 = 0.0
                                    value_403 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_402,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_404 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_404)
                                value_405 = value_404
                            value_406 = _Cell(value_405)
                            _stmt_stack[-1].append(value_406)
                            value_407 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_401, value_406)
                            value_408 = not (value_407)
                            value_409 = value_408
                            value_410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_409,))
                            _stmt_stack[-1].append(value_410)
                            value_411 = _Cell(value_410)
                            _stmt_stack[-1].append(value_411)
                            value_412 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_411)
                            if value_412:
                                _stmt_stack.append([])
                                try:
                                    value_413 = local_t2p_l9720_56f23eb6d1_3.get()
                                    _stmt_stack[-1].append(value_413)
                                    value_414 = _Cell(value_413)
                                    _stmt_stack[-1].append(value_414)
                                    value_415 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_414)
                                    _stmt_stack[-1].append(value_415)
                                    value_416 = _Cell(value_415)
                                    _stmt_stack[-1].append(value_416)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_417 = local_t2p_l9727_b953ab9487_10.get()
                                            _stmt_stack[-1].append(value_417)
                                            value_418 = _Cell(value_417)
                                            _stmt_stack[-1].append(value_418)
                                            value_419 = _Cell("name")
                                            _stmt_stack[-1].append(value_419)
                                            value_420 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_418, value_419)
                                            _stmt_stack[-1].append(value_420)
                                            value_421 = _Cell(value_420)
                                            _stmt_stack[-1].append(value_421)
                                            value_422 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_421)
                                            value_423 = value_422 + "\" cannot declare persistence"
                                            value_424 = "exclusive store for factory \"" + value_423
                                            value_425 = value_424
                                            value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_425,))
                                            _stmt_stack[-1].append(value_426)
                                            value_427 = _Cell(value_426)
                                            _stmt_stack[-1].append(value_427)
                                            value_428 = _roots.keep(_Vector([value_427], 1))
                                            local_t2p_l9761_27eb053c94_428 = _roots.bind(_Cell(value_428))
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
                                        value_430 = _roots.keep(local_t2p_l9761_27eb053c94_428)
                                        value_431 = value_430
                                    value_432 = _Cell(value_431)
                                    _stmt_stack[-1].append(value_432)
                                    value_433 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_416, value_432)
                                    _stmt_stack[-1].append(value_433)
                                    raise _Thrown("_exception_1aae260824799b", value_433, True)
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
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_434():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_435 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                                    _stmt_stack[-1].append(value_435)
                                                    local_t2p_l9762_e203e9af05_435 = value_435
                                                    _roots.scopes[-1].append(local_t2p_l9762_e203e9af05_435)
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
                                                    value_437 = local_t2p_l9762_e203e9af05_435
                                                    value_438 = _Cell(value_437)
                                                    _stmt_stack[-1].append(value_438)
                                                    value_439 = _Cell("handle")
                                                    _stmt_stack[-1].append(value_439)
                                                    value_440 = local_t2p_l9759_ac07cf291e_372.get()
                                                    _stmt_stack[-1].append(value_440)
                                                    value_441 = _Cell(value_440)
                                                    _stmt_stack[-1].append(value_441)
                                                    value_442 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_441)
                                                    _stmt_stack[-1].append(value_442)
                                                    value_443 = _Cell(value_442)
                                                    _stmt_stack[-1].append(value_443)
                                                    value_444 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_438, value_439, value_443)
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
                                                    value_445 = local_t2p_l9762_e203e9af05_435
                                                    value_446 = _Cell(value_445)
                                                    _stmt_stack[-1].append(value_446)
                                                    value_447 = _Cell("instances")
                                                    _stmt_stack[-1].append(value_447)
                                                    value_448 = _Cell("Map")
                                                    _stmt_stack[-1].append(value_448)
                                                    value_449 = _Cell(True)
                                                    _stmt_stack[-1].append(value_449)
                                                    value_450 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_448, value_449)
                                                    _stmt_stack[-1].append(value_450)
                                                    value_451 = _Cell(value_450)
                                                    _stmt_stack[-1].append(value_451)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_452 = _Vector([], 0)
                                                            local_t2p_l9763_da2f1b2650_452 = _roots.bind(_Cell(value_452))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_454 = _roots.keep(local_t2p_l9763_da2f1b2650_452)
                                                        value_455 = value_454
                                                    value_456 = _Cell(value_455)
                                                    _stmt_stack[-1].append(value_456)
                                                    value_457 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_451, value_456)
                                                    _stmt_stack[-1].append(value_457)
                                                    value_458 = _Cell(value_457)
                                                    _stmt_stack[-1].append(value_458)
                                                    value_459 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_446, value_447, value_458)
                                                _stmt_stack.append([])
                                                try:
                                                    value_460 = local_t2p_l9762_e203e9af05_435
                                                    value_461 = _Cell(value_460)
                                                    _stmt_stack[-1].append(value_461)
                                                    value_462 = _Cell("retainers")
                                                    _stmt_stack[-1].append(value_462)
                                                    value_463 = 0.0
                                                    value_464 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_463,))
                                                    _stmt_stack[-1].append(value_464)
                                                    value_465 = _Cell(value_464)
                                                    _stmt_stack[-1].append(value_465)
                                                    value_466 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_461, value_462, value_465)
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
                                                value_467 = local_t2p_l9762_e203e9af05_435
                                                value_468 = value_467
                                            return value_468
                                        value_469 = _roots.keep(value_434())
                                        local_t2p_l9764_447089409e_469 = value_469
                                        _roots.scopes[-1].append(local_t2p_l9764_447089409e_469)
                                    _stmt_stack.append([])
                                    try:
                                        value_471 = local_t2p_l9733_71af90a1df_28
                                        value_472 = _Cell(value_471)
                                        _stmt_stack[-1].append(value_472)
                                        value_473 = local_t2p_l9764_447089409e_469
                                        value_474 = _Cell(value_473)
                                        _stmt_stack[-1].append(value_474)
                                        value_475 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_472, value_474)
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
                                    value_476 = local_t2p_l9764_447089409e_469
                                    value_477 = value_476
                                value_478 = _roots.keep(value_477)
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_479 = local_t2p_l9731_f5599e465b_20
                                    value_480 = _Cell(value_479)
                                    _stmt_stack[-1].append(value_480)
                                    value_481 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_480)
                                    _stmt_stack[-1].append(value_481)
                                    value_482 = _Cell(value_481)
                                    _stmt_stack[-1].append(value_482)
                                    value_483 = _Cell("occurrences")
                                    _stmt_stack[-1].append(value_483)
                                    value_484 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_482, value_483)
                                    _stmt_stack[-1].append(value_484)
                                    local_t2p_l9765_25bb84e65b_484 = value_484
                                    _roots.scopes[-1].append(local_t2p_l9765_25bb84e65b_484)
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
                                    value_486 = local_t2p_l9765_25bb84e65b_484
                                    value_487 = _Cell(value_486)
                                    _stmt_stack[-1].append(value_487)
                                    value_488 = "set"
                                    value_489 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_488,))
                                    _stmt_stack[-1].append(value_489)
                                    value_490 = _Cell(value_489)
                                    _stmt_stack[-1].append(value_490)
                                    value_491 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_487, value_490)
                                    _stmt_stack[-1].append(value_491)
                                    local_t2p_l9766_f189a9320f_491 = value_491
                                    _roots.scopes[-1].append(local_t2p_l9766_f189a9320f_491)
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
                                    value_493 = local_t2p_l9765_25bb84e65b_484
                                    value_494 = _Cell(value_493)
                                    _stmt_stack[-1].append(value_494)
                                    value_495 = local_t2p_l9766_f189a9320f_491
                                    value_496 = _Cell(value_495)
                                    _stmt_stack[-1].append(value_496)
                                    value_497 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_494, value_496)
                                    _stmt_stack[-1].append(value_497)
                                    local_t2p_l9767_67eb9e8139_497 = value_497
                                    _roots.scopes[-1].append(local_t2p_l9767_67eb9e8139_497)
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
                                value_499 = local_t2p_l9767_67eb9e8139_497
                                value_500 = _Cell(value_499)
                                _stmt_stack[-1].append(value_500)
                                value_501 = local_t2p_l9765_25bb84e65b_484
                                value_502 = _Cell(value_501)
                                _stmt_stack[-1].append(value_502)
                                value_503 = local_t2p_l9766_f189a9320f_491
                                value_504 = _Cell(value_503)
                                _stmt_stack[-1].append(value_504)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_505 = local_t2p_l9729_acd3e2fc73_12.get()
                                        _stmt_stack[-1].append(value_505)
                                        value_506 = _Cell(value_505)
                                        _stmt_stack[-1].append(value_506)
                                        value_507 = local_t2p_l9733_71af90a1df_28
                                        value_508 = _Cell(value_507)
                                        _stmt_stack[-1].append(value_508)
                                        value_509 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_508)
                                        _stmt_stack[-1].append(value_509)
                                        value_510 = _Cell(value_509)
                                        _stmt_stack[-1].append(value_510)
                                        value_511 = _roots.keep(_Vector([value_506, value_510], 2))
                                        local_t2p_l9768_1be460a913_511 = _roots.bind(_Cell(value_511))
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
                                    value_513 = _roots.keep(local_t2p_l9768_1be460a913_511)
                                    value_514 = value_513
                                value_515 = _Cell(value_514)
                                _stmt_stack[-1].append(value_515)
                                value_516 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_500, value_502, value_504, value_515)
                                _stmt_stack[-1].append(value_516)
                                value_517 = value_516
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
            _stmt_stack.append([])
            try:
                value_518 = local_t2p_l9734_20abaf145d_32
                value_519 = _Cell(value_518)
                _stmt_stack[-1].append(value_519)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_520 = local_t2p_l9733_71af90a1df_28
                        value_521 = _Cell(value_520)
                        _stmt_stack[-1].append(value_521)
                        value_522 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_521)
                        _stmt_stack[-1].append(value_522)
                        value_523 = _Cell(value_522)
                        _stmt_stack[-1].append(value_523)
                        value_524 = _Cell("instances")
                        _stmt_stack[-1].append(value_524)
                        value_525 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_523, value_524)
                        _stmt_stack[-1].append(value_525)
                        local_t2p_l9769_c4fa0fa18c_525 = value_525
                        _roots.scopes[-1].append(local_t2p_l9769_c4fa0fa18c_525)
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
                        value_527 = local_t2p_l9769_c4fa0fa18c_525
                        value_528 = _Cell(value_527)
                        _stmt_stack[-1].append(value_528)
                        value_529 = "get"
                        value_530 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_529,))
                        _stmt_stack[-1].append(value_530)
                        value_531 = _Cell(value_530)
                        _stmt_stack[-1].append(value_531)
                        value_532 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_528, value_531)
                        _stmt_stack[-1].append(value_532)
                        local_t2p_l9770_deafe5c604_532 = value_532
                        _roots.scopes[-1].append(local_t2p_l9770_deafe5c604_532)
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
                        value_534 = local_t2p_l9769_c4fa0fa18c_525
                        value_535 = _Cell(value_534)
                        _stmt_stack[-1].append(value_535)
                        value_536 = local_t2p_l9770_deafe5c604_532
                        value_537 = _Cell(value_536)
                        _stmt_stack[-1].append(value_537)
                        value_538 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_535, value_537)
                        _stmt_stack[-1].append(value_538)
                        local_t2p_l9771_7224802c1d_538 = value_538
                        _roots.scopes[-1].append(local_t2p_l9771_7224802c1d_538)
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
                    value_540 = local_t2p_l9771_7224802c1d_538
                    value_541 = _Cell(value_540)
                    _stmt_stack[-1].append(value_541)
                    value_542 = local_t2p_l9769_c4fa0fa18c_525
                    value_543 = _Cell(value_542)
                    _stmt_stack[-1].append(value_543)
                    value_544 = local_t2p_l9770_deafe5c604_532
                    value_545 = _Cell(value_544)
                    _stmt_stack[-1].append(value_545)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_546 = local_t2p_l9732_9997e04384_24
                            value_547 = _Cell(value_546)
                            _stmt_stack[-1].append(value_547)
                            value_548 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_547)
                            _stmt_stack[-1].append(value_548)
                            value_549 = _Cell(value_548)
                            _stmt_stack[-1].append(value_549)
                            value_550 = _roots.keep(_Vector([value_549], 1))
                            local_t2p_l9772_20fd3d877c_550 = _roots.bind(_Cell(value_550))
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
                        value_552 = _roots.keep(local_t2p_l9772_20fd3d877c_550)
                        value_553 = value_552
                    value_554 = _Cell(value_553)
                    _stmt_stack[-1].append(value_554)
                    value_555 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_541, value_543, value_545, value_554)
                    _stmt_stack[-1].append(value_555)
                    value_556 = value_555
                value_557 = _Cell(value_556)
                _stmt_stack[-1].append(value_557)
                value_558 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_519, value_557)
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
                value_559 = local_t2p_l9734_20abaf145d_32
                value_560 = _Cell(value_559)
                _stmt_stack[-1].append(value_560)
                value_561 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_560)
                _stmt_stack[-1].append(value_561)
                value_562 = _Cell(value_561)
                _stmt_stack[-1].append(value_562)
                with _roots.heap.scope_context:
                    try:
                        value_563 = 0.0
                        value_564 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_563,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_565 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_565)
                    value_566 = value_565
                value_567 = _Cell(value_566)
                _stmt_stack[-1].append(value_567)
                value_568 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_562, value_567)
                value_569 = not (value_568)
                value_570 = value_569
                value_571 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_570,))
                _stmt_stack[-1].append(value_571)
                value_572 = _Cell(value_571)
                _stmt_stack[-1].append(value_572)
                value_573 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_572)
                if value_573:
                    _stmt_stack.append([])
                    try:
                        value_574 = local_t2p_l9734_20abaf145d_32
                        value_575 = _Cell(value_574)
                        _stmt_stack[-1].append(value_575)
                        value_576 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_575)
                        _stmt_stack[-1].append(value_576)
                        raise _Return(value_576)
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
            _stmt_stack.append([])
            try:
                value_577 = local_t2p_l9735_17c59889e0_36
                value_578 = _Cell(value_577)
                _stmt_stack[-1].append(value_578)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_579 = local_t2p_l9727_b953ab9487_10.get()
                        _stmt_stack[-1].append(value_579)
                        value_580 = _Cell(value_579)
                        _stmt_stack[-1].append(value_580)
                        value_581 = _Cell("scope")
                        _stmt_stack[-1].append(value_581)
                        value_582 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_580, value_581)
                        _stmt_stack[-1].append(value_582)
                        value_583 = _Cell(value_582)
                        _stmt_stack[-1].append(value_583)
                        value_584 = "root"
                        value_585 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_584,))
                        _stmt_stack[-1].append(value_585)
                        value_586 = _Cell(value_585)
                        _stmt_stack[-1].append(value_586)
                        value_587 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_583, value_586)
                        value_588 = value_587
                        value_589 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_588,))
                        _stmt_stack[-1].append(value_589)
                        local_t2p_l9773_92bdf34dfe_589 = value_589
                        _roots.scopes[-1].append(local_t2p_l9773_92bdf34dfe_589)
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
                    value_591 = local_t2p_l9773_92bdf34dfe_589
                    value_592 = _Cell(value_591)
                    _stmt_stack[-1].append(value_592)
                    value_593 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_592)
                    if value_593:
                        value_595 = local_t2p_l9773_92bdf34dfe_589
                        value_594 = value_595
                    else:
                        value_596 = local_t2p_l9728_827aaf292b_11.get()
                        _stmt_stack[-1].append(value_596)
                        value_597 = _Cell(value_596)
                        _stmt_stack[-1].append(value_597)
                        with _roots.heap.scope_context:
                            try:
                                value_598 = 0.0
                                value_599 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_598,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_600 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_600)
                            value_601 = value_600
                        value_602 = _Cell(value_601)
                        _stmt_stack[-1].append(value_602)
                        value_603 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_597, value_602)
                        value_604 = value_603
                        value_605 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_604,))
                        _stmt_stack[-1].append(value_605)
                        value_594 = value_605
                    value_606 = _roots.keep(value_594)
                value_607 = _Cell(value_606)
                _stmt_stack[-1].append(value_607)
                value_608 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_607)
                if value_608:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_610 = local_t2p_l9733_71af90a1df_28
                            value_611 = _Cell(value_610)
                            _stmt_stack[-1].append(value_611)
                            value_612 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_611)
                            _stmt_stack[-1].append(value_612)
                            value_613 = _Cell(value_612)
                            _stmt_stack[-1].append(value_613)
                            value_614 = _Cell("handle")
                            _stmt_stack[-1].append(value_614)
                            value_615 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_613, value_614)
                            _stmt_stack[-1].append(value_615)
                            local_t2p_l9774_ec9818bdb9_615 = value_615
                            _roots.scopes[-1].append(local_t2p_l9774_ec9818bdb9_615)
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
                            value_617 = local_t2p_l9774_ec9818bdb9_615
                            value_618 = _Cell(value_617)
                            _stmt_stack[-1].append(value_618)
                            value_619 = "create"
                            value_620 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_619,))
                            _stmt_stack[-1].append(value_620)
                            value_621 = _Cell(value_620)
                            _stmt_stack[-1].append(value_621)
                            value_622 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_618, value_621)
                            _stmt_stack[-1].append(value_622)
                            local_t2p_l9775_25ed6fb8b7_622 = value_622
                            _roots.scopes[-1].append(local_t2p_l9775_25ed6fb8b7_622)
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
                            value_624 = local_t2p_l9774_ec9818bdb9_615
                            value_625 = _Cell(value_624)
                            _stmt_stack[-1].append(value_625)
                            value_626 = local_t2p_l9775_25ed6fb8b7_622
                            value_627 = _Cell(value_626)
                            _stmt_stack[-1].append(value_627)
                            value_628 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_625, value_627)
                            _stmt_stack[-1].append(value_628)
                            local_t2p_l9776_2e6d505ebc_628 = value_628
                            _roots.scopes[-1].append(local_t2p_l9776_2e6d505ebc_628)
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
                        value_630 = local_t2p_l9776_2e6d505ebc_628
                        value_631 = _Cell(value_630)
                        _stmt_stack[-1].append(value_631)
                        value_632 = local_t2p_l9774_ec9818bdb9_615
                        value_633 = _Cell(value_632)
                        _stmt_stack[-1].append(value_633)
                        value_634 = local_t2p_l9775_25ed6fb8b7_622
                        value_635 = _Cell(value_634)
                        _stmt_stack[-1].append(value_635)
                        with _roots.heap.scope_context:
                            try:
                                value_636 = _Vector([], 0)
                                local_t2p_l9777_a4b71ba8ba_636 = _roots.bind(_Cell(value_636))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_638 = _roots.keep(local_t2p_l9777_a4b71ba8ba_636)
                            value_639 = value_638
                        value_640 = _Cell(value_639)
                        _stmt_stack[-1].append(value_640)
                        value_641 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_631, value_633, value_635, value_640)
                        _stmt_stack[-1].append(value_641)
                        value_642 = value_641
                    value_609 = value_642
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_643 = local_t2p_l9733_71af90a1df_28
                            value_644 = _Cell(value_643)
                            _stmt_stack[-1].append(value_644)
                            value_645 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_644)
                            _stmt_stack[-1].append(value_645)
                            value_646 = _Cell(value_645)
                            _stmt_stack[-1].append(value_646)
                            value_647 = _Cell("handle")
                            _stmt_stack[-1].append(value_647)
                            value_648 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_646, value_647)
                            _stmt_stack[-1].append(value_648)
                            local_t2p_l9778_9fe889e0e9_648 = value_648
                            _roots.scopes[-1].append(local_t2p_l9778_9fe889e0e9_648)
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
                            value_650 = local_t2p_l9778_9fe889e0e9_648
                            value_651 = _Cell(value_650)
                            _stmt_stack[-1].append(value_651)
                            value_652 = "create"
                            value_653 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_652,))
                            _stmt_stack[-1].append(value_653)
                            value_654 = _Cell(value_653)
                            _stmt_stack[-1].append(value_654)
                            value_655 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_651, value_654)
                            _stmt_stack[-1].append(value_655)
                            local_t2p_l9779_487c66c7be_655 = value_655
                            _roots.scopes[-1].append(local_t2p_l9779_487c66c7be_655)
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
                            value_657 = local_t2p_l9778_9fe889e0e9_648
                            value_658 = _Cell(value_657)
                            _stmt_stack[-1].append(value_658)
                            value_659 = local_t2p_l9779_487c66c7be_655
                            value_660 = _Cell(value_659)
                            _stmt_stack[-1].append(value_660)
                            value_661 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_658, value_660)
                            _stmt_stack[-1].append(value_661)
                            local_t2p_l9780_76143c7b82_661 = value_661
                            _roots.scopes[-1].append(local_t2p_l9780_76143c7b82_661)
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
                        value_663 = local_t2p_l9780_76143c7b82_661
                        value_664 = _Cell(value_663)
                        _stmt_stack[-1].append(value_664)
                        value_665 = local_t2p_l9778_9fe889e0e9_648
                        value_666 = _Cell(value_665)
                        _stmt_stack[-1].append(value_666)
                        value_667 = local_t2p_l9779_487c66c7be_655
                        value_668 = _Cell(value_667)
                        _stmt_stack[-1].append(value_668)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_669 = local_t2p_l9728_827aaf292b_11.get()
                                _stmt_stack[-1].append(value_669)
                                value_670 = _Cell(value_669)
                                _stmt_stack[-1].append(value_670)
                                value_671 = _Cell("key")
                                _stmt_stack[-1].append(value_671)
                                value_672 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_670, value_671)
                                _stmt_stack[-1].append(value_672)
                                value_673 = _Cell(value_672)
                                _stmt_stack[-1].append(value_673)
                                value_674 = _roots.keep(_Vector([value_673], 1))
                                local_t2p_l9781_67d1aea6da_674 = _roots.bind(_Cell(value_674))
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
                            value_676 = _roots.keep(local_t2p_l9781_67d1aea6da_674)
                            value_677 = value_676
                        value_678 = _Cell(value_677)
                        _stmt_stack[-1].append(value_678)
                        value_679 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_664, value_666, value_668, value_678)
                        _stmt_stack[-1].append(value_679)
                        value_680 = value_679
                    value_609 = value_680
                value_681 = _Cell(value_609)
                _stmt_stack[-1].append(value_681)
                value_682 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_578, value_681)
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
                        value_683 = local_t2p_l9733_71af90a1df_28
                        value_684 = _Cell(value_683)
                        _stmt_stack[-1].append(value_684)
                        value_685 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_684)
                        _stmt_stack[-1].append(value_685)
                        value_686 = _Cell(value_685)
                        _stmt_stack[-1].append(value_686)
                        value_687 = _Cell("instances")
                        _stmt_stack[-1].append(value_687)
                        value_688 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_686, value_687)
                        _stmt_stack[-1].append(value_688)
                        local_t2p_l9782_62e71d0281_688 = value_688
                        _roots.scopes[-1].append(local_t2p_l9782_62e71d0281_688)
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
                        value_690 = local_t2p_l9782_62e71d0281_688
                        value_691 = _Cell(value_690)
                        _stmt_stack[-1].append(value_691)
                        value_692 = "set"
                        value_693 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_692,))
                        _stmt_stack[-1].append(value_693)
                        value_694 = _Cell(value_693)
                        _stmt_stack[-1].append(value_694)
                        value_695 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_691, value_694)
                        _stmt_stack[-1].append(value_695)
                        local_t2p_l9783_26704eb6eb_695 = value_695
                        _roots.scopes[-1].append(local_t2p_l9783_26704eb6eb_695)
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
                        value_697 = local_t2p_l9782_62e71d0281_688
                        value_698 = _Cell(value_697)
                        _stmt_stack[-1].append(value_698)
                        value_699 = local_t2p_l9783_26704eb6eb_695
                        value_700 = _Cell(value_699)
                        _stmt_stack[-1].append(value_700)
                        value_701 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_698, value_700)
                        _stmt_stack[-1].append(value_701)
                        local_t2p_l9784_1ac35565d4_701 = value_701
                        _roots.scopes[-1].append(local_t2p_l9784_1ac35565d4_701)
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
                    value_703 = local_t2p_l9784_1ac35565d4_701
                    value_704 = _Cell(value_703)
                    _stmt_stack[-1].append(value_704)
                    value_705 = local_t2p_l9782_62e71d0281_688
                    value_706 = _Cell(value_705)
                    _stmt_stack[-1].append(value_706)
                    value_707 = local_t2p_l9783_26704eb6eb_695
                    value_708 = _Cell(value_707)
                    _stmt_stack[-1].append(value_708)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_709 = local_t2p_l9732_9997e04384_24
                            value_710 = _Cell(value_709)
                            _stmt_stack[-1].append(value_710)
                            value_711 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_710)
                            _stmt_stack[-1].append(value_711)
                            value_712 = _Cell(value_711)
                            _stmt_stack[-1].append(value_712)
                            value_713 = local_t2p_l9735_17c59889e0_36
                            value_714 = _Cell(value_713)
                            _stmt_stack[-1].append(value_714)
                            value_715 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_714)
                            _stmt_stack[-1].append(value_715)
                            value_716 = _Cell(value_715)
                            _stmt_stack[-1].append(value_716)
                            value_717 = _roots.keep(_Vector([value_712, value_716], 2))
                            local_t2p_l9785_6348396566_717 = _roots.bind(_Cell(value_717))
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
                        value_719 = _roots.keep(local_t2p_l9785_6348396566_717)
                        value_720 = value_719
                    value_721 = _Cell(value_720)
                    _stmt_stack[-1].append(value_721)
                    value_722 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_704, value_706, value_708, value_721)
                    _stmt_stack[-1].append(value_722)
                    value_723 = value_722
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
                value_724 = local_t2p_l9735_17c59889e0_36
                value_725 = _Cell(value_724)
                _stmt_stack[-1].append(value_725)
                value_726 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_725)
                _stmt_stack[-1].append(value_726)
                raise _Return(value_726)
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
                value_727 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_727)
                raise _Return(value_727)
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

_linked_fn_resource_0_mjs_t2p_call_73217____463d267f72 = False
def fn_resource_0_mjs_t2p_call_73217____463d267f72(state, local_t2p_l9786_da2b75cd23_0, local_t2p_l9787_d835d58847_1, local_t2p_l9788_7c5980a6d3_2, local_t2p_l9789_1cdde549d6_3, local_t2p_l9790_22bc2a6cae_4, local_t2p_l9791_49385a17cf_5, local_t2p_l9792_dfd6582b4b_6, local_t2p_l9793_65d8387f02_7, local_t2p_l9794_a914788679_8, local_t2p_l9795_4b83474a23_9, local_t2p_l9796_af8b4af8c9_10):
    "Generated function: fn_resource_0_mjs_t2p_call_73217____463d267f72"
    global _linked_fn_resource_0_mjs_t2p_call_73217____463d267f72, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_73217____463d267f72:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_73217____463d267f72 = True
    with state._heap.frame(state, (local_t2p_l9786_da2b75cd23_0, local_t2p_l9787_d835d58847_1, local_t2p_l9788_7c5980a6d3_2, local_t2p_l9789_1cdde549d6_3, local_t2p_l9790_22bc2a6cae_4, local_t2p_l9791_49385a17cf_5, local_t2p_l9792_dfd6582b4b_6, local_t2p_l9793_65d8387f02_7, local_t2p_l9794_a914788679_8, local_t2p_l9795_4b83474a23_9, local_t2p_l9796_af8b4af8c9_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l9786_da2b75cd23_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l9787_d835d58847_1.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l9788_7c5980a6d3_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l9789_1cdde549d6_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l9790_22bc2a6cae_4.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9791_49385a17cf_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l9792_dfd6582b4b_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l9793_65d8387f02_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l9795_4b83474a23_9.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l9794_a914788679_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l9796_af8b4af8c9_10.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(0.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9796_af8b4af8c9_10.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(1.0)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l9796_af8b4af8c9_10.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(2.0)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_43, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = fn_resource_0_mjs_t2p_method_73217____b78a866d40(state, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_36, value_41, value_46)
                _stmt_stack[-1].append(value_47)
                _roots.operands[0].append(value_47)
                return value_47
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

_linked_fn_resource_0_mjs_t2p_method_75113____9d7d8cb004 = False
def fn_resource_0_mjs_t2p_method_75113____9d7d8cb004(state, local_t2p_l9944_c9cdcd4459_0, local_t2p_l9945_5d273e6678_1, local_t2p_l9946_c4e2b4363a_2, local_t2p_l9947_2fb549b889_3, local_t2p_l9948_ec0da9a10e_4, local_t2p_l9949_deab8814d4_5, local_t2p_l9950_e8ff760928_6, local_t2p_l9951_460a76537f_7, local_t2p_l9952_960372de12_8, local_t2p_l9953_58a7de5f0f_9, local_t2p_l9954_a189286bcd_10, local_t2p_l9955_75cb27439f_11):
    "Generated function: fn_resource_0_mjs_t2p_method_75113____9d7d8cb004"
    global _linked_fn_resource_0_mjs_t2p_method_75113____9d7d8cb004, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_method_75113____9d7d8cb004:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_method_75113____9d7d8cb004 = True
    with state._heap.frame(state, (local_t2p_l9944_c9cdcd4459_0, local_t2p_l9945_5d273e6678_1, local_t2p_l9946_c4e2b4363a_2, local_t2p_l9947_2fb549b889_3, local_t2p_l9948_ec0da9a10e_4, local_t2p_l9949_deab8814d4_5, local_t2p_l9950_e8ff760928_6, local_t2p_l9951_460a76537f_7, local_t2p_l9952_960372de12_8, local_t2p_l9953_58a7de5f0f_9, local_t2p_l9954_a189286bcd_10, local_t2p_l9955_75cb27439f_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = _Cell("record")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l9956_1b21a0623f_15 = value_15
                _roots.scopes[-1].append(local_t2p_l9956_1b21a0623f_15)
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
                value_17 = local_t2p_l9956_1b21a0623f_15
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l9952_960372de12_8.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("_stores")
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l9957_2bb43c75b8_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l9957_2bb43c75b8_22)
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
                        value_24 = local_t2p_l9957_2bb43c75b8_22
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = "get"
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_26,))
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_25, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l9958_f4a765cf42_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l9958_f4a765cf42_29)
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
                        value_31 = local_t2p_l9957_2bb43c75b8_22
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l9958_f4a765cf42_29
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_32, value_34)
                        _stmt_stack[-1].append(value_35)
                        local_t2p_l9959_7d715aaf17_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l9959_7d715aaf17_35)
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
                    value_37 = local_t2p_l9959_7d715aaf17_35
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l9957_2bb43c75b8_22
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l9958_f4a765cf42_29
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    with _roots.heap.scope_context:
                        try:
                            value_43 = local_t2p_l9954_a189286bcd_10.get()
                            value_44 = _Cell(value_43)
                            value_45 = _Vector([value_44], 1)
                            local_t2p_l9960_1e90b3a9cc_45 = _roots.bind(_Cell(value_45))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_47 = _roots.keep(local_t2p_l9960_1e90b3a9cc_45)
                        value_48 = value_47
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_38, value_40, value_42, value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = value_50
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_52)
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
                value_54 = local_t2p_l9956_1b21a0623f_15
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                with _roots.heap.scope_context:
                    try:
                        value_58 = 0.0
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_58,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_60)
                    value_61 = value_60
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_57, value_62)
                value_64 = value_63
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_64,))
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_66)
                if value_67:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_68 = local_t2p_l9952_960372de12_8.get()
                                _stmt_stack[-1].append(value_68)
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = _Cell("_stores")
                                _stmt_stack[-1].append(value_70)
                                value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_69, value_70)
                                _stmt_stack[-1].append(value_71)
                                local_t2p_l9961_7c1ae1fafa_71 = value_71
                                _roots.scopes[-1].append(local_t2p_l9961_7c1ae1fafa_71)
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
                                value_73 = local_t2p_l9961_7c1ae1fafa_71
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = "set"
                                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_75,))
                                _stmt_stack[-1].append(value_76)
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_74, value_77)
                                _stmt_stack[-1].append(value_78)
                                local_t2p_l9962_512c38cec8_78 = value_78
                                _roots.scopes[-1].append(local_t2p_l9962_512c38cec8_78)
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
                                value_80 = local_t2p_l9961_7c1ae1fafa_71
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = local_t2p_l9962_512c38cec8_78
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_81, value_83)
                                _stmt_stack[-1].append(value_84)
                                local_t2p_l9963_a542ab422f_84 = value_84
                                _roots.scopes[-1].append(local_t2p_l9963_a542ab422f_84)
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
                            value_86 = local_t2p_l9963_a542ab422f_84
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = local_t2p_l9961_7c1ae1fafa_71
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = local_t2p_l9962_512c38cec8_78
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_92 = local_t2p_l9954_a189286bcd_10.get()
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_94 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                            _stmt_stack[-1].append(value_94)
                                            local_t2p_l9964_18964034fc_94 = value_94
                                            _roots.scopes[-1].append(local_t2p_l9964_18964034fc_94)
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
                                            value_96 = local_t2p_l9964_18964034fc_94
                                            value_97 = _Cell(value_96)
                                            _stmt_stack[-1].append(value_97)
                                            value_98 = _Cell("scope")
                                            _stmt_stack[-1].append(value_98)
                                            value_99 = local_t2p_l9955_75cb27439f_11.get()
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = _Cell(value_99)
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_97, value_98, value_100)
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
                                            value_102 = local_t2p_l9964_18964034fc_94
                                            value_103 = _Cell(value_102)
                                            _stmt_stack[-1].append(value_103)
                                            value_104 = _Cell("refs")
                                            _stmt_stack[-1].append(value_104)
                                            value_105 = 1.0
                                            value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_105,))
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = _Cell(value_106)
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_103, value_104, value_107)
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
                                            value_109 = local_t2p_l9964_18964034fc_94
                                            value_110 = _Cell(value_109)
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = _Cell("instances")
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = _Cell("Map")
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = _Cell(True)
                                            _stmt_stack[-1].append(value_113)
                                            value_114 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_112, value_113)
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = _Cell(value_114)
                                            _stmt_stack[-1].append(value_115)
                                            def value_116():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_117 = _Vector([], 0)
                                                        local_t2p_l9965_b0a4fc03b6_117 = _roots.bind(_Cell(value_117))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_119 = _roots.keep(local_t2p_l9965_b0a4fc03b6_117)
                                                    value_120 = value_119
                                                return value_120
                                            value_121 = _roots.keep(value_116())
                                            value_122 = _Cell(value_121)
                                            _stmt_stack[-1].append(value_122)
                                            value_123 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_115, value_122)
                                            _stmt_stack[-1].append(value_123)
                                            value_124 = _Cell(value_123)
                                            _stmt_stack[-1].append(value_124)
                                            value_125 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_110, value_111, value_124)
                                        value_126 = local_t2p_l9964_18964034fc_94
                                        value_127 = value_126
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _roots.keep(_Vector([value_93, value_128], 2))
                                    local_t2p_l9966_3bb57944b4_129 = _roots.bind(_Cell(value_129))
                                value_131 = _roots.keep(local_t2p_l9966_3bb57944b4_129)
                                value_132 = value_131
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_87, value_89, value_91, value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = value_134
                    try:
                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _roots.operands[0].append(value_136)
                        return value_136
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_137 = local_t2p_l9956_1b21a0623f_15
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                        _stmt_stack[-1].append(value_139)
                        local_t2p_l9967_b6984b4ddf_139 = value_139
                        _roots.scopes[-1].append(local_t2p_l9967_b6984b4ddf_139)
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
                        value_141 = "refs"
                        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_141,))
                        local_t2p_l9968_8a2adc6a7b_142 = value_142
                        _roots.scopes[-1].append(local_t2p_l9968_8a2adc6a7b_142)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_144 = local_t2p_l9967_b6984b4ddf_139
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = local_t2p_l9968_8a2adc6a7b_142
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_345123____7c542ff6c5(state, value_145, value_147)
                            _stmt_stack[-1].append(value_148)
                            local_t2p_l9969_c9099f10c8_148 = value_148
                            _roots.scopes[-1].append(local_t2p_l9969_c9099f10c8_148)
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_150 = local_t2p_l9969_c9099f10c8_148
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = 1.0
                                value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_152,))
                                _stmt_stack[-1].append(value_153)
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = unit_de618a50001c.fn_t2p_rt_core_ts_jsAdd_355097____d233348fd5(state, value_151, value_154)
                                _stmt_stack[-1].append(value_155)
                                local_t2p_l9970_802667464b_155 = value_155
                                _roots.scopes[-1].append(local_t2p_l9970_802667464b_155)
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
                                value_157 = local_t2p_l9967_b6984b4ddf_139
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = local_t2p_l9968_8a2adc6a7b_142
                                value_160 = _Cell(value_159)
                                _stmt_stack[-1].append(value_160)
                                value_161 = local_t2p_l9970_802667464b_155
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = _Cell(True)
                                _stmt_stack[-1].append(value_163)
                                value_164 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_158, value_160, value_162, value_163)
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
                            value_165 = local_t2p_l9970_802667464b_155
                            value_166 = value_165
                        value_167 = _roots.keep(value_166)
                    value_168 = _roots.keep(value_167)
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
                value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_169)
                return value_169
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_construct_64750____b5dc347f22 = False
def fn_resource_0_mjs_t2p_construct_64750____b5dc347f22(state, local_t2p_l10064_f41b9db3ff_0, local_t2p_l10065_944baa7417_1, local_t2p_l10066_ad4058643a_2, local_t2p_l10067_4f7b039c8d_3, local_t2p_l10068_016ffa6c72_4, local_t2p_l10069_817c40d437_5, local_t2p_l10070_3c484b19eb_6, local_t2p_l10071_0051f30581_7, local_t2p_l10072_8aec521917_8, local_t2p_l10073_0b5b437c85_9, local_t2p_l10074_ea416cd5a5_10, local_t2p_l10075_100d18ddc8_11):
    "Generated function: fn_resource_0_mjs_t2p_construct_64750____b5dc347f22"
    global _linked_fn_resource_0_mjs_t2p_construct_64750____b5dc347f22, unit_8bbb157562b1, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_construct_64750____b5dc347f22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_construct_64750____b5dc347f22 = True
    with state._heap.frame(state, (local_t2p_l10064_f41b9db3ff_0, local_t2p_l10065_944baa7417_1, local_t2p_l10066_ad4058643a_2, local_t2p_l10067_4f7b039c8d_3, local_t2p_l10068_016ffa6c72_4, local_t2p_l10069_817c40d437_5, local_t2p_l10070_3c484b19eb_6, local_t2p_l10071_0051f30581_7, local_t2p_l10072_8aec521917_8, local_t2p_l10073_0b5b437c85_9, local_t2p_l10074_ea416cd5a5_10, local_t2p_l10075_100d18ddc8_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l10064_f41b9db3ff_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l10065_944baa7417_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l10066_ad4058643a_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l10067_4f7b039c8d_3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l10068_016ffa6c72_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l10069_817c40d437_5.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l10070_3c484b19eb_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l10071_0051f30581_7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l10073_0b5b437c85_9.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l10072_8aec521917_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l10074_ea416cd5a5_10.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(0.0)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l10075_100d18ddc8_11.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_ctor_64750____8d794bce45(state, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_37, value_39)
                _stmt_stack[-1].append(value_40)
                _roots.operands[0].append(value_40)
                return value_40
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

_linked_fn_resource_0_mjs_t2p_fn_75870____962e4b6238 = False
def fn_resource_0_mjs_t2p_fn_75870____962e4b6238(state, local_t2p_l10087_af4323712b_0, local_t2p_l10088_f9a1a542e9_1, local_t2p_l10089_ccedb26e1c_2, local_t2p_l10090_e06f33721f_3, local_t2p_l10091_67eeb642ab_4, local_t2p_l10092_5324e1a3cb_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_75870____962e4b6238"
    global _linked_fn_resource_0_mjs_t2p_fn_75870____962e4b6238, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_75870____962e4b6238:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_75870____962e4b6238 = True
    with state._heap.frame(state, (local_t2p_l10087_af4323712b_0, local_t2p_l10088_f9a1a542e9_1, local_t2p_l10089_ccedb26e1c_2, local_t2p_l10090_e06f33721f_3, local_t2p_l10091_67eeb642ab_4, local_t2p_l10092_5324e1a3cb_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l10087_af4323712b_0.get()
                        local_t2p_l10093_8544fa40b6_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l10093_8544fa40b6_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l10093_8544fa40b6_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "_register"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l10094_f018536746_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l10094_f018536746_14)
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
                        value_16 = local_t2p_l10093_8544fa40b6_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l10094_f018536746_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l10095_2242e3ee69_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l10095_2242e3ee69_20)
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
                    value_22 = local_t2p_l10095_2242e3ee69_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l10093_8544fa40b6_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l10094_f018536746_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l10089_ccedb26e1c_2.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l10088_f9a1a542e9_1.get()
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _roots.keep(_Vector([value_31, value_33], 2))
                            local_t2p_l10096_4a87bbbf9c_34 = _roots.bind(_Cell(value_34))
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
                        value_36 = _roots.keep(local_t2p_l10096_4a87bbbf9c_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_23, value_25, value_27, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
                _roots.operands[0].append(value_40)
                return value_40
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

_linked_fn_resource_0_mjs_t2p_construct_80122____271e856966 = False
def fn_resource_0_mjs_t2p_construct_80122____271e856966(state, local_t2p_l10848_20060bcc3f_0, local_t2p_l10849_780524cd50_1, local_t2p_l10850_a8ae6f92c5_2, local_t2p_l10851_7e1e7222d4_3, local_t2p_l10852_d93ce72d5d_4, local_t2p_l10853_f4881263e8_5, local_t2p_l10854_effe6f9b66_6):
    "Generated function: fn_resource_0_mjs_t2p_construct_80122____271e856966"
    global _linked_fn_resource_0_mjs_t2p_construct_80122____271e856966, unit_8bbb157562b1, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_construct_80122____271e856966:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_construct_80122____271e856966 = True
    with state._heap.frame(state, (local_t2p_l10848_20060bcc3f_0, local_t2p_l10849_780524cd50_1, local_t2p_l10850_a8ae6f92c5_2, local_t2p_l10851_7e1e7222d4_3, local_t2p_l10852_d93ce72d5d_4, local_t2p_l10853_f4881263e8_5, local_t2p_l10854_effe6f9b66_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10848_20060bcc3f_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l10849_780524cd50_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l10850_a8ae6f92c5_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l10851_7e1e7222d4_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l10852_d93ce72d5d_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l10853_f4881263e8_5.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(0.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l10853_f4881263e8_5.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(1.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l10854_effe6f9b66_6.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_ctor_80122____e5f2eebadc(state, value_9, value_11, value_13, value_15, value_17, value_22, value_27, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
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
