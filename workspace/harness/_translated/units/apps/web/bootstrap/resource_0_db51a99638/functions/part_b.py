# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_resource_0_mjs_t2p_top_1____edaf39b20c = False
def fn_resource_0_mjs_t2p_top_1____edaf39b20c(state) -> None:
    "Generated function: fn_resource_0_mjs_t2p_top_1____edaf39b20c"
    global _linked_fn_resource_0_mjs_t2p_top_1____edaf39b20c, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_top_1____edaf39b20c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_top_1____edaf39b20c = True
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
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_9, value_12)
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
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_16, value_18)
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
                                    value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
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
                                    value_36 = local_t2p_l4_683efe3e44_27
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
                                            return fn_resource_0_mjs_t2p_call_77____9ca35db9e3(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_47 = capture0.get()
                                            value_48 = _storage._copy_1aae260824799b(value_47, True)
                                            value_49 = _Cell(value_48)
                                            return value_46(value_49)
                                        return _Function(fn_resource_0_mjs_t2p_call_77____9ca35db9e3, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_call_77____9ca35db9e3), (state, capture0,))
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

_linked_fn_resource_0_mjs_t2p_ctor_371____39a419f708 = False
def fn_resource_0_mjs_t2p_ctor_371____39a419f708(state, local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1, local_t2p_l78_74f2c69a00_2, local_t2p_l79_e582939d8a_3, local_t2p_l80_57d75c6e32_4):
    "Generated function: fn_resource_0_mjs_t2p_ctor_371____39a419f708"
    global _linked_fn_resource_0_mjs_t2p_ctor_371____39a419f708, unit_51fda80c043a, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_ctor_371____39a419f708:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_ctor_371____39a419f708 = True
    with state._heap.frame(state, (local_t2p_l76_7abea40ec6_0, local_t2p_l77_93acd82ba8_1, local_t2p_l78_74f2c69a00_2, local_t2p_l79_e582939d8a_3, local_t2p_l80_57d75c6e32_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l78_74f2c69a00_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l77_93acd82ba8_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l79_e582939d8a_3.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l76_7abea40ec6_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l80_57d75c6e32_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_1eef7aab2f(state, value_7, value_9, value_11, value_15, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l77_93acd82ba8_1.value = value_18
            except (_Return, _Thrown) as _stmt_error:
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
                value_19 = local_t2p_l77_93acd82ba8_1.get()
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

_linked_fn_resource_0_mjs_t2p_call_7687____35f83984ab = False
def fn_resource_0_mjs_t2p_call_7687____35f83984ab(state, local_t2p_l515_5a7553e71f_0, local_t2p_l516_ae30b01bc5_1, local_t2p_l517_0d317d136f_2, local_t2p_l518_0660c091ee_3, local_t2p_l519_8cffd8b1b1_4, local_t2p_l520_24a0ed1c81_5, local_t2p_l521_fb7dbd9e24_6, local_t2p_l522_60f1e343f3_7, local_t2p_l523_dc52ff6926_8):
    "Generated function: fn_resource_0_mjs_t2p_call_7687____35f83984ab"
    global _linked_fn_resource_0_mjs_t2p_call_7687____35f83984ab, unit_4c2ce7d21b60
    if not _linked_fn_resource_0_mjs_t2p_call_7687____35f83984ab:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        _linked_fn_resource_0_mjs_t2p_call_7687____35f83984ab = True
    with state._heap.frame(state, (local_t2p_l515_5a7553e71f_0, local_t2p_l516_ae30b01bc5_1, local_t2p_l517_0d317d136f_2, local_t2p_l518_0660c091ee_3, local_t2p_l519_8cffd8b1b1_4, local_t2p_l520_24a0ed1c81_5, local_t2p_l521_fb7dbd9e24_6, local_t2p_l522_60f1e343f3_7, local_t2p_l523_dc52ff6926_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l515_5a7553e71f_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l516_ae30b01bc5_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l517_0d317d136f_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l518_0660c091ee_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l519_8cffd8b1b1_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l523_dc52ff6926_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l520_24a0ed1c81_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l521_fb7dbd9e24_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_fn_7687____d66a61fd73(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25)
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

_linked_fn_resource_0_mjs_t2p_call_10870____4b914e71d8 = False
def fn_resource_0_mjs_t2p_call_10870____4b914e71d8(state, local_t2p_l1281_1d37910f04_0, local_t2p_l1282_a3c76ab328_1, local_t2p_l1283_c52587626a_2, local_t2p_l1284_8eb395771a_3, local_t2p_l1285_349f76df3f_4, local_t2p_l1286_6858a65314_5, local_t2p_l1287_6c91ae2312_6):
    "Generated function: fn_resource_0_mjs_t2p_call_10870____4b914e71d8"
    global _linked_fn_resource_0_mjs_t2p_call_10870____4b914e71d8, unit_891d62c5f64a
    if not _linked_fn_resource_0_mjs_t2p_call_10870____4b914e71d8:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        _linked_fn_resource_0_mjs_t2p_call_10870____4b914e71d8 = True
    with state._heap.frame(state, (local_t2p_l1281_1d37910f04_0, local_t2p_l1282_a3c76ab328_1, local_t2p_l1283_c52587626a_2, local_t2p_l1284_8eb395771a_3, local_t2p_l1285_349f76df3f_4, local_t2p_l1286_6858a65314_5, local_t2p_l1287_6c91ae2312_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1281_1d37910f04_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1282_a3c76ab328_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1283_c52587626a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1287_6c91ae2312_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1284_8eb395771a_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1285_349f76df3f_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_891d62c5f64a.fn_resource_0_mjs_t2p_fn_10870____63cc6b6ed5(state, value_9, value_11, value_13, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_77____9ca35db9e3 = False
def fn_resource_0_mjs_t2p_call_77____9ca35db9e3(state, local_t2p_l1732_87c7f8248c_0, local_t2p_l1733_9f592727ef_1, local_t2p_l1734_7752b93034_2, local_t2p_l1735_548abfbf50_3, local_t2p_l1736_d5257b47c1_4):
    "Generated function: fn_resource_0_mjs_t2p_call_77____9ca35db9e3"
    global _linked_fn_resource_0_mjs_t2p_call_77____9ca35db9e3, unit_6f581fc356f0, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_77____9ca35db9e3:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_77____9ca35db9e3 = True
    with state._heap.frame(state, (local_t2p_l1732_87c7f8248c_0, local_t2p_l1733_9f592727ef_1, local_t2p_l1734_7752b93034_2, local_t2p_l1735_548abfbf50_3, local_t2p_l1736_d5257b47c1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1732_87c7f8248c_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1736_d5257b47c1_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1733_9f592727ef_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1734_7752b93034_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1736_d5257b47c1_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_fn_77____bb76f20c04(state, value_7, value_9, value_11, value_13, value_18)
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
