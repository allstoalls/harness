# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_resource_0_mjs_t2p_top_6622____c27b858388 = False
def fn_resource_0_mjs_t2p_top_6622____c27b858388(state) -> None:
    "Generated function: fn_resource_0_mjs_t2p_top_6622____c27b858388"
    global _linked_fn_resource_0_mjs_t2p_top_6622____c27b858388, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_ad0ba3e4a0c1, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_top_6622____c27b858388:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_top_6622____c27b858388 = True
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
                        local_t2p_l11_3de17e38ad_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l11_3de17e38ad_6)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l11_3de17e38ad_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "load"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l12_ce5cecb714_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l12_ce5cecb714_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l11_3de17e38ad_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l12_ce5cecb714_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l13_7c5e0b83ce_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l13_7c5e0b83ce_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l13_7c5e0b83ce_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l11_3de17e38ad_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l12_ce5cecb714_13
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
                                    local_t2p_l14_1e0578a88a_27 = value_27
                                    _roots.scopes[-1].append(local_t2p_l14_1e0578a88a_27)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l14_1e0578a88a_27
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
                                    value_36 = local_t2p_l14_1e0578a88a_27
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
                                            return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_6698____5de8521d0b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_47 = capture0.get()
                                            value_48 = _storage._copy_1aae260824799b(value_47, True)
                                            value_49 = _Cell(value_48)
                                            return value_46(value_49)
                                        return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_6698____5de8521d0b, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_6698____5de8521d0b), (state, capture0,))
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
                                value_55 = local_t2p_l14_1e0578a88a_27
                                value_56 = value_55
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _roots.keep(_Vector([value_57], 1))
                            local_t2p_l15_c11a0aeb31_58 = _roots.bind(_Cell(value_58))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_60 = _roots.keep(local_t2p_l15_c11a0aeb31_58)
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

_linked_fn_resource_0_mjs_t2p_fn_1009____6fda9e7355 = False
def fn_resource_0_mjs_t2p_fn_1009____6fda9e7355(state, local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3, local_t2p_l57_b6d032597d_4, local_t2p_l58_6c79e4146d_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_1009____6fda9e7355"
    global _linked_fn_resource_0_mjs_t2p_fn_1009____6fda9e7355, unit_73e301235121, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_1009____6fda9e7355:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_1009____6fda9e7355 = True
    with state._heap.frame(state, (local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3, local_t2p_l57_b6d032597d_4, local_t2p_l58_6c79e4146d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l54_0591951947_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("factories")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l59_1390630493_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l59_1390630493_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l59_1390630493_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "delete"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l60_9f8a8b22eb_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l59_1390630493_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l60_9f8a8b22eb_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l61_2f58a2b6a6_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l61_2f58a2b6a6_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l61_2f58a2b6a6_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l59_1390630493_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l60_9f8a8b22eb_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        try:
                            value_31 = local_t2p_l55_88de113ff7_2.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_32], 1)
                            local_t2p_l62_b3013a9588_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l62_b3013a9588_33)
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

_linked_fn_resource_0_mjs_t2p_fn_762____5a234e4048 = False
def fn_resource_0_mjs_t2p_fn_762____5a234e4048(state, local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1, local_t2p_l210_0f00f135c2_2, local_t2p_l211_804722c2e7_3, local_t2p_l212_c44a312e45_4, local_t2p_l213_82c75efeee_5):
    "Generated function: fn_resource_0_mjs_t2p_fn_762____5a234e4048"
    global _linked_fn_resource_0_mjs_t2p_fn_762____5a234e4048, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_762____5a234e4048:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_762____5a234e4048 = True
    with state._heap.frame(state, (local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1, local_t2p_l210_0f00f135c2_2, local_t2p_l211_804722c2e7_3, local_t2p_l212_c44a312e45_4, local_t2p_l213_82c75efeee_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l210_0f00f135c2_2.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l214_0cab2ba1c0_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l214_0cab2ba1c0_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l214_0cab2ba1c0_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "installRealmRegistry"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l215_d22d0faa12_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l215_d22d0faa12_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l214_0cab2ba1c0_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l215_d22d0faa12_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l216_8c17a7d239_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l216_8c17a7d239_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l216_8c17a7d239_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l214_0cab2ba1c0_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l215_d22d0faa12_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l209_724b6680cc_1.get()
                            value_31 = _Cell(value_30)
                            value_32 = _Vector([value_31], 1)
                            local_t2p_l217_b4ca42f6f8_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l217_b4ca42f6f8_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
                _roots.operands[0].append(value_38)
                return value_38
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_5497_6140_6145__60e95b0287 = False
def fn_resource_0_mjs_t2p_async_5497_6140_6145__60e95b0287(state, local_t2p_l329_66e44cccec_0, local_t2p_l330_a7a556d2e6_1, local_t2p_l331_04a0b96ad3_2, local_t2p_l332_2e8e5cea2c_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_6140_6145__60e95b0287"
    global _linked_fn_resource_0_mjs_t2p_async_5497_6140_6145__60e95b0287, unit_36522bb3f655, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_5497_6140_6145__60e95b0287:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_5497_6140_6145__60e95b0287 = True
    with state._heap.frame(state, (local_t2p_l329_66e44cccec_0, local_t2p_l330_a7a556d2e6_1, local_t2p_l331_04a0b96ad3_2, local_t2p_l332_2e8e5cea2c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l332_2e8e5cea2c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("cause_6140")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("cause")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_6, value_7, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l332_2e8e5cea2c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l329_66e44cccec_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l330_a7a556d2e6_1.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l331_04a0b96ad3_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_36522bb3f655.fn_resource_0_mjs_t2p_async_5497_6140_6145__280ba246b9(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture2.get()
                        value_25 = _Cell(value_24)
                        return value_19(value_21, value_23, value_25)
                    return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_async_5497_6140_6145__280ba246b9, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_async_5497_6140_6145__280ba246b9), (state, capture0, capture1, capture2,))
                value_26 = _roots.keep(value_19(value_14, value_16, value_18))
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_27)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_5497_5532_6134__456f993b6b = False
def fn_resource_0_mjs_t2p_async_5497_5532_6134__456f993b6b(state, local_t2p_l459_f025a8fe43_0, local_t2p_l460_9b507ad7c4_1, local_t2p_l461_2459c399db_2, local_t2p_l462_8dbc4a143e_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_5497_5532_6134__456f993b6b"
    global _linked_fn_resource_0_mjs_t2p_async_5497_5532_6134__456f993b6b, unit_a28d0c353178, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_async_5497_5532_6134__456f993b6b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_async_5497_5532_6134__456f993b6b = True
    with state._heap.frame(state, (local_t2p_l459_f025a8fe43_0, local_t2p_l460_9b507ad7c4_1, local_t2p_l461_2459c399db_2, local_t2p_l462_8dbc4a143e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l462_8dbc4a143e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("window_5835")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("window")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_6, value_7, value_8, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l462_8dbc4a143e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("document_5868")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("document")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_12, value_13, value_14, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l462_8dbc4a143e_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l459_f025a8fe43_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l460_9b507ad7c4_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l461_2459c399db_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                def value_25(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_5497_5533_5571__ae98400c2e(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_26 = capture0.get()
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture2.get()
                        value_31 = _Cell(value_30)
                        return value_25(value_27, value_29, value_31)
                    return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_5497_5533_5571__ae98400c2e, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_async_5497_5533_5571__ae98400c2e), (state, capture0, capture1, capture2,))
                value_32 = _roots.keep(value_25(value_20, value_22, value_24))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_33)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_2401_2747_2758__5acd6a066f = False
def fn_resource_0_mjs_t2p_async_2401_2747_2758__5acd6a066f(state, local_t2p_l564_efa1141083_0, local_t2p_l565_579a05e406_1, local_t2p_l566_9f1d9cc683_2, local_t2p_l567_87123bd059_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2747_2758__5acd6a066f"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2747_2758__5acd6a066f, unit_36522bb3f655, unit_a28d0c353178
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2747_2758__5acd6a066f:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_resource_0_mjs_t2p_async_2401_2747_2758__5acd6a066f = True
    with state._heap.frame(state, (local_t2p_l564_efa1141083_0, local_t2p_l565_579a05e406_1, local_t2p_l566_9f1d9cc683_2, local_t2p_l567_87123bd059_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l567_87123bd059_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("descriptors_2747")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l567_87123bd059_3.get()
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
                value_13 = local_t2p_l567_87123bd059_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l564_efa1141083_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l565_579a05e406_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l566_9f1d9cc683_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_36522bb3f655.fn_resource_0_mjs_t2p_async_2401_2873_2921__d3830a881a(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_async_2401_2873_2921__d3830a881a, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_async_2401_2873_2921__d3830a881a), (state, capture0, capture1, capture2,))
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

_linked_fn_resource_0_mjs_t2p_async_2401_2571_2645__302bcf4fdb = False
def fn_resource_0_mjs_t2p_async_2401_2571_2645__302bcf4fdb(state, local_t2p_l628_7e537a3793_0, local_t2p_l629_84820646ce_1, local_t2p_l630_3cf3c6f06c_2, local_t2p_l631_a651988f89_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2571_2645__302bcf4fdb"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2571_2645__302bcf4fdb, unit_05b0e11c6767, unit_4d89f1d7a209, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2571_2645__302bcf4fdb:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_2401_2571_2645__302bcf4fdb = True
    with state._heap.frame(state, (local_t2p_l628_7e537a3793_0, local_t2p_l629_84820646ce_1, local_t2p_l630_3cf3c6f06c_2, local_t2p_l631_a651988f89_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l631_a651988f89_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("Error")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_11 = _Cell("JSON")
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell(True)
                                _stmt_stack[-1].append(value_12)
                                value_13 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_11, value_12)
                                _stmt_stack[-1].append(value_13)
                                local_t2p_l632_8be0073996_13 = value_13
                                _roots.scopes[-1].append(local_t2p_l632_8be0073996_13)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l632_8be0073996_13
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = "stringify"
                                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_17,))
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_16, value_19)
                                _stmt_stack[-1].append(value_20)
                                local_t2p_l633_e0a42c7c9f_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l633_e0a42c7c9f_20)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_22 = local_t2p_l632_8be0073996_13
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = local_t2p_l633_e0a42c7c9f_20
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_23, value_25)
                                _stmt_stack[-1].append(value_26)
                                local_t2p_l634_a026369f9e_26 = value_26
                                _roots.scopes[-1].append(local_t2p_l634_a026369f9e_26)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = local_t2p_l634_a026369f9e_26
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l632_8be0073996_13
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l633_e0a42c7c9f_20
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_34 = local_t2p_l631_a651988f89_3.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell("name_2497")
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_35, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _roots.keep(_Vector([value_38], 1))
                                    local_t2p_l635_82f0ee5a18_39 = _roots.bind(_Cell(value_39))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_41 = _roots.keep(local_t2p_l635_82f0ee5a18_39)
                                value_42 = value_41
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_29, value_31, value_33, value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = value_44
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_46)
                        value_48 = value_47 + " is reserved or already exists"
                        value_49 = "binding " + value_48
                        value_50 = value_49
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _roots.keep(_Vector([value_52], 1))
                        local_t2p_l636_6650c94c34_53 = _roots.bind(_Cell(value_53))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = _roots.keep(local_t2p_l636_6650c94c34_53)
                    value_56 = value_55
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_10, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l631_a651988f89_3.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l628_7e537a3793_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l629_84820646ce_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l630_3cf3c6f06c_2.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                def value_69(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_05b0e11c6767.fn_resource_0_mjs_t2p_async_2401_2565_2646__e7e531e4aa(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_70 = capture0.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture1.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture2.get()
                        value_75 = _Cell(value_74)
                        return value_69(value_71, value_73, value_75)
                    return _Function(unit_05b0e11c6767.fn_resource_0_mjs_t2p_async_2401_2565_2646__e7e531e4aa, invoke, clone, state._function_code(unit_05b0e11c6767.fn_resource_0_mjs_t2p_async_2401_2565_2646__e7e531e4aa), (state, capture0, capture1, capture2,))
                value_76 = _roots.keep(value_69(value_64, value_66, value_68))
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_62, value_77)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_2401_2487_2646__70940782f0 = False
def fn_resource_0_mjs_t2p_async_2401_2487_2646__70940782f0(state, local_t2p_l674_d1ce2788bf_0, local_t2p_l675_4094721b58_1, local_t2p_l676_0cbaeab165_2, local_t2p_l677_94601467aa_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_2401_2487_2646__70940782f0"
    global _linked_fn_resource_0_mjs_t2p_async_2401_2487_2646__70940782f0, unit_36522bb3f655, unit_a28d0c353178, unit_e54da5a4103e
    if not _linked_fn_resource_0_mjs_t2p_async_2401_2487_2646__70940782f0:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        _linked_fn_resource_0_mjs_t2p_async_2401_2487_2646__70940782f0 = True
    with state._heap.frame(state, (local_t2p_l674_d1ce2788bf_0, local_t2p_l675_4094721b58_1, local_t2p_l676_0cbaeab165_2, local_t2p_l677_94601467aa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l677_94601467aa_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l677_94601467aa_3.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l674_d1ce2788bf_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l675_4094721b58_1.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l676_0cbaeab165_2.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        def value_16(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_e54da5a4103e.fn_resource_0_mjs_t2p_async_2401_2487_2646__6855ab4b00(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_17 = capture0.get()
                                value_18 = _Cell(value_17)
                                value_19 = capture1.get()
                                value_20 = _Cell(value_19)
                                value_21 = capture2.get()
                                value_22 = _Cell(value_21)
                                return value_16(value_18, value_20, value_22)
                            return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_async_2401_2487_2646__6855ab4b00, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_async_2401_2487_2646__6855ab4b00), (state, capture0, capture1, capture2,))
                        value_23 = _roots.keep(value_16(value_11, value_13, value_15))
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_26 = local_t2p_l677_94601467aa_3.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l674_d1ce2788bf_0.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l675_4094721b58_1.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l676_0cbaeab165_2.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        def value_34(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_36522bb3f655.fn_resource_0_mjs_t2p_async_2401_2649_2682__d8abbb3237(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_35 = capture0.get()
                                value_36 = _Cell(value_35)
                                value_37 = capture1.get()
                                value_38 = _Cell(value_37)
                                value_39 = capture2.get()
                                value_40 = _Cell(value_39)
                                return value_34(value_36, value_38, value_40)
                            return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_async_2401_2649_2682__d8abbb3237, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_async_2401_2649_2682__d8abbb3237), (state, capture0, capture1, capture2,))
                        value_41 = _roots.keep(value_34(value_29, value_31, value_33))
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_42)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_3134_3274_3311__a5d9882f9b = False
def fn_resource_0_mjs_t2p_async_3134_3274_3311__a5d9882f9b(state, local_t2p_l946_98d75d0a2a_0, local_t2p_l947_dfaeb78d22_1, local_t2p_l948_6a49b6293e_2, local_t2p_l949_8b2ab5495f_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3274_3311__a5d9882f9b"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3274_3311__a5d9882f9b, unit_0f7ae018257e, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3274_3311__a5d9882f9b:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_8 as unit_0f7ae018257e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_async_3134_3274_3311__a5d9882f9b = True
    with state._heap.frame(state, (local_t2p_l946_98d75d0a2a_0, local_t2p_l947_dfaeb78d22_1, local_t2p_l948_6a49b6293e_2, local_t2p_l949_8b2ab5495f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l949_8b2ab5495f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l949_8b2ab5495f_3.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l950_7de07bd2bf_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l950_7de07bd2bf_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l950_7de07bd2bf_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "executionError"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l951_11288e5c97_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l951_11288e5c97_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l950_7de07bd2bf_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l951_11288e5c97_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l952_472874aa9d_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l952_472874aa9d_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l952_472874aa9d_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l950_7de07bd2bf_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l951_11288e5c97_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l949_8b2ab5495f_3.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("script_3142")
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_31, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("url")
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_34, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l949_8b2ab5495f_3.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell("cause_3261")
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_39, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _roots.keep(_Vector([value_37, value_42], 2))
                            local_t2p_l953_200146000a_43 = _roots.bind(_Cell(value_43))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_45 = _roots.keep(local_t2p_l953_200146000a_43)
                        value_46 = value_45
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = value_48
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l949_8b2ab5495f_3.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l946_98d75d0a2a_0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l947_dfaeb78d22_1.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l948_6a49b6293e_2.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                def value_60(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_0f7ae018257e.fn_resource_0_mjs_t2p_async_3134_3268_3311__2c10919425(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_61 = capture0.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture1.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture2.get()
                        value_66 = _Cell(value_65)
                        return value_60(value_62, value_64, value_66)
                    return _Function(unit_0f7ae018257e.fn_resource_0_mjs_t2p_async_3134_3268_3311__2c10919425, invoke, clone, state._function_code(unit_0f7ae018257e.fn_resource_0_mjs_t2p_async_3134_3268_3311__2c10919425), (state, capture0, capture1, capture2,))
                value_67 = _roots.keep(value_60(value_55, value_57, value_59))
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_53, value_68)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_async_3134_3142_3148__caa959a28b = False
def fn_resource_0_mjs_t2p_async_3134_3142_3148__caa959a28b(state, local_t2p_l996_fe74c5e2ac_0, local_t2p_l997_2b492acdb8_1, local_t2p_l998_cf72a4614e_2, local_t2p_l999_3cd42adecc_3) -> None:
    "Generated function: fn_resource_0_mjs_t2p_async_3134_3142_3148__caa959a28b"
    global _linked_fn_resource_0_mjs_t2p_async_3134_3142_3148__caa959a28b, unit_a28d0c353178, unit_ad0ba3e4a0c1
    if not _linked_fn_resource_0_mjs_t2p_async_3134_3142_3148__caa959a28b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        _linked_fn_resource_0_mjs_t2p_async_3134_3142_3148__caa959a28b = True
    with state._heap.frame(state, (local_t2p_l996_fe74c5e2ac_0, local_t2p_l997_2b492acdb8_1, local_t2p_l998_cf72a4614e_2, local_t2p_l999_3cd42adecc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l999_3cd42adecc_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("script_3142")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l999_3cd42adecc_3.get()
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
                value_13 = local_t2p_l999_3cd42adecc_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l996_fe74c5e2ac_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l997_2b492acdb8_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l998_cf72a4614e_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_3134_3149_4346__483a186b48(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _Cell(value_22)
                        value_24 = capture1.get()
                        value_25 = _Cell(value_24)
                        value_26 = capture2.get()
                        value_27 = _Cell(value_26)
                        return value_21(value_23, value_25, value_27)
                    return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_3134_3149_4346__483a186b48, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_async_3134_3149_4346__483a186b48), (state, capture0, capture1, capture2,))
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

_linked_fn_resource_0_mjs_t2p_call_4692____9330498e95 = False
def fn_resource_0_mjs_t2p_call_4692____9330498e95(state, local_t2p_l1067_c3e4b71e2a_0, local_t2p_l1068_9c6f4a6a20_1, local_t2p_l1069_35e641afb9_2, local_t2p_l1070_222e61ecf2_3, local_t2p_l1071_f0f9021633_4):
    "Generated function: fn_resource_0_mjs_t2p_call_4692____9330498e95"
    global _linked_fn_resource_0_mjs_t2p_call_4692____9330498e95, unit_6f581fc356f0
    if not _linked_fn_resource_0_mjs_t2p_call_4692____9330498e95:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        _linked_fn_resource_0_mjs_t2p_call_4692____9330498e95 = True
    with state._heap.frame(state, (local_t2p_l1067_c3e4b71e2a_0, local_t2p_l1068_9c6f4a6a20_1, local_t2p_l1069_35e641afb9_2, local_t2p_l1070_222e61ecf2_3, local_t2p_l1071_f0f9021633_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1067_c3e4b71e2a_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1068_9c6f4a6a20_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1069_35e641afb9_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1070_222e61ecf2_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_6f581fc356f0.fn_resource_0_mjs_t2p_method_4692____654f62a3b2(state, value_7, value_9, value_11, value_13)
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

_linked_fn_resource_0_mjs_t2p_method_5158____ef210e0fce = False
def fn_resource_0_mjs_t2p_method_5158____ef210e0fce(state, local_t2p_l1092_b1d9b8ff39_0, local_t2p_l1093_c475a4fb51_1, local_t2p_l1094_94c0690383_2, local_t2p_l1095_baf5403672_3, local_t2p_l1096_5d05e007d6_4, local_t2p_l1097_e0f447ecb2_5):
    "Generated function: fn_resource_0_mjs_t2p_method_5158____ef210e0fce"
    global _linked_fn_resource_0_mjs_t2p_method_5158____ef210e0fce, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_method_5158____ef210e0fce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_method_5158____ef210e0fce = True
    with state._heap.frame(state, (local_t2p_l1092_b1d9b8ff39_0, local_t2p_l1093_c475a4fb51_1, local_t2p_l1094_94c0690383_2, local_t2p_l1095_baf5403672_3, local_t2p_l1096_5d05e007d6_4, local_t2p_l1097_e0f447ecb2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1093_c475a4fb51_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("ScriptRealmError")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                _stmt_stack[-1].append(value_14)
                                local_t2p_l1098_5d247c8d0c_14 = value_14
                                _roots.scopes[-1].append(local_t2p_l1098_5d247c8d0c_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_16 = local_t2p_l1098_5d247c8d0c_14
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell("stage")
                                _stmt_stack[-1].append(value_18)
                                value_19 = "execute"
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_19,))
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_17, value_18, value_21)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l1098_5d247c8d0c_14
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell("realmId")
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l1095_baf5403672_3.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell("id")
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_27, value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_24, value_25, value_30)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l1098_5d247c8d0c_14
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell("url")
                                _stmt_stack[-1].append(value_34)
                                value_35 = local_t2p_l1096_5d05e007d6_4.get()
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_33, value_34, value_36)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l1098_5d247c8d0c_14
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell("message")
                                _stmt_stack[-1].append(value_40)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_41 = _Cell("JSON")
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = _Cell(True)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_41, value_42)
                                        _stmt_stack[-1].append(value_43)
                                        local_t2p_l1099_8ad209721c_43 = value_43
                                        _roots.scopes[-1].append(local_t2p_l1099_8ad209721c_43)
                                    with _roots.heap.statement_context:
                                        value_45 = local_t2p_l1099_8ad209721c_43
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = "stringify"
                                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_47,))
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = _Cell(value_48)
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_46, value_49)
                                        _stmt_stack[-1].append(value_50)
                                        local_t2p_l1100_f951e1fb31_50 = value_50
                                        _roots.scopes[-1].append(local_t2p_l1100_f951e1fb31_50)
                                    with _roots.heap.statement_context:
                                        value_52 = local_t2p_l1099_8ad209721c_43
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = local_t2p_l1100_f951e1fb31_50
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_53, value_55)
                                        _stmt_stack[-1].append(value_56)
                                        local_t2p_l1101_34f40f1705_56 = value_56
                                        _roots.scopes[-1].append(local_t2p_l1101_34f40f1705_56)
                                    value_58 = local_t2p_l1101_34f40f1705_56
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = local_t2p_l1099_8ad209721c_43
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = local_t2p_l1100_f951e1fb31_50
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_64 = local_t2p_l1096_5d05e007d6_4.get()
                                            value_65 = _Cell(value_64)
                                            value_66 = _Vector([value_65], 1)
                                            local_t2p_l1102_f3c56e2d52_66 = _roots.bind(_Cell(value_66))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_68 = _roots.keep(local_t2p_l1102_f3c56e2d52_66)
                                        value_69 = value_68
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_59, value_61, value_63, value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = value_71
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_73)
                                value_75 = "script-realms: could not execute " + value_74
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_76 = _Cell("JSON")
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = _Cell(True)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_76, value_77)
                                        _stmt_stack[-1].append(value_78)
                                        local_t2p_l1103_a74c1398dc_78 = value_78
                                        _roots.scopes[-1].append(local_t2p_l1103_a74c1398dc_78)
                                    with _roots.heap.statement_context:
                                        value_80 = local_t2p_l1103_a74c1398dc_78
                                        value_81 = _Cell(value_80)
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = "stringify"
                                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_82,))
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = _Cell(value_83)
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_81, value_84)
                                        _stmt_stack[-1].append(value_85)
                                        local_t2p_l1104_b2e9ccb814_85 = value_85
                                        _roots.scopes[-1].append(local_t2p_l1104_b2e9ccb814_85)
                                    with _roots.heap.statement_context:
                                        value_87 = local_t2p_l1103_a74c1398dc_78
                                        value_88 = _Cell(value_87)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = local_t2p_l1104_b2e9ccb814_85
                                        value_90 = _Cell(value_89)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_88, value_90)
                                        _stmt_stack[-1].append(value_91)
                                        local_t2p_l1105_9b84fb5548_91 = value_91
                                        _roots.scopes[-1].append(local_t2p_l1105_9b84fb5548_91)
                                    value_93 = local_t2p_l1105_9b84fb5548_91
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = local_t2p_l1103_a74c1398dc_78
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = local_t2p_l1104_b2e9ccb814_85
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_99 = local_t2p_l1095_baf5403672_3.get()
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = _Cell(value_99)
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = _Cell("id")
                                            _stmt_stack[-1].append(value_101)
                                            value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_100, value_101)
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = _Cell(value_102)
                                            _stmt_stack[-1].append(value_103)
                                            value_104 = _roots.keep(_Vector([value_103], 1))
                                            local_t2p_l1106_9c8d00aa3c_104 = _roots.bind(_Cell(value_104))
                                        value_106 = _roots.keep(local_t2p_l1106_9c8d00aa3c_104)
                                        value_107 = value_106
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_94, value_96, value_98, value_108)
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = value_109
                                value_111 = _Cell(value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_129792__9c1b5a4884(state, value_111)
                                value_113 = value_112 + ""
                                value_114 = " in " + value_113
                                value_115 = value_75 + value_114
                                value_116 = value_115
                                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_116,))
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_39, value_40, value_118)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_120 = local_t2p_l1098_5d247c8d0c_14
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell("cause")
                                _stmt_stack[-1].append(value_122)
                                value_123 = local_t2p_l1097_e0f447ecb2_5.get()
                                _stmt_stack[-1].append(value_123)
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_121, value_122, value_124)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_126 = local_t2p_l1098_5d247c8d0c_14
                            value_127 = value_126
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = _roots.keep(_Vector([value_128], 1))
                        local_t2p_l1107_9cec19b6df_129 = _roots.bind(_Cell(value_129))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_131 = _roots.keep(local_t2p_l1107_9cec19b6df_129)
                    value_132 = value_131
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_13, value_133)
                _stmt_stack[-1].append(value_134)
                _roots.operands[0].append(value_134)
                return value_134
            except (_Return, _Thrown) as _stmt_error:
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
                value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_135)
                return value_135
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_17491____9bb303e655 = False
def fn_resource_0_mjs_t2p_call_17491____9bb303e655(state, local_t2p_l2488_bd340704ae_0, local_t2p_l2489_cb340ed380_1, local_t2p_l2490_26289bbcad_2, local_t2p_l2491_5427362200_3, local_t2p_l2492_b9faeb7ac9_4, local_t2p_l2493_7c5d8d9b30_5, local_t2p_l2494_0722de456a_6):
    "Generated function: fn_resource_0_mjs_t2p_call_17491____9bb303e655"
    global _linked_fn_resource_0_mjs_t2p_call_17491____9bb303e655, unit_05b0e11c6767
    if not _linked_fn_resource_0_mjs_t2p_call_17491____9bb303e655:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_9 as unit_05b0e11c6767
        _linked_fn_resource_0_mjs_t2p_call_17491____9bb303e655 = True
    with state._heap.frame(state, (local_t2p_l2488_bd340704ae_0, local_t2p_l2489_cb340ed380_1, local_t2p_l2490_26289bbcad_2, local_t2p_l2491_5427362200_3, local_t2p_l2492_b9faeb7ac9_4, local_t2p_l2493_7c5d8d9b30_5, local_t2p_l2494_0722de456a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2488_bd340704ae_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2489_cb340ed380_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2490_26289bbcad_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2494_0722de456a_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2491_5427362200_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2492_b9faeb7ac9_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_05b0e11c6767.fn_resource_0_mjs_t2p_fn_17491____c8dadab322(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_resource_0_mjs_t2p_call_17811____3456d7ba22 = False
def fn_resource_0_mjs_t2p_call_17811____3456d7ba22(state, local_t2p_l2562_38437dc815_0, local_t2p_l2563_945700f8cb_1, local_t2p_l2564_b16b5e73f4_2, local_t2p_l2565_90f0dea003_3, local_t2p_l2566_a0bd36453a_4):
    "Generated function: fn_resource_0_mjs_t2p_call_17811____3456d7ba22"
    global _linked_fn_resource_0_mjs_t2p_call_17811____3456d7ba22, unit_8bbb157562b1, unit_e8a5ae1c6959
    if not _linked_fn_resource_0_mjs_t2p_call_17811____3456d7ba22:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        _linked_fn_resource_0_mjs_t2p_call_17811____3456d7ba22 = True
    with state._heap.frame(state, (local_t2p_l2562_38437dc815_0, local_t2p_l2563_945700f8cb_1, local_t2p_l2564_b16b5e73f4_2, local_t2p_l2565_90f0dea003_3, local_t2p_l2566_a0bd36453a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2562_38437dc815_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2563_945700f8cb_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2564_b16b5e73f4_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2565_90f0dea003_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2566_a0bd36453a_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2566_a0bd36453a_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l2566_a0bd36453a_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_method_17811____27c53ab9bd(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_19136____f39a34485a = False
def fn_resource_0_mjs_t2p_call_19136____f39a34485a(state, local_t2p_l2758_f5d91774b8_0, local_t2p_l2759_472d1a6e05_1, local_t2p_l2760_3893f0115c_2, local_t2p_l2761_29827b4a27_3, local_t2p_l2762_59a0f9d829_4):
    "Generated function: fn_resource_0_mjs_t2p_call_19136____f39a34485a"
    global _linked_fn_resource_0_mjs_t2p_call_19136____f39a34485a, unit_8bbb157562b1, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_call_19136____f39a34485a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_call_19136____f39a34485a = True
    with state._heap.frame(state, (local_t2p_l2758_f5d91774b8_0, local_t2p_l2759_472d1a6e05_1, local_t2p_l2760_3893f0115c_2, local_t2p_l2761_29827b4a27_3, local_t2p_l2762_59a0f9d829_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2758_f5d91774b8_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2759_472d1a6e05_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2760_3893f0115c_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2761_29827b4a27_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2762_59a0f9d829_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a75de213592d.fn_resource_0_mjs_t2p_method_19136____c32d541042(state, value_7, value_9, value_11, value_13, value_18)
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
