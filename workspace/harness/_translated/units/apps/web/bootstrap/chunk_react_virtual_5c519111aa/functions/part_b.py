# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_virtual_mjs_t2p_top_1____dba3f616ee = False
def fn_chunk_react_virtual_mjs_t2p_top_1____dba3f616ee(state) -> None:
    "Generated function: fn_chunk_react_virtual_mjs_t2p_top_1____dba3f616ee"
    global _linked_fn_chunk_react_virtual_mjs_t2p_top_1____dba3f616ee, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e4a160effbf3, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_top_1____dba3f616ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_top_1____dba3f616ee = True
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
                                    value_32 = "@deepseek-ai/dsh-client-ui-react"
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
                                    value_38 = _Cell("chunk")
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = "client.react-virtual.js"
                                    value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_37, value_38, value_41)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l4_683efe3e44_27
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell("deps")
                                    _stmt_stack[-1].append(value_45)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_46 = "./client.rolldown-runtime.js"
                                            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                                            value_48 = _Cell(value_47)
                                            value_49 = "./client.react.js"
                                            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                                            value_51 = _Cell(value_50)
                                            value_52 = "./client.react-dom.js"
                                            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                            value_54 = _Cell(value_53)
                                            value_55 = _Vector([value_48, value_51, value_54], 3)
                                            local_t2p_l5_b0cb50bf84_55 = _roots.bind(_Cell(value_55))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_57 = _roots.keep(local_t2p_l5_b0cb50bf84_55)
                                        value_58 = value_57
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_44, value_45, value_61)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_63 = local_t2p_l4_683efe3e44_27
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell("factory")
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell("factory")
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell("require=>{var module={exports:{}};var exports=module.exports;const require_rolldown_runtime=require(\"./client.rolldown-runtime.js\");let react=require(\"./client.react.js\");react=require_rolldown_runtime.r(react,1);let react_dom=require(\"./client.react-dom.js\");function createLazyMeasurementsView(count,flat,getItemKey){const cache=new Array(count);return new Proxy(cache,{get(target,prop,receiver){if(typeof prop===`string`){const c=prop.charCodeAt(0);if(c>=48&&c<=57){const i=+prop;if(Number.isInteger(i)&&i>=0&&i<count){let v=target[i];if(!v){const s=flat[i*2];v=target[i]={index:i,key:getItemKey(i),start:s,size:flat[i*2+1],end:s+flat[i*2+1],lane:0}}return v}}if(prop===`length`)return count}return Reflect.get(target,prop,receiver)}})}function memo(getDeps,fn,opts){let deps=opts.initialDeps??[];let result;let isInitial=true;function memoizedFunction(){const newDeps=getDeps();if(!(newDeps.length!==deps.length||newDeps.some((dep,index)=>deps[index]!==dep)))return result;deps=newDeps;result=fn(...newDeps);if((opts==null?void 0:opts.onChange)&&!(isInitial&&opts.skipInitialOnChange))opts.onChange(result);isInitial=false;return result}memoizedFunction.updateDeps=newDeps=>{deps=newDeps};return memoizedFunction}function notUndefined(value,msg){if(value===void 0)throw new Error(`Unexpected undefined${msg?`: ${msg}`:``}`);else return value}const approxEqual=(a,b)=>Math.abs(a-b)<1.01;const debounce=(targetWindow,fn,ms)=>{let timeoutId;return Object.assign(function(...args){targetWindow.clearTimeout(timeoutId);timeoutId=targetWindow.setTimeout(()=>fn.apply(this,args),ms)},{cancel:()=>{targetWindow.clearTimeout(timeoutId)}})};let _isIOSResult;const isIOSWebKit=()=>{if(_isIOSResult!==void 0)return _isIOSResult;if(typeof navigator===`undefined`)return _isIOSResult=false;if(/iP(hone|od|ad)/.test(navigator.userAgent))return _isIOSResult=true;const mtp=navigator.maxTouchPoints;return _isIOSResult=navigator.platform===`MacIntel`&&mtp!==void 0&&mtp>0};const _resetIOSDetectionForTests=()=>{_isIOSResult=void 0};const getRect=element=>{const{offsetWidth,offsetHeight}=element;return{width:offsetWidth,height:offsetHeight}};const defaultKeyExtractor=index=>index;const defaultRangeExtractor=range=>{const start=Math.max(range.startIndex-range.overscan,0);const len=Math.min(range.endIndex+range.overscan,range.count-1)-start+1;const arr=new Array(len);for(let i=0;i<len;i++)arr[i]=start+i;return arr};const observeElementRect=(instance,cb)=>{const element=instance.scrollElement;if(!element)return;const targetWindow=instance.targetWindow;if(!targetWindow)return;const handler=rect=>{const{width,height}=rect;cb({width:Math.round(width),height:Math.round(height)})};handler(getRect(element));if(!targetWindow.ResizeObserver)return()=>{};const observer=new targetWindow.ResizeObserver(entries=>{const run=()=>{const entry=entries[0];if(entry==null?void 0:entry.borderBoxSize){const box=entry.borderBoxSize[0];if(box){handler({width:box.inlineSize,height:box.blockSize});return}}handler(getRect(element))};instance.options.useAnimationFrameWithResizeObserver?requestAnimationFrame(run):run()});observer.observe(element,{box:`border-box`});return()=>{observer.unobserve(element)}};const addEventListenerOptions={passive:true};const observeWindowRect=(instance,cb)=>{const element=instance.scrollElement;if(!element)return;const handler=()=>{cb({width:element.innerWidth,height:element.innerHeight})};handler();element.addEventListener(`resize`,handler,addEventListenerOptions);return()=>{element.removeEventListener(`resize`,handler)}};const supportsScrollend=typeof window==`undefined`?true:`onscrollend`in window;const observeOffset=(instance,cb,readOffset)=>{const element=instance.scrollElement;if(!element)return;const targetWindow=instance.targetWindow;if(!targetWindow)return;const registerScrollendEvent=instance.options.useScrollendEvent&&supportsScrollend;let offset=0;const fallback=registerScrollendEvent?null:debounce(targetWindow,()=>cb(offset,false),instance.options.isScrollingResetDelay);const createHandler=isScrolling=>()=>{offset=readOffset(element);fallback?.();cb(offset,isScrolling)};const handler=createHandler(true);const endHandler=createHandler(false);element.addEventListener(`scroll`,handler,addEventListenerOptions);if(registerScrollendEvent)element.addEventListener(`scrollend`,endHandler,addEventListenerOptions);return()=>{element.removeEventListener(`scroll`,handler);if(registerScrollendEvent)element.removeEventListener(`scrollend`,endHandler);fallback?.cancel()}};const observeElementOffset=(instance,cb)=>observeOffset(instance,cb,el=>{const{horizontal,isRtl}=instance.options;return horizontal?el.scrollLeft*(isRtl&&-1||1):el.scrollTop});const observeWindowOffset=(instance,cb)=>observeOffset(instance,cb,win=>instance.options.horizontal?win.scrollX:win.scrollY);const measureElement=(element,entry,instance)=>{if(instance.options.useCachedMeasurements){const index=instance.indexFromElement(element);const key=instance.options.getItemKey(index);return instance.itemSizeCache.get(key)??instance.options.estimateSize(index)}if(entry==null?void 0:entry.borderBoxSize){const box=entry.borderBoxSize[0];if(box)return Math.round(box[instance.options.horizontal?`inlineSize`:`blockSize`])}if(!entry){const index=instance.indexFromElement(element);const key=instance.options.getItemKey(index);const cachedSize=instance.itemSizeCache.get(key);if(cachedSize!==void 0)return cachedSize}return element[instance.options.horizontal?`offsetWidth`:`offsetHeight`]};const scrollWithAdjustments=(offset,{adjustments=0,behavior},instance)=>{var _a,_b;(_b=(_a=instance.scrollElement)==null?void 0:_a.scrollTo)==null||_b.call(_a,{[instance.options.horizontal?`left`:`top`]:offset+adjustments,behavior})};const windowScroll=scrollWithAdjustments;const elementScroll=scrollWithAdjustments;var Virtualizer=class{constructor(opts){this.unsubs=[];this.scrollElement=null;this.targetWindow=null;this.isScrolling=false;this.scrollState=null;this.measurementsCache=[];this._flatMeasurements=null;this.itemSizeCache=new Map;this.itemSizeCacheVersion=0;this.laneAssignments=new Map;this.pendingMin=null;this.prevLanes=void 0;this.lanesChangedFlag=false;this.lanesSettling=false;this.pendingScrollAnchor=null;this.scrollRect=null;this.scrollOffset=null;this.scrollDirection=null;this.scrollAdjustments=0;this._iosDeferredAdjustment=0;this._iosTouching=false;this._iosJustTouchEnded=false;this._iosTouchEndTimerId=null;this._intendedScrollOffset=null;this.elementsCache=new Map;this.now=()=>{var _a,_b,_c;return((_c=(_b=(_a=this.targetWindow)==null?void 0:_a.performance)==null?void 0:_b.now)==null?void 0:_c.call(_b))??Date.now()};this.observer=(()=>{let _ro=null;const get=()=>{if(_ro)return _ro;if(!this.targetWindow||!this.targetWindow.ResizeObserver)return null;return _ro=new this.targetWindow.ResizeObserver(entries=>{entries.forEach(entry=>{const run=()=>{const node=entry.target;const index=this.indexFromElement(node);if(!node.isConnected){this.observer.unobserve(node);for(const[cacheKey,cachedNode]of this.elementsCache)if(cachedNode===node){this.elementsCache.delete(cacheKey);break}return}if(!this.isIndexInRange(index))return;if(this.shouldMeasureDuringScroll(index))this.resizeItem(index,this.options.measureElement(node,entry,this))};this.options.useAnimationFrameWithResizeObserver?requestAnimationFrame(run):run()})})};return{disconnect:()=>{var _a;(_a=get())==null||_a.disconnect();_ro=null},observe:target=>{var _a;return(_a=get())==null?void 0:_a.observe(target,{box:`border-box`})},unobserve:target=>{var _a;return(_a=get())==null?void 0:_a.unobserve(target)}}})();this.range=null;this.setOptions=opts2=>{var _a,_b;const merged={debug:false,initialOffset:0,overscan:1,paddingStart:0,paddingEnd:0,scrollPaddingStart:0,scrollPaddingEnd:0,horizontal:false,getItemKey:defaultKeyExtractor,rangeExtractor:defaultRangeExtractor,onChange:()=>{},measureElement,initialRect:{width:0,height:0},scrollMargin:0,gap:0,indexAttribute:`data-index`,initialMeasurementsCache:[],lanes:1,anchorTo:`start`,followOnAppend:false,scrollEndThreshold:1,isScrollingResetDelay:150,enabled:true,isRtl:false,useScrollendEvent:false,useAnimationFrameWithResizeObserver:false,laneAssignmentMode:`estimate`,useCachedMeasurements:false};for(const key in opts2){const v=opts2[key];if(v!==void 0)merged[key]=v}const prevOptions=this.options;let anchor=null;let followOnAppend=null;let edgeKeysChanged=false;if(prevOptions!==void 0&&prevOptions.enabled&&merged.enabled&&merged.anchorTo===`end`&&this.scrollElement!==null){const prevCount=prevOptions.count;const nextCount=merged.count;const measurements=this.getMeasurements();const prevFirstKey=prevCount>0?((_a=measurements[0])==null?void 0:_a.key)??prevOptions.getItemKey(0):null;const prevLastKey=prevCount>0?((_b=measurements[prevCount-1])==null?void 0:_b.key)??prevOptions.getItemKey(prevCount-1):null;if(nextCount!==prevCount||prevCount>0&&nextCount>0&&(merged.getItemKey(0)!==prevFirstKey||merged.getItemKey(nextCount-1)!==prevLastKey)){edgeKeysChanged=true;const item=prevCount>0?this.getVirtualItemForOffset(this.getScrollOffset())??measurements[0]:null;if(item)anchor=[item.key,this.getScrollOffset()-item.start];const behavior=merged.followOnAppend===true?`auto`:merged.followOnAppend||null;if(behavior&&nextCount>prevCount&&this.isAtEnd(prevOptions.scrollEndThreshold)&&(prevCount===0||merged.getItemKey(nextCount-1)!==prevLastKey))followOnAppend=behavior}}this.options=merged;if(edgeKeysChanged){this.pendingMin=0;this.itemSizeCacheVersion++}let anchorResolved=false;let anchorDelta=0;if(anchor&&this.scrollOffset!==null){const[anchorKey,anchorOffset]=anchor;const newMeasurements=this.getMeasurements();const{count,getItemKey}=this.options;let idx=0;while(idx<count&&getItemKey(idx)!==anchorKey)idx++;if(idx<count){const anchorItem=newMeasurements[idx];if(anchorItem){const newOffset=Math.max(0,anchorItem.start+anchorOffset);if(newOffset!==this.scrollOffset){anchorDelta=newOffset-this.scrollOffset;this.scrollOffset=newOffset;anchorResolved=true}}}}if(anchorResolved||followOnAppend)this.pendingScrollAnchor=[anchorResolved?anchor[0]:null,anchorResolved?anchor[1]:0,followOnAppend,anchorDelta]};this.notify=sync=>{var _a,_b;(_b=(_a=this.options).onChange)==null||_b.call(_a,this,sync)};this.maybeNotify=memo(()=>{this.calculateRange();return[this.isScrolling,this.range?this.range.startIndex:null,this.range?this.range.endIndex:null]},isScrolling=>{this.notify(isScrolling)},{key:false,debug:()=>this.options.debug,initialDeps:[this.isScrolling,this.range?this.range.startIndex:null,this.range?this.range.endIndex:null]});this.cleanup=()=>{this.unsubs.filter(Boolean).forEach(d=>d());this.unsubs=[];this.observer.disconnect();if(this.rafId!=null&&this.targetWindow){this.targetWindow.cancelAnimationFrame(this.rafId);this.rafId=null}this.scrollState=null;this.isScrolling=false;this.scrollDirection=null;this._iosDeferredAdjustment=0;this._iosTouching=false;this._iosJustTouchEnded=false;this.scrollElement=null;this.targetWindow=null};this._didMount=()=>{return()=>{this.cleanup()}};this._willUpdate=()=>{var _a;const scrollElement=this.options.enabled?this.options.getScrollElement():null;if(this.scrollElement!==scrollElement){this.cleanup();if(!scrollElement){this.maybeNotify();return}this.scrollElement=scrollElement;if(this.scrollElement&&`ownerDocument`in this.scrollElement)this.targetWindow=this.scrollElement.ownerDocument.defaultView;else this.targetWindow=((_a=this.scrollElement)==null?void 0:_a.window)??null;this.elementsCache.forEach(cached=>{this.observer.observe(cached)});this.unsubs.push(this.options.observeElementRect(this,rect=>{this.scrollRect=rect;this.maybeNotify()}));this.unsubs.push(this.options.observeElementOffset(this,(offset,isScrolling)=>{if(isScrolling&&this._intendedScrollOffset===null&&offset===this.scrollOffset)return;if(this._intendedScrollOffset!==null&&Math.abs(offset-this._intendedScrollOffset)<1.5)offset=this._intendedScrollOffset;this._intendedScrollOffset=null;this.scrollAdjustments=0;const prevOffset=this.getScrollOffset();this.scrollDirection=isScrolling?prevOffset===offset?this.scrollDirection:prevOffset<offset?`forward`:`backward`:null;this.scrollOffset=offset;this.isScrolling=isScrolling;this._flushIosDeferredIfReady();if(this.scrollState)this.scheduleScrollReconcile();this.maybeNotify()}));if(`addEventListener`in this.scrollElement){const scrollEl=this.scrollElement;const onTouchStart=()=>{this._iosTouching=true;this._iosJustTouchEnded=false;if(this._iosTouchEndTimerId!==null&&this.targetWindow!=null){this.targetWindow.clearTimeout(this._iosTouchEndTimerId);this._iosTouchEndTimerId=null}};const onTouchEnd=()=>{this._iosTouching=false;if(!isIOSWebKit()||this.targetWindow==null)return;this._iosJustTouchEnded=true;this._iosTouchEndTimerId=this.targetWindow.setTimeout(()=>{this._iosJustTouchEnded=false;this._iosTouchEndTimerId=null;this._flushIosDeferredIfReady()},150)};scrollEl.addEventListener(`touchstart`,onTouchStart,addEventListenerOptions);scrollEl.addEventListener(`touchend`,onTouchEnd,addEventListenerOptions);this.unsubs.push(()=>{scrollEl.removeEventListener(`touchstart`,onTouchStart);scrollEl.removeEventListener(`touchend`,onTouchEnd);if(this._iosTouchEndTimerId!==null&&this.targetWindow!=null){this.targetWindow.clearTimeout(this._iosTouchEndTimerId);this._iosTouchEndTimerId=null}})}this._scrollToOffset(this.getScrollOffset(),{adjustments:void 0,behavior:void 0})}const anchor=this.pendingScrollAnchor;this.pendingScrollAnchor=null;if(anchor&&this.scrollElement&&this.options.enabled){const[key,_offset,followOnAppend,anchorDelta]=anchor;if(key!==null&&!followOnAppend)if(isIOSWebKit()&&(this.isScrolling||this._iosTouching||this._iosJustTouchEnded)){if(anchorDelta!==0)this._iosDeferredAdjustment+=anchorDelta}else this._scrollToOffset(this.getScrollOffset(),{adjustments:void 0,behavior:void 0});if(followOnAppend)this.scrollToEnd({behavior:followOnAppend})}};this._flushIosDeferredIfReady=()=>{if(this._iosDeferredAdjustment===0)return;if(this.isScrolling)return;if(this._iosTouching)return;if(this._iosJustTouchEnded)return;const cur=this.getScrollOffset();const max=this.getMaxScrollOffset();if(cur<0||cur>max)return;if(this._iosDeferredAdjustment<0&&cur>=max-1){this._iosDeferredAdjustment=0;return}const delta=this._iosDeferredAdjustment;this._iosDeferredAdjustment=0;this._scrollToOffset(cur,{adjustments:this.scrollAdjustments+=delta,behavior:void 0})};this.rafId=null;this.getSize=()=>{if(!this.options.enabled){this.scrollRect=null;return 0}this.scrollRect=this.scrollRect??this.options.initialRect;return this.scrollRect[this.options.horizontal?`width`:`height`]};this.getScrollOffset=()=>{if(!this.options.enabled){this.scrollOffset=null;return 0}this.scrollOffset=this.scrollOffset??(typeof this.options.initialOffset===`function`?this.options.initialOffset():this.options.initialOffset);return this.scrollOffset};this.getMeasurementOptions=memo(()=>[this.options.count,this.options.paddingStart,this.options.scrollMargin,this.options.getItemKey,this.options.enabled,this.options.lanes,this.options.laneAssignmentMode,this.options.gap],(count,paddingStart,scrollMargin,getItemKey,enabled,lanes,laneAssignmentMode,gap)=>{if(this.prevLanes!==void 0&&this.prevLanes!==lanes)this.lanesChangedFlag=true;this.prevLanes=lanes;this.pendingMin=null;return{count,paddingStart,scrollMargin,getItemKey,enabled,lanes,laneAssignmentMode,gap}},{key:false});this.isIndexInRange=index=>index>=0&&index<this.options.count;this.getMeasurements=memo(()=>[this.getMeasurementOptions(),this.itemSizeCacheVersion],({count,paddingStart,scrollMargin,getItemKey,enabled,lanes,laneAssignmentMode,gap},_itemSizeCacheVersion)=>{const itemSizeCache=this.itemSizeCache;if(!enabled){this.measurementsCache=[];this.itemSizeCache.clear();this.laneAssignments.clear();return[]}if(this.laneAssignments.size>count){for(const index of this.laneAssignments.keys())if(index>=count)this.laneAssignments.delete(index)}if(this.lanesChangedFlag){this.lanesChangedFlag=false;this.lanesSettling=true;this.measurementsCache=[];this.itemSizeCache.clear();this.laneAssignments.clear();this.pendingMin=null}if(this.measurementsCache.length===0&&!this.lanesSettling){this.measurementsCache=this.options.initialMeasurementsCache;this.measurementsCache.forEach(item=>{this.itemSizeCache.set(item.key,item.size)})}const min=this.lanesSettling?0:this.pendingMin??0;this.pendingMin=null;if(this.lanesSettling&&this.measurementsCache.length===count)this.lanesSettling=false;if(lanes===1){const need=count*2;let flat=this._flatMeasurements;if(!flat||flat.length<need){const next=new Float64Array(need);if(flat&&min>0)next.set(flat.subarray(0,min*2));flat=next;this._flatMeasurements=flat}let runningStart;if(min===0)runningStart=paddingStart+scrollMargin;else{const prevIdx=min-1;runningStart=flat[prevIdx*2]+flat[prevIdx*2+1]+gap}for(let i=min;i<count;i++){const key=getItemKey(i);const measuredSize=itemSizeCache.get(key);const size=typeof measuredSize===`number`?measuredSize:this.options.estimateSize(i);flat[i*2]=runningStart;flat[i*2+1]=size;runningStart+=size+gap}const view=createLazyMeasurementsView(count,flat,getItemKey);this.measurementsCache=view;return view}const measurements=this.measurementsCache.slice(0,min);const laneLastIndex=new Array(lanes).fill(void 0);const laneEnds=new Float64Array(lanes);let filledLanes=0;for(let m=0;m<min;m++){const item=measurements[m];if(item){if(laneLastIndex[item.lane]===void 0)filledLanes++;laneLastIndex[item.lane]=m;laneEnds[item.lane]=item.end}}for(let i=min;i<count;i++){const key=getItemKey(i);const cachedLane=this.laneAssignments.get(i);let lane;let start;const shouldCacheLane=laneAssignmentMode===`estimate`||itemSizeCache.has(key);if(cachedLane!==void 0&&this.options.lanes>1){lane=cachedLane;const prevIndex=laneLastIndex[lane];const prevInLane=prevIndex!==void 0?measurements[prevIndex]:void 0;start=prevInLane?prevInLane.end+gap:paddingStart+scrollMargin}else if(filledLanes===lanes){let bestLane=0;let bestEnd=laneEnds[0];let bestIdx=laneLastIndex[0];for(let l=1;l<lanes;l++){const e=laneEnds[l];if(e<bestEnd||e===bestEnd&&laneLastIndex[l]<bestIdx){bestLane=l;bestEnd=e;bestIdx=laneLastIndex[l]}}lane=bestLane;start=bestEnd+gap;if(shouldCacheLane)this.laneAssignments.set(i,lane)}else{lane=i%this.options.lanes;start=paddingStart+scrollMargin;if(shouldCacheLane)this.laneAssignments.set(i,lane)}const measuredSize=itemSizeCache.get(key);const size=typeof measuredSize===`number`?measuredSize:this.options.estimateSize(i);const end=start+size;measurements[i]={index:i,start,size,end,key,lane};if(laneLastIndex[lane]===void 0)filledLanes++;laneLastIndex[lane]=i;laneEnds[lane]=end}this.measurementsCache=measurements;return measurements},{key:false,debug:()=>this.options.debug});this.calculateRange=memo(()=>[this.getMeasurements(),this.getSize(),this.getScrollOffset(),this.options.lanes],(measurements,outerSize,scrollOffset,lanes)=>{if(measurements.length===0||outerSize===0){this.range=null;return null}this.range=calculateRangeImpl(measurements,outerSize,scrollOffset,lanes,lanes===1&&this._flatMeasurements!=null?this._flatMeasurements:null);return this.range},{key:false,debug:()=>this.options.debug});this.getVirtualIndexes=memo(()=>{let startIndex=null;let endIndex=null;const range=this.calculateRange();if(range){startIndex=range.startIndex;endIndex=range.endIndex}this.maybeNotify.updateDeps([this.isScrolling,startIndex,endIndex]);return[this.options.rangeExtractor,this.options.overscan,this.options.count,startIndex,endIndex]},(rangeExtractor,overscan,count,startIndex,endIndex)=>{return startIndex===null||endIndex===null?[]:rangeExtractor({startIndex,endIndex,overscan,count})},{key:false,debug:()=>this.options.debug});this.indexFromElement=node=>{const attributeName=this.options.indexAttribute;const indexStr=node.getAttribute(attributeName);if(!indexStr){console.warn(`Missing attribute name '${attributeName}={index}' on measured element.`);return-1}return parseInt(indexStr,10)};this.shouldMeasureDuringScroll=index=>{var _a;if(!this.scrollState||this.scrollState.behavior!==`smooth`)return true;const scrollIndex=this.scrollState.index??((_a=this.getVirtualItemForOffset(this.scrollState.lastTargetOffset))==null?void 0:_a.index);if(scrollIndex!==void 0&&this.range){const bufferSize=Math.max(this.options.overscan,Math.ceil((this.range.endIndex-this.range.startIndex)/2));const minIndex=Math.max(0,scrollIndex-bufferSize);const maxIndex=Math.min(this.options.count-1,scrollIndex+bufferSize);return index>=minIndex&&index<=maxIndex}return true};this.measureElement=node=>{if(!node){this.elementsCache.forEach((cached,key2)=>{if(!cached.isConnected){this.observer.unobserve(cached);this.elementsCache.delete(key2)}});return}const index=this.indexFromElement(node);if(!this.isIndexInRange(index))return;const key=this.options.getItemKey(index);const prevNode=this.elementsCache.get(key);if(prevNode!==node){if(prevNode)this.observer.unobserve(prevNode);this.observer.observe(node);this.elementsCache.set(key,node)}if((!this.isScrolling||this.scrollState)&&this.shouldMeasureDuringScroll(index))this.resizeItem(index,this.options.measureElement(node,void 0,this))};this.resizeItem=(index,size)=>{var _a,_b;if(!this.isIndexInRange(index))return;let cachedSize;let itemStart;let key;const flat=this._flatMeasurements;if(this.options.lanes===1&&flat!==null){key=this.options.getItemKey(index);itemStart=flat[index*2];cachedSize=flat[index*2+1]}else{const item=this.measurementsCache[index];if(!item)return;key=item.key;itemStart=item.start;cachedSize=item.size}const itemSize=this.itemSizeCache.get(key)??cachedSize;const delta=size-itemSize;if(delta!==0){const wasAtEnd=this.options.anchorTo===`end`&&((_a=this.scrollState)==null?void 0:_a.behavior)!==`smooth`&&this.getVirtualDistanceFromEnd()<=this.options.scrollEndThreshold;const prevTotalSize=wasAtEnd?this.getTotalSize():0;const scrollOffsetWithAdj=this.getScrollOffset()+this.scrollAdjustments;const defaultShouldAdjust=!this.itemSizeCache.has(key)?itemStart<scrollOffsetWithAdj:itemStart+itemSize<=scrollOffsetWithAdj&&this.scrollDirection!==`backward`;const shouldAdjustScroll=((_b=this.scrollState)==null?void 0:_b.behavior)!==`smooth`&&(this.shouldAdjustScrollPositionOnItemSizeChange!==void 0?this.shouldAdjustScrollPositionOnItemSizeChange(this.measurementsCache[index]??{index,key,start:itemStart,size:cachedSize,end:itemStart+cachedSize,lane:0},delta,this):defaultShouldAdjust);if(this.pendingMin===null||index<this.pendingMin)this.pendingMin=index;this.itemSizeCache.set(key,size);this.itemSizeCacheVersion++;let adjustedSync=false;if(wasAtEnd)adjustedSync=this.applyScrollAdjustment(this.getTotalSize()-prevTotalSize);else if(shouldAdjustScroll)adjustedSync=this.applyScrollAdjustment(delta);this.notify(adjustedSync)}};this.getVirtualItems=memo(()=>[this.getVirtualIndexes(),this.getMeasurements()],(indexes,measurements)=>{const virtualItems=[];for(let k=0,len=indexes.length;k<len;k++){const measurement=measurements[indexes[k]];virtualItems.push(measurement)}return virtualItems},{key:false,debug:()=>this.options.debug});this.getVirtualItemForOffset=offset=>{const measurements=this.getMeasurements();if(measurements.length===0)return;const flat=this._flatMeasurements;const useFlat=this.options.lanes===1&&flat!=null;return notUndefined(measurements[findNearestBinarySearch(0,measurements.length-1,useFlat?i=>flat[i*2]:i=>notUndefined(measurements[i]).start,offset)])};this.getMaxScrollOffset=()=>{if(!this.scrollElement)return 0;if(`scrollHeight`in this.scrollElement)return this.options.horizontal?this.scrollElement.scrollWidth-this.scrollElement.clientWidth:this.scrollElement.scrollHeight-this.scrollElement.clientHeight;else{const doc=this.scrollElement.document.documentElement;return this.options.horizontal?doc.scrollWidth-this.scrollElement.innerWidth:doc.scrollHeight-this.scrollElement.innerHeight}};this.getVirtualDistanceFromEnd=()=>{return Math.max(this.getTotalSize()-this.getSize()-this.getScrollOffset(),0)};this.getDistanceFromEnd=()=>{return Math.max(this.getMaxScrollOffset()-this.getScrollOffset(),0)};this.isAtEnd=(threshold=this.options.scrollEndThreshold)=>{return this.getDistanceFromEnd()<=threshold};this.getOffsetForAlignment=(toOffset,align,itemSize=0)=>{if(!this.scrollElement)return 0;const size=this.getSize();const scrollOffset=this.getScrollOffset();if(align===`auto`)align=toOffset>=scrollOffset+size?`end`:`start`;if(align===`center`)toOffset+=(itemSize-size)/2;else if(align===`end`)toOffset-=size;const maxOffset=this.getMaxScrollOffset();return Math.max(Math.min(maxOffset,toOffset),0)};this.getOffsetForIndex=(index,align=`auto`)=>{index=Math.max(0,Math.min(index,this.options.count-1));const size=this.getSize();const scrollOffset=this.getScrollOffset();const item=this.measurementsCache[index];if(!item)return;if(align===`auto`)if(item.end>=scrollOffset+size-this.options.scrollPaddingEnd)align=`end`;else if(item.start<=scrollOffset+this.options.scrollPaddingStart)align=`start`;else return[scrollOffset,align];if(align===`end`&&index===this.options.count-1)return[this.getMaxScrollOffset(),align];const toOffset=align===`end`?item.end+this.options.scrollPaddingEnd:item.start-this.options.scrollPaddingStart;return[this.getOffsetForAlignment(toOffset,align,item.size),align]};this.scrollToOffset=(toOffset,{align=`start`,behavior=`auto`}={})=>{this._iosDeferredAdjustment=0;const offset=this.getOffsetForAlignment(toOffset,align);const now=this.now();this.scrollState={index:null,align,behavior,startedAt:now,lastTargetOffset:offset,stableFrames:0};this._scrollToOffset(offset,{adjustments:void 0,behavior});this.scheduleScrollReconcile()};this.scrollToIndex=(index,{align:initialAlign=`auto`,behavior=`auto`}={})=>{this._iosDeferredAdjustment=0;index=Math.max(0,Math.min(index,this.options.count-1));const offsetInfo=this.getOffsetForIndex(index,initialAlign);if(!offsetInfo)return;const[offset,align]=offsetInfo;const now=this.now();this.scrollState={index,align,behavior,startedAt:now,lastTargetOffset:offset,stableFrames:0};this._scrollToOffset(offset,{adjustments:void 0,behavior});this.scheduleScrollReconcile()};this.scrollBy=(delta,{behavior=`auto`}={})=>{const offset=this.getScrollOffset()+delta;const now=this.now();this.scrollState={index:null,align:`start`,behavior,startedAt:now,lastTargetOffset:offset,stableFrames:0};this._scrollToOffset(offset,{adjustments:void 0,behavior});this.scheduleScrollReconcile()};this.scrollToEnd=({behavior=`auto`}={})=>{if(this.options.count>0){this.scrollToIndex(this.options.count-1,{align:`end`,behavior});return}this.scrollToOffset(Math.max(this.getTotalSize()-this.getSize(),0),{behavior})};this.getTotalSize=()=>{var _a;const measurements=this.getMeasurements();let end;if(measurements.length===0)end=this.options.paddingStart;else if(this.options.lanes===1){const lastIdx=measurements.length-1;const flat=this._flatMeasurements;if(flat!=null)end=flat[lastIdx*2]+flat[lastIdx*2+1];else end=((_a=measurements[lastIdx])==null?void 0:_a.end)??0}else{const endByLane=Array(this.options.lanes).fill(null);let endIndex=measurements.length-1;while(endIndex>=0&&endByLane.some(val=>val===null)){const item=measurements[endIndex];if(endByLane[item.lane]===null)endByLane[item.lane]=item.end;endIndex--}end=Math.max(...endByLane.filter(val=>val!==null))}return Math.max(end-this.options.scrollMargin+this.options.paddingEnd,0)};this.takeSnapshot=()=>{const snapshot=[];if(this.itemSizeCache.size===0)return snapshot;const m=this.getMeasurements();for(const item of m)if(item&&this.itemSizeCache.has(item.key))snapshot.push({index:item.index,key:item.key,start:item.start,size:item.size,end:item.end,lane:item.lane});return snapshot};this._scrollToOffset=(offset,{adjustments,behavior})=>{this._intendedScrollOffset=offset+(adjustments??0);this.options.scrollToFn(offset,{behavior,adjustments},this)};this.measure=()=>{this.pendingMin=null;this.itemSizeCache.clear();this.laneAssignments.clear();this.itemSizeCacheVersion++;this.notify(false)};this.setOptions(opts)}applyScrollAdjustment(delta,behavior){if(delta===0)return false;if(isIOSWebKit()&&(this.isScrolling||this._iosTouching||this._iosJustTouchEnded)){this._iosDeferredAdjustment+=delta;return false}else{this._scrollToOffset(this.getScrollOffset(),{adjustments:this.scrollAdjustments+=delta,behavior});if(this.scrollOffset!==null){this.scrollOffset+=this.scrollAdjustments;if(this.scrollOffset<0)this.scrollOffset=0;this.scrollAdjustments=0}return true}}scheduleScrollReconcile(){if(!this.targetWindow){this.scrollState=null;return}if(this.rafId!=null)return;this.rafId=this.targetWindow.requestAnimationFrame(()=>{this.rafId=null;this.reconcileScroll()})}reconcileScroll(){if(!this.scrollState)return;if(!this.scrollElement)return;if(this.now()-this.scrollState.startedAt>5e3){this.scrollState=null;return}const offsetInfo=this.scrollState.index!=null?this.getOffsetForIndex(this.scrollState.index,this.scrollState.align):void 0;const targetOffset=offsetInfo?offsetInfo[0]:this.scrollState.lastTargetOffset;const STABLE_FRAMES=1;const targetChanged=targetOffset!==this.scrollState.lastTargetOffset;if(!targetChanged&&approxEqual(targetOffset,this.getScrollOffset())){this.scrollState.stableFrames++;if(this.scrollState.stableFrames>=STABLE_FRAMES){if(this.getScrollOffset()!==targetOffset)this._scrollToOffset(targetOffset,{adjustments:void 0,behavior:`auto`});this.scrollState=null;return}}else{this.scrollState.stableFrames=0;if(targetChanged){const viewport=this.getSize()||600;const distance=Math.abs(targetOffset-this.getScrollOffset());const keepSmooth=this.scrollState.behavior===`smooth`&&distance>viewport;this.scrollState.lastTargetOffset=targetOffset;if(!keepSmooth)this.scrollState.behavior=`auto`;this._scrollToOffset(targetOffset,{adjustments:void 0,behavior:keepSmooth?`smooth`:`auto`})}}this.scheduleScrollReconcile()}};const findNearestBinarySearch=(low,high,getCurrentValue,value)=>{while(low<=high){const middle=(low+high)/2|0;const currentValue=getCurrentValue(middle);if(currentValue<value)low=middle+1;else if(currentValue>value)high=middle-1;else return middle}if(low>0)return low-1;else return 0};function findNearestBinarySearchFlat(flat,high,value){let low=0;while(low<=high){const middle=(low+high)/2|0;const currentValue=flat[middle*2];if(currentValue<value)low=middle+1;else if(currentValue>value)high=middle-1;else return middle}return low>0?low-1:0}function calculateRangeImpl(measurements,outerSize,scrollOffset,lanes,flat){const lastIndex=measurements.length-1;if(measurements.length<=lanes)return{startIndex:0,endIndex:lastIndex};if(lanes===1&&flat!==null){const startIndex2=findNearestBinarySearchFlat(flat,lastIndex,scrollOffset);let endIndex2=startIndex2;const limit=scrollOffset+outerSize;while(endIndex2<lastIndex&&flat[endIndex2*2]+flat[endIndex2*2+1]<limit)endIndex2++;return{startIndex:startIndex2,endIndex:endIndex2}}const getStart=index=>measurements[index].start;let startIndex=findNearestBinarySearch(0,lastIndex,getStart,scrollOffset);let endIndex=startIndex;if(lanes===1)while(endIndex<lastIndex&&measurements[endIndex].end<scrollOffset+outerSize)endIndex++;else if(lanes>1){const endPerLane=Array(lanes).fill(0);while(endIndex<lastIndex&&endPerLane.some(pos=>pos<scrollOffset+outerSize)){const item=measurements[endIndex];endPerLane[item.lane]=item.end;endIndex++}const startPerLane=Array(lanes).fill(scrollOffset+outerSize);while(startIndex>=0&&startPerLane.some(pos=>pos>=scrollOffset)){const item=measurements[startIndex];startPerLane[item.lane]=item.start;startIndex--}startIndex=Math.max(0,startIndex-startIndex%lanes);endIndex=Math.min(lastIndex,endIndex+(lanes-1-endIndex%lanes))}return{startIndex,endIndex}}var esm_exports=require_rolldown_runtime.n({Virtualizer:()=>Virtualizer,_resetIOSDetectionForTests:()=>_resetIOSDetectionForTests,approxEqual:()=>approxEqual,debounce:()=>debounce,defaultKeyExtractor:()=>defaultKeyExtractor,defaultRangeExtractor:()=>defaultRangeExtractor,elementScroll:()=>elementScroll,measureElement:()=>measureElement,memo:()=>memo,notUndefined:()=>notUndefined,observeElementOffset:()=>observeElementOffset,observeElementRect:()=>observeElementRect,observeWindowOffset:()=>observeWindowOffset,observeWindowRect:()=>observeWindowRect,useVirtualizer:()=>useVirtualizer,useWindowVirtualizer:()=>useWindowVirtualizer,windowScroll:()=>windowScroll});const useIsomorphicLayoutEffect=typeof document!==`undefined`?react.useLayoutEffect:react.useEffect;function useVirtualizerBase({useFlushSync=true,directDomUpdates=false,directDomUpdatesMode=`transform`,...options}){const rerender=react.useReducer(x=>x+1,0)[1];const directRef=react.useRef({enabled:directDomUpdates,mode:directDomUpdatesMode,container:null,lastSize:null,lastPositions:new WeakMap,prevRange:null});directRef.current.enabled=directDomUpdates;directRef.current.mode=directDomUpdatesMode;const applyContainerSize=instance2=>{const state=directRef.current;if(!state.enabled||!state.container)return;const totalSize=instance2.getTotalSize();if(totalSize!==state.lastSize){state.lastSize=totalSize;const sizeAxis=instance2.options.horizontal?`width`:`height`;state.container.style[sizeAxis]=`${totalSize}px`}};const applyDirectStyles=instance2=>{const state=directRef.current;if(!state.enabled||!state.container)return;applyContainerSize(instance2);const horizontal=!!instance2.options.horizontal;const useTransform=state.mode===`transform`;const posAxis=horizontal?`left`:`top`;const scrollMargin=instance2.options.scrollMargin;const items=instance2.getVirtualItems();for(const item of items){const next=item.start-scrollMargin;const el=instance2.elementsCache.get(item.key);if(!el)continue;if(state.lastPositions.get(el)===next)continue;state.lastPositions.set(el,next);if(useTransform)el.style.transform=horizontal?`translate3d(${next}px, 0, 0)`:`translate3d(0, ${next}px, 0)`;else el.style[posAxis]=`${next}px`}};const resolvedOptions={...options,onChange:(instance2,sync)=>{var _a;const state=directRef.current;let shouldRerender=true;if(state.enabled){applyDirectStyles(instance2);const range=instance2.range;const prev=state.prevRange;shouldRerender=!prev||prev.isScrolling!==instance2.isScrolling||prev.startIndex!==(range==null?void 0:range.startIndex)||prev.endIndex!==(range==null?void 0:range.endIndex);if(shouldRerender)state.prevRange=range?{startIndex:range.startIndex,endIndex:range.endIndex,isScrolling:instance2.isScrolling}:null}if(shouldRerender)if(useFlushSync&&sync)(0,react_dom.flushSync)(rerender);else rerender();(_a=options.onChange)==null||_a.call(options,instance2,sync)}};const[instance]=react.useState(()=>{const v=new Virtualizer(resolvedOptions);return Object.assign(v,{containerRef:node=>{const state=directRef.current;state.container=node;state.lastSize=null;if(node&&state.enabled){const total=v.getTotalSize();state.lastSize=total;const axis=v.options.horizontal?`width`:`height`;node.style[axis]=`${total}px`}}})});instance.setOptions(resolvedOptions);useIsomorphicLayoutEffect(()=>{return instance._didMount()},[]);useIsomorphicLayoutEffect(()=>{applyContainerSize(instance);return instance._willUpdate()});useIsomorphicLayoutEffect(()=>{applyDirectStyles(instance)});return instance}function useVirtualizer(options){return useVirtualizerBase({observeElementRect,observeElementOffset,scrollToFn:elementScroll,...options})}function useWindowVirtualizer(options){return useVirtualizerBase({getScrollElement:()=>typeof document!==`undefined`?window:null,observeElementRect:observeWindowRect,observeElementOffset:observeWindowOffset,scrollToFn:windowScroll,initialOffset:()=>typeof document!==`undefined`?window.scrollY:0,...options})}var react_virtual_default=esm_exports;module.exports=react_virtual_default;return module.exports}")
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(False)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(True)
                                    _stmt_stack[-1].append(value_70)
                                    def value_71():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_191____d3bfb94785(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_71()
                                        return _Function(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_191____d3bfb94785, invoke, clone, state._function_code(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_191____d3bfb94785), (state, ))
                                    value_72 = _roots.keep(value_71())
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_66, value_67, value_68, value_69, value_70, value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_64, value_65, value_75)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_77 = local_t2p_l4_683efe3e44_27
                                value_78 = value_77
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _roots.keep(_Vector([value_79], 1))
                            local_t2p_l6_67104717c4_80 = _roots.bind(_Cell(value_80))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_82 = _roots.keep(local_t2p_l6_67104717c4_80)
                        value_83 = value_82
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = value_85
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_563____91b09a7395 = False
def fn_chunk_react_virtual_mjs_t2p_fn_563____91b09a7395(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l15_c11a0aeb31_3, local_t2p_l16_0ee134e0ea_4, local_t2p_l17_abcbcd630c_5, local_t2p_l18_8601e4b9fd_6, local_t2p_l19_4c1a73dcb3_7, local_t2p_l20_414de710bd_8, local_t2p_l21_5df930dc86_9):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_563____91b09a7395"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_563____91b09a7395, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_563____91b09a7395:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_563____91b09a7395 = True
    with state._heap.frame(state, (local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l15_c11a0aeb31_3, local_t2p_l16_0ee134e0ea_4, local_t2p_l17_abcbcd630c_5, local_t2p_l18_8601e4b9fd_6, local_t2p_l19_4c1a73dcb3_7, local_t2p_l20_414de710bd_8, local_t2p_l21_5df930dc86_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l20_414de710bd_8.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = "string"
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_16, value_19)
                value_21 = value_20
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_21,))
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_23)
                if value_24:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_25 = _Cell("c")
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(False)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_25, value_26)
                            _stmt_stack[-1].append(value_27)
                            local_t2p_l22_ac72df1520_27 = value_27
                            _roots.scopes[-1].append(local_t2p_l22_ac72df1520_27)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l22_ac72df1520_27
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            with _roots.heap.scope_context:
                                try:
                                    value_31 = local_t2p_l20_414de710bd_8.get()
                                    local_t2p_l23_70c7383ef8_31 = value_31
                                    _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_31)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l23_70c7383ef8_31
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = "charCodeAt"
                                    value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_34, value_37)
                                    _stmt_stack[-1].append(value_38)
                                    local_t2p_l24_80c640f929_38 = value_38
                                    _roots.scopes[-1].append(local_t2p_l24_80c640f929_38)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_40 = local_t2p_l23_70c7383ef8_31
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = local_t2p_l24_80c640f929_38
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_41, value_43)
                                    _stmt_stack[-1].append(value_44)
                                    local_t2p_l25_e68f9c066f_44 = value_44
                                    _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_44)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_46 = local_t2p_l25_e68f9c066f_44
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = local_t2p_l23_70c7383ef8_31
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = local_t2p_l24_80c640f929_38
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                with _roots.heap.scope_context:
                                    try:
                                        value_52 = 0.0
                                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_52,))
                                        value_54 = _Cell(value_53)
                                        value_55 = _Vector([value_54], 1)
                                        local_t2p_l26_3953cfda15_55 = _roots.bind(_Cell(value_55))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_57 = _roots.keep(local_t2p_l26_3953cfda15_55)
                                    value_58 = value_57
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_47, value_49, value_51, value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = value_60
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_62)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_64 = local_t2p_l22_ac72df1520_27
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = 48.0
                                    value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_68,))
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell("Ge")
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_67, value_70, value_71)
                                    value_73 = value_72
                                    value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_73,))
                                    _stmt_stack[-1].append(value_74)
                                    local_t2p_l27_bbe1d21ecf_74 = value_74
                                    _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_74)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_76 = local_t2p_l27_bbe1d21ecf_74
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_77)
                                if value_78:
                                    value_80 = local_t2p_l22_ac72df1520_27
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = 57.0
                                    value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_84,))
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell("Le")
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_83, value_86, value_87)
                                    value_89 = value_88
                                    value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_89,))
                                    _stmt_stack[-1].append(value_90)
                                    value_79 = value_90
                                else:
                                    value_91 = local_t2p_l27_bbe1d21ecf_74
                                    value_79 = value_91
                                value_92 = _roots.keep(value_79)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_93)
                            if value_94:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_95 = _Cell("i")
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = _Cell(False)
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_95, value_96)
                                        _stmt_stack[-1].append(value_97)
                                        local_t2p_l28_fa5f01525c_97 = _roots.bind(_Cell(value_97))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_99 = local_t2p_l28_fa5f01525c_97.get()
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = _Cell(value_99)
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = local_t2p_l20_414de710bd_8.get()
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = _Cell(value_101)
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsToNumber_363953____46689c3c5d(state, value_102)
                                        value_104 = value_103
                                        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_104,))
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = _Cell(value_105)
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_100, value_106)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_108():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_109 = _Cell("Number")
                                                            _stmt_stack[-1].append(value_109)
                                                            value_110 = _Cell(True)
                                                            _stmt_stack[-1].append(value_110)
                                                            value_111 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_109, value_110)
                                                            _stmt_stack[-1].append(value_111)
                                                            local_t2p_l29_4c5d1997b2_111 = value_111
                                                            _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_111)
                                                        with _roots.heap.statement_context:
                                                            value_113 = local_t2p_l29_4c5d1997b2_111
                                                            value_114 = _Cell(value_113)
                                                            _stmt_stack[-1].append(value_114)
                                                            value_115 = "isInteger"
                                                            value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                                                            _stmt_stack[-1].append(value_116)
                                                            value_117 = _Cell(value_116)
                                                            _stmt_stack[-1].append(value_117)
                                                            value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_114, value_117)
                                                            _stmt_stack[-1].append(value_118)
                                                            local_t2p_l30_f4b3324412_118 = value_118
                                                            _roots.scopes[-1].append(local_t2p_l30_f4b3324412_118)
                                                        with _roots.heap.statement_context:
                                                            value_120 = local_t2p_l29_4c5d1997b2_111
                                                            value_121 = _Cell(value_120)
                                                            _stmt_stack[-1].append(value_121)
                                                            value_122 = local_t2p_l30_f4b3324412_118
                                                            value_123 = _Cell(value_122)
                                                            _stmt_stack[-1].append(value_123)
                                                            value_124 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_121, value_123)
                                                            _stmt_stack[-1].append(value_124)
                                                            local_t2p_l31_c45a39a612_124 = value_124
                                                            _roots.scopes[-1].append(local_t2p_l31_c45a39a612_124)
                                                        value_126 = local_t2p_l31_c45a39a612_124
                                                        value_127 = _Cell(value_126)
                                                        _stmt_stack[-1].append(value_127)
                                                        value_128 = local_t2p_l29_4c5d1997b2_111
                                                        value_129 = _Cell(value_128)
                                                        _stmt_stack[-1].append(value_129)
                                                        value_130 = local_t2p_l30_f4b3324412_118
                                                        value_131 = _Cell(value_130)
                                                        _stmt_stack[-1].append(value_131)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_132 = local_t2p_l28_fa5f01525c_97.get()
                                                                _stmt_stack[-1].append(value_132)
                                                                value_133 = _Cell(value_132)
                                                                _stmt_stack[-1].append(value_133)
                                                                value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133)
                                                                _stmt_stack[-1].append(value_134)
                                                                value_135 = _Cell(value_134)
                                                                _stmt_stack[-1].append(value_135)
                                                                value_136 = _roots.keep(_Vector([value_135], 1))
                                                                local_t2p_l32_adacdc6612_136 = _roots.bind(_Cell(value_136))
                                                            value_138 = _roots.keep(local_t2p_l32_adacdc6612_136)
                                                            value_139 = value_138
                                                        value_140 = _Cell(value_139)
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_127, value_129, value_131, value_140)
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = value_141
                                                    local_t2p_l33_2273933e52_142 = _roots.bind(_Cell(value_142))
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_144 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_144:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_145 = local_t2p_l33_2273933e52_142.get()
                                                                _stmt_stack[-1].append(value_145)
                                                                value_146 = _Cell(value_145)
                                                                _stmt_stack[-1].append(value_146)
                                                                value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_146)
                                                                if value_147:
                                                                    with _roots.heap.statement_context:
                                                                        value_148 = local_t2p_l28_fa5f01525c_97.get()
                                                                        _stmt_stack[-1].append(value_148)
                                                                        value_149 = _Cell(value_148)
                                                                        _stmt_stack[-1].append(value_149)
                                                                        value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149)
                                                                        _stmt_stack[-1].append(value_150)
                                                                        value_151 = _Cell(value_150)
                                                                        _stmt_stack[-1].append(value_151)
                                                                        value_152 = 0.0
                                                                        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_152,))
                                                                        _stmt_stack[-1].append(value_153)
                                                                        value_154 = _Cell(value_153)
                                                                        _stmt_stack[-1].append(value_154)
                                                                        value_155 = _Cell("Ge")
                                                                        _stmt_stack[-1].append(value_155)
                                                                        value_156 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_151, value_154, value_155)
                                                                        value_157 = value_156
                                                                        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_157,))
                                                                        _stmt_stack[-1].append(value_158)
                                                                        local_t2p_l33_2273933e52_142.value = value_158
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
                                                            with _roots.heap.statement_context:
                                                                value_159 = local_t2p_l33_2273933e52_142.get()
                                                                _stmt_stack[-1].append(value_159)
                                                                value_160 = _Cell(value_159)
                                                                _stmt_stack[-1].append(value_160)
                                                                value_161 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_160)
                                                                if value_161:
                                                                    with _roots.heap.statement_context:
                                                                        value_162 = local_t2p_l28_fa5f01525c_97.get()
                                                                        _stmt_stack[-1].append(value_162)
                                                                        value_163 = _Cell(value_162)
                                                                        _stmt_stack[-1].append(value_163)
                                                                        value_164 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_163)
                                                                        _stmt_stack[-1].append(value_164)
                                                                        value_165 = _Cell(value_164)
                                                                        _stmt_stack[-1].append(value_165)
                                                                        value_166 = local_t2p_l12_ce5cecb714_0.get()
                                                                        _stmt_stack[-1].append(value_166)
                                                                        value_167 = _Cell(value_166)
                                                                        _stmt_stack[-1].append(value_167)
                                                                        value_168 = _Cell("Lt")
                                                                        _stmt_stack[-1].append(value_168)
                                                                        value_169 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_165, value_167, value_168)
                                                                        value_170 = value_169
                                                                        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_170,))
                                                                        _stmt_stack[-1].append(value_171)
                                                                        local_t2p_l33_2273933e52_142.value = value_171
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
                                                            with _roots.heap.statement_context:
                                                                raise _Break()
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
                                                value_172 = local_t2p_l33_2273933e52_142.get()
                                                _stmt_stack[-1].append(value_172)
                                                value_173 = value_172
                                            return value_173
                                        value_174 = _roots.keep(value_108())
                                        value_175 = _Cell(value_174)
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_175)
                                        if value_176:
                                            def value_177():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_178 = _Cell("v")
                                                        _stmt_stack[-1].append(value_178)
                                                        value_179 = _Cell(True)
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_178, value_179)
                                                        _stmt_stack[-1].append(value_180)
                                                        local_t2p_l34_ff37ecc8ca_180 = value_180
                                                        _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_180)
                                                    with _roots.heap.statement_context:
                                                        value_182 = local_t2p_l34_ff37ecc8ca_180
                                                        value_183 = _Cell(value_182)
                                                        _stmt_stack[-1].append(value_183)
                                                        value_184 = local_t2p_l19_4c1a73dcb3_7.get()
                                                        _stmt_stack[-1].append(value_184)
                                                        value_185 = _Cell(value_184)
                                                        _stmt_stack[-1].append(value_185)
                                                        value_186 = local_t2p_l28_fa5f01525c_97.get()
                                                        _stmt_stack[-1].append(value_186)
                                                        value_187 = _Cell(value_186)
                                                        _stmt_stack[-1].append(value_187)
                                                        value_188 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_187)
                                                        _stmt_stack[-1].append(value_188)
                                                        value_189 = _Cell(value_188)
                                                        _stmt_stack[-1].append(value_189)
                                                        value_190 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_185, value_189)
                                                        _stmt_stack[-1].append(value_190)
                                                        value_191 = _Cell(value_190)
                                                        _stmt_stack[-1].append(value_191)
                                                        value_192 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_183, value_191)
                                                    with _roots.heap.statement_context:
                                                        value_193 = local_t2p_l34_ff37ecc8ca_180
                                                        value_194 = _Cell(value_193)
                                                        _stmt_stack[-1].append(value_194)
                                                        value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_194)
                                                        _stmt_stack[-1].append(value_195)
                                                        value_196 = _Cell(value_195)
                                                        _stmt_stack[-1].append(value_196)
                                                        value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_196)
                                                        value_198 = not (value_197)
                                                        value_199 = value_198
                                                        value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_199,))
                                                        _stmt_stack[-1].append(value_200)
                                                        value_201 = _Cell(value_200)
                                                        _stmt_stack[-1].append(value_201)
                                                        value_202 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_201)
                                                        if value_202:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_203 = _Cell("s")
                                                                    _stmt_stack[-1].append(value_203)
                                                                    value_204 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_204)
                                                                    value_205 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_203, value_204)
                                                                    _stmt_stack[-1].append(value_205)
                                                                    local_t2p_l35_b2aa569bbd_205 = _roots.bind(_Cell(value_205))
                                                                with _roots.heap.statement_context:
                                                                    value_207 = local_t2p_l35_b2aa569bbd_205.get()
                                                                    _stmt_stack[-1].append(value_207)
                                                                    value_208 = _Cell(value_207)
                                                                    _stmt_stack[-1].append(value_208)
                                                                    value_209 = local_t2p_l13_7c5e0b83ce_1.get()
                                                                    _stmt_stack[-1].append(value_209)
                                                                    value_210 = _Cell(value_209)
                                                                    _stmt_stack[-1].append(value_210)
                                                                    value_211 = local_t2p_l28_fa5f01525c_97.get()
                                                                    _stmt_stack[-1].append(value_211)
                                                                    value_212 = _Cell(value_211)
                                                                    _stmt_stack[-1].append(value_212)
                                                                    value_213 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_212)
                                                                    _stmt_stack[-1].append(value_213)
                                                                    value_214 = _Cell(value_213)
                                                                    _stmt_stack[-1].append(value_214)
                                                                    value_215 = 2.0
                                                                    value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_215,))
                                                                    _stmt_stack[-1].append(value_216)
                                                                    value_217 = _Cell(value_216)
                                                                    _stmt_stack[-1].append(value_217)
                                                                    value_218 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsMultiply_366360____681992e08d(state, value_214, value_217)
                                                                    _stmt_stack[-1].append(value_218)
                                                                    value_219 = _Cell(value_218)
                                                                    _stmt_stack[-1].append(value_219)
                                                                    value_220 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_210, value_219)
                                                                    _stmt_stack[-1].append(value_220)
                                                                    value_221 = _Cell(value_220)
                                                                    _stmt_stack[-1].append(value_221)
                                                                    value_222 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_208, value_221)
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_223 = local_t2p_l19_4c1a73dcb3_7.get()
                                                                                        local_t2p_l36_817f2a98e4_223 = value_223
                                                                                        _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_223)
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    with _roots.heap.statement_context:
                                                                                        value_225 = local_t2p_l28_fa5f01525c_97.get()
                                                                                        _stmt_stack[-1].append(value_225)
                                                                                        value_226 = _Cell(value_225)
                                                                                        _stmt_stack[-1].append(value_226)
                                                                                        value_227 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_226)
                                                                                        _stmt_stack[-1].append(value_227)
                                                                                        local_t2p_l37_91a9f6584d_227 = value_227
                                                                                        _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_227)
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            def value_229():
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_230 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                                                        _stmt_stack[-1].append(value_230)
                                                                                                        local_t2p_l38_1ba6fabe56_230 = value_230
                                                                                                        _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_230)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_232 = local_t2p_l38_1ba6fabe56_230
                                                                                                        value_233 = _Cell(value_232)
                                                                                                        _stmt_stack[-1].append(value_233)
                                                                                                        value_234 = _Cell("index")
                                                                                                        _stmt_stack[-1].append(value_234)
                                                                                                        value_235 = local_t2p_l28_fa5f01525c_97.get()
                                                                                                        _stmt_stack[-1].append(value_235)
                                                                                                        value_236 = _Cell(value_235)
                                                                                                        _stmt_stack[-1].append(value_236)
                                                                                                        value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236)
                                                                                                        _stmt_stack[-1].append(value_237)
                                                                                                        value_238 = _Cell(value_237)
                                                                                                        _stmt_stack[-1].append(value_238)
                                                                                                        value_239 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_233, value_234, value_238)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_240 = local_t2p_l38_1ba6fabe56_230
                                                                                                        value_241 = _Cell(value_240)
                                                                                                        _stmt_stack[-1].append(value_241)
                                                                                                        value_242 = _Cell("key")
                                                                                                        _stmt_stack[-1].append(value_242)
                                                                                                        value_243 = local_t2p_l14_1e0578a88a_2.get()
                                                                                                        _stmt_stack[-1].append(value_243)
                                                                                                        value_244 = _Cell(value_243)
                                                                                                        _stmt_stack[-1].append(value_244)
                                                                                                        value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                        _stmt_stack[-1].append(value_245)
                                                                                                        value_246 = _Cell(value_245)
                                                                                                        _stmt_stack[-1].append(value_246)
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_247 = local_t2p_l28_fa5f01525c_97.get()
                                                                                                                _stmt_stack[-1].append(value_247)
                                                                                                                value_248 = _Cell(value_247)
                                                                                                                _stmt_stack[-1].append(value_248)
                                                                                                                value_249 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_248)
                                                                                                                _stmt_stack[-1].append(value_249)
                                                                                                                value_250 = _Cell(value_249)
                                                                                                                _stmt_stack[-1].append(value_250)
                                                                                                                value_251 = _roots.keep(_Vector([value_250], 1))
                                                                                                                local_t2p_l39_f5e4bdac94_251 = _roots.bind(_Cell(value_251))
                                                                                                            value_253 = _roots.keep(local_t2p_l39_f5e4bdac94_251)
                                                                                                            value_254 = value_253
                                                                                                        value_255 = _Cell(value_254)
                                                                                                        _stmt_stack[-1].append(value_255)
                                                                                                        value_256 = _Cell("getItemKey")
                                                                                                        _stmt_stack[-1].append(value_256)
                                                                                                        value_257 = _Cell(True)
                                                                                                        _stmt_stack[-1].append(value_257)
                                                                                                        value_258 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_244, value_246, value_255, value_256, value_257)
                                                                                                        _stmt_stack[-1].append(value_258)
                                                                                                        value_259 = _Cell(value_258)
                                                                                                        _stmt_stack[-1].append(value_259)
                                                                                                        value_260 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_241, value_242, value_259)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_261 = local_t2p_l38_1ba6fabe56_230
                                                                                                        value_262 = _Cell(value_261)
                                                                                                        _stmt_stack[-1].append(value_262)
                                                                                                        value_263 = _Cell("start")
                                                                                                        _stmt_stack[-1].append(value_263)
                                                                                                        value_264 = local_t2p_l35_b2aa569bbd_205.get()
                                                                                                        _stmt_stack[-1].append(value_264)
                                                                                                        value_265 = _Cell(value_264)
                                                                                                        _stmt_stack[-1].append(value_265)
                                                                                                        value_266 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_265)
                                                                                                        _stmt_stack[-1].append(value_266)
                                                                                                        value_267 = _Cell(value_266)
                                                                                                        _stmt_stack[-1].append(value_267)
                                                                                                        value_268 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_262, value_263, value_267)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_269 = local_t2p_l38_1ba6fabe56_230
                                                                                                        value_270 = _Cell(value_269)
                                                                                                        _stmt_stack[-1].append(value_270)
                                                                                                        value_271 = _Cell("size")
                                                                                                        _stmt_stack[-1].append(value_271)
                                                                                                        value_272 = local_t2p_l13_7c5e0b83ce_1.get()
                                                                                                        _stmt_stack[-1].append(value_272)
                                                                                                        value_273 = _Cell(value_272)
                                                                                                        _stmt_stack[-1].append(value_273)
                                                                                                        value_274 = local_t2p_l28_fa5f01525c_97.get()
                                                                                                        _stmt_stack[-1].append(value_274)
                                                                                                        value_275 = _Cell(value_274)
                                                                                                        _stmt_stack[-1].append(value_275)
                                                                                                        value_276 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_275)
                                                                                                        _stmt_stack[-1].append(value_276)
                                                                                                        value_277 = _Cell(value_276)
                                                                                                        _stmt_stack[-1].append(value_277)
                                                                                                        value_278 = 2.0
                                                                                                        value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_278,))
                                                                                                        _stmt_stack[-1].append(value_279)
                                                                                                        value_280 = _Cell(value_279)
                                                                                                        _stmt_stack[-1].append(value_280)
                                                                                                        value_281 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsMultiply_366360____681992e08d(state, value_277, value_280)
                                                                                                        _stmt_stack[-1].append(value_281)
                                                                                                        value_282 = _Cell(value_281)
                                                                                                        _stmt_stack[-1].append(value_282)
                                                                                                        value_283 = 1.0
                                                                                                        value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_283,))
                                                                                                        _stmt_stack[-1].append(value_284)
                                                                                                        value_285 = _Cell(value_284)
                                                                                                        _stmt_stack[-1].append(value_285)
                                                                                                        value_286 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_282, value_285)
                                                                                                        _stmt_stack[-1].append(value_286)
                                                                                                        value_287 = _Cell(value_286)
                                                                                                        _stmt_stack[-1].append(value_287)
                                                                                                        value_288 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_273, value_287)
                                                                                                        _stmt_stack[-1].append(value_288)
                                                                                                        value_289 = _Cell(value_288)
                                                                                                        _stmt_stack[-1].append(value_289)
                                                                                                        value_290 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_270, value_271, value_289)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_291 = local_t2p_l38_1ba6fabe56_230
                                                                                                        value_292 = _Cell(value_291)
                                                                                                        _stmt_stack[-1].append(value_292)
                                                                                                        value_293 = _Cell("end")
                                                                                                        _stmt_stack[-1].append(value_293)
                                                                                                        value_294 = local_t2p_l35_b2aa569bbd_205.get()
                                                                                                        _stmt_stack[-1].append(value_294)
                                                                                                        value_295 = _Cell(value_294)
                                                                                                        _stmt_stack[-1].append(value_295)
                                                                                                        value_296 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_295)
                                                                                                        _stmt_stack[-1].append(value_296)
                                                                                                        value_297 = _Cell(value_296)
                                                                                                        _stmt_stack[-1].append(value_297)
                                                                                                        value_298 = local_t2p_l13_7c5e0b83ce_1.get()
                                                                                                        _stmt_stack[-1].append(value_298)
                                                                                                        value_299 = _Cell(value_298)
                                                                                                        _stmt_stack[-1].append(value_299)
                                                                                                        value_300 = local_t2p_l28_fa5f01525c_97.get()
                                                                                                        _stmt_stack[-1].append(value_300)
                                                                                                        value_301 = _Cell(value_300)
                                                                                                        _stmt_stack[-1].append(value_301)
                                                                                                        value_302 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_301)
                                                                                                        _stmt_stack[-1].append(value_302)
                                                                                                        value_303 = _Cell(value_302)
                                                                                                        _stmt_stack[-1].append(value_303)
                                                                                                        value_304 = 2.0
                                                                                                        value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_304,))
                                                                                                        _stmt_stack[-1].append(value_305)
                                                                                                        value_306 = _Cell(value_305)
                                                                                                        _stmt_stack[-1].append(value_306)
                                                                                                        value_307 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsMultiply_366360____681992e08d(state, value_303, value_306)
                                                                                                        _stmt_stack[-1].append(value_307)
                                                                                                        value_308 = _Cell(value_307)
                                                                                                        _stmt_stack[-1].append(value_308)
                                                                                                        value_309 = 1.0
                                                                                                        value_310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_309,))
                                                                                                        _stmt_stack[-1].append(value_310)
                                                                                                        value_311 = _Cell(value_310)
                                                                                                        _stmt_stack[-1].append(value_311)
                                                                                                        value_312 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_308, value_311)
                                                                                                        _stmt_stack[-1].append(value_312)
                                                                                                        value_313 = _Cell(value_312)
                                                                                                        _stmt_stack[-1].append(value_313)
                                                                                                        value_314 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_299, value_313)
                                                                                                        _stmt_stack[-1].append(value_314)
                                                                                                        value_315 = _Cell(value_314)
                                                                                                        _stmt_stack[-1].append(value_315)
                                                                                                        value_316 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_297, value_315)
                                                                                                        _stmt_stack[-1].append(value_316)
                                                                                                        value_317 = _Cell(value_316)
                                                                                                        _stmt_stack[-1].append(value_317)
                                                                                                        value_318 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_292, value_293, value_317)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_319 = local_t2p_l38_1ba6fabe56_230
                                                                                                        value_320 = _Cell(value_319)
                                                                                                        _stmt_stack[-1].append(value_320)
                                                                                                        value_321 = _Cell("lane")
                                                                                                        _stmt_stack[-1].append(value_321)
                                                                                                        value_322 = 0.0
                                                                                                        value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_322,))
                                                                                                        _stmt_stack[-1].append(value_323)
                                                                                                        value_324 = _Cell(value_323)
                                                                                                        _stmt_stack[-1].append(value_324)
                                                                                                        value_325 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_320, value_321, value_324)
                                                                                                    value_326 = local_t2p_l38_1ba6fabe56_230
                                                                                                    value_327 = value_326
                                                                                                return value_327
                                                                                            value_328 = _roots.keep(value_229())
                                                                                            local_t2p_l40_8779ef86a9_328 = value_328
                                                                                            _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_328)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_330 = local_t2p_l36_817f2a98e4_223
                                                                                            value_331 = _Cell(value_330)
                                                                                            _stmt_stack[-1].append(value_331)
                                                                                            value_332 = local_t2p_l37_91a9f6584d_227
                                                                                            value_333 = _Cell(value_332)
                                                                                            _stmt_stack[-1].append(value_333)
                                                                                            value_334 = local_t2p_l40_8779ef86a9_328
                                                                                            value_335 = _Cell(value_334)
                                                                                            _stmt_stack[-1].append(value_335)
                                                                                            value_336 = _Cell(True)
                                                                                            _stmt_stack[-1].append(value_336)
                                                                                            value_337 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_331, value_333, value_335, value_336)
                                                                                        value_338 = local_t2p_l40_8779ef86a9_328
                                                                                        value_339 = value_338
                                                                                    value_340 = _roots.keep(value_339)
                                                                                local_t2p_l41_2e65edf862_340 = value_340
                                                                                _roots.scopes[-1].append(local_t2p_l41_2e65edf862_340)
                                                                            with _roots.heap.statement_context:
                                                                                value_342 = local_t2p_l34_ff37ecc8ca_180
                                                                                value_343 = _Cell(value_342)
                                                                                _stmt_stack[-1].append(value_343)
                                                                                value_344 = local_t2p_l41_2e65edf862_340
                                                                                value_345 = _Cell(value_344)
                                                                                _stmt_stack[-1].append(value_345)
                                                                                value_346 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_343, value_345)
                                                                            value_347 = local_t2p_l41_2e65edf862_340
                                                                            value_348 = value_347
                                                                        value_349 = _roots.keep(value_348)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_350 = local_t2p_l34_ff37ecc8ca_180
                                                        value_351 = _Cell(value_350)
                                                        _stmt_stack[-1].append(value_351)
                                                        value_352 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_351)
                                                        _stmt_stack[-1].append(value_352)
                                                        raise _Return(value_352)
                                            value_177()
                                        else:
                                            pass
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            value_353 = local_t2p_l20_414de710bd_8.get()
                            _stmt_stack[-1].append(value_353)
                            value_354 = _Cell(value_353)
                            _stmt_stack[-1].append(value_354)
                            value_355 = "length"
                            value_356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_355,))
                            _stmt_stack[-1].append(value_356)
                            value_357 = _Cell(value_356)
                            _stmt_stack[-1].append(value_357)
                            value_358 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_354, value_357)
                            value_359 = value_358
                            value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_359,))
                            _stmt_stack[-1].append(value_360)
                            value_361 = _Cell(value_360)
                            _stmt_stack[-1].append(value_361)
                            value_362 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_361)
                            if value_362:
                                try:
                                    value_363 = local_t2p_l12_ce5cecb714_0.get()
                                    _roots.operands[0].append(value_363)
                                    return value_363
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_364 = _Cell("Reflect")
                        _stmt_stack[-1].append(value_364)
                        value_365 = _Cell(True)
                        _stmt_stack[-1].append(value_365)
                        value_366 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_364, value_365)
                        _stmt_stack[-1].append(value_366)
                        local_t2p_l42_cf6373f4d7_366 = value_366
                        _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_366)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_368 = local_t2p_l42_cf6373f4d7_366
                        value_369 = _Cell(value_368)
                        _stmt_stack[-1].append(value_369)
                        value_370 = "get"
                        value_371 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_370,))
                        _stmt_stack[-1].append(value_371)
                        value_372 = _Cell(value_371)
                        _stmt_stack[-1].append(value_372)
                        value_373 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_369, value_372)
                        _stmt_stack[-1].append(value_373)
                        local_t2p_l43_afdf41e8b9_373 = value_373
                        _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_373)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_375 = local_t2p_l42_cf6373f4d7_366
                        value_376 = _Cell(value_375)
                        _stmt_stack[-1].append(value_376)
                        value_377 = local_t2p_l43_afdf41e8b9_373
                        value_378 = _Cell(value_377)
                        _stmt_stack[-1].append(value_378)
                        value_379 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_376, value_378)
                        _stmt_stack[-1].append(value_379)
                        local_t2p_l44_98e87f3811_379 = value_379
                        _roots.scopes[-1].append(local_t2p_l44_98e87f3811_379)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_381 = local_t2p_l44_98e87f3811_379
                    value_382 = _Cell(value_381)
                    _stmt_stack[-1].append(value_382)
                    value_383 = local_t2p_l42_cf6373f4d7_366
                    value_384 = _Cell(value_383)
                    _stmt_stack[-1].append(value_384)
                    value_385 = local_t2p_l43_afdf41e8b9_373
                    value_386 = _Cell(value_385)
                    _stmt_stack[-1].append(value_386)
                    with _roots.heap.scope_context:
                        try:
                            value_387 = local_t2p_l19_4c1a73dcb3_7.get()
                            value_388 = _Cell(value_387)
                            value_389 = local_t2p_l20_414de710bd_8.get()
                            value_390 = _Cell(value_389)
                            value_391 = local_t2p_l21_5df930dc86_9.get()
                            value_392 = _Cell(value_391)
                            value_393 = _Vector([value_388, value_390, value_392], 3)
                            local_t2p_l45_43479e4ff3_393 = _roots.bind(_Cell(value_393))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_395 = _roots.keep(local_t2p_l45_43479e4ff3_393)
                        value_396 = value_395
                    value_397 = _Cell(value_396)
                    _stmt_stack[-1].append(value_397)
                    value_398 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_382, value_384, value_386, value_397)
                    _stmt_stack[-1].append(value_398)
                    value_399 = value_398
                _roots.operands[0].append(value_399)
                return value_399
            except (_Return, _Thrown) as _stmt_error:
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
                value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_400)
                return value_400
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_1408____4768b4c91a = False
def fn_chunk_react_virtual_mjs_t2p_call_1408____4768b4c91a(state, local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1, local_t2p_l156_cfe87aebb9_2, local_t2p_l157_50fb04dc1b_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_1408____4768b4c91a"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_1408____4768b4c91a, unit_c5fed1039dd5, unit_e68ed830658d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_1408____4768b4c91a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_1408____4768b4c91a = True
    with state._heap.frame(state, (local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1, local_t2p_l156_cfe87aebb9_2, local_t2p_l157_50fb04dc1b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l157_50fb04dc1b_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l154_d6377fcd0c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l155_a896252f35_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l156_cfe87aebb9_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l157_50fb04dc1b_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l157_50fb04dc1b_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_fn_1408____426a4e3283(state, value_6, value_8, value_10, value_12, value_17, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_2981____ece9762c8e = False
def fn_chunk_react_virtual_mjs_t2p_fn_2981____ece9762c8e(state, local_t2p_l832_11000a4a39_0, local_t2p_l833_1647a4a6e9_1, local_t2p_l834_20f6b72b5c_2, local_t2p_l835_11a38ffe53_3, local_t2p_l836_70b0063153_4, local_t2p_l837_b176fe1916_5, local_t2p_l838_d87e7a1018_6, local_t2p_l839_a396722b54_7):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_2981____ece9762c8e"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_2981____ece9762c8e, unit_232313f05355, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac73ed8aef22, unit_b7330de0a65b, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_2981____ece9762c8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_2981____ece9762c8e = True
    with state._heap.frame(state, (local_t2p_l832_11000a4a39_0, local_t2p_l833_1647a4a6e9_1, local_t2p_l834_20f6b72b5c_2, local_t2p_l835_11a38ffe53_3, local_t2p_l836_70b0063153_4, local_t2p_l837_b176fe1916_5, local_t2p_l838_d87e7a1018_6, local_t2p_l839_a396722b54_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("run")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l840_306f836722_11 = value_11
                _roots.scopes[-1].append(local_t2p_l840_306f836722_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l840_306f836722_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("run")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("()=>{const entry=entries[0];if(entry==null?void 0:entry.borderBoxSize){const box=entry.borderBoxSize[0];if(box){handler({width:box.inlineSize,height:box.blockSize});return}}handler(getRect(element))}")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l832_11000a4a39_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l834_20f6b72b5c_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l835_11a38ffe53_3.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l839_a396722b54_7.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_3001____da6a4043d9(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _Cell(value_29)
                        value_31 = capture1.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture2.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture3.get()
                        value_36 = _storage._copy_e18b50ad06c684(value_35, True)
                        value_37 = _Cell(value_36)
                        return value_28(value_30, value_32, value_34, value_37)
                    return _Function(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_3001____da6a4043d9, invoke, clone, state._function_code(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_3001____da6a4043d9), (state, capture0, capture1, capture2, capture3,))
                value_38 = _roots.keep(value_28(value_21, value_23, value_25, value_27))
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_15, value_16, value_17, value_18, value_19, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l833_1647a4a6e9_1.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("options")
                _stmt_stack[-1].append(value_45)
                value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("useAnimationFrameWithResizeObserver")
                _stmt_stack[-1].append(value_48)
                value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_50)
                if value_51:
                    value_53 = _Cell("requestAnimationFrame")
                    _stmt_stack[-1].append(value_53)
                    value_54 = _Cell(True)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_53, value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_57)
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_59 = local_t2p_l840_306f836722_11
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _roots.keep(_Vector([value_62], 1))
                            local_t2p_l841_64d3f155f0_63 = _roots.bind(_Cell(value_63))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_65 = _roots.keep(local_t2p_l841_64d3f155f0_63)
                        value_66 = value_65
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = _Cell("requestAnimationFrame")
                    _stmt_stack[-1].append(value_68)
                    value_69 = _Cell(True)
                    _stmt_stack[-1].append(value_69)
                    value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_56, value_58, value_67, value_68, value_69)
                    _stmt_stack[-1].append(value_70)
                    value_52 = value_70
                else:
                    value_71 = local_t2p_l840_306f836722_11
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_75)
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    with _roots.heap.scope_context:
                        try:
                            value_77 = _Vector([], 0)
                            local_t2p_l842_6642327029_77 = _roots.bind(_Cell(value_77))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_79 = _roots.keep(local_t2p_l842_6642327029_77)
                        value_80 = value_79
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = _Cell("run")
                    _stmt_stack[-1].append(value_82)
                    value_83 = _Cell(True)
                    _stmt_stack[-1].append(value_83)
                    value_84 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_74, value_76, value_81, value_82, value_83)
                    _stmt_stack[-1].append(value_84)
                    value_52 = value_84
            except (_Return, _Thrown) as _stmt_error:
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
                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_85)
                return value_85
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_3340____a745355e70 = False
def fn_chunk_react_virtual_mjs_t2p_call_3340____a745355e70(state, local_t2p_l860_be2c5d7a16_0, local_t2p_l861_4b34706d3a_1, local_t2p_l862_a313879781_2, local_t2p_l863_185c50f04b_3, local_t2p_l864_9b48ecaf9c_4, local_t2p_l865_9958778c42_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_3340____a745355e70"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_3340____a745355e70, unit_e68ed830658d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_3340____a745355e70:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_3340____a745355e70 = True
    with state._heap.frame(state, (local_t2p_l860_be2c5d7a16_0, local_t2p_l861_4b34706d3a_1, local_t2p_l862_a313879781_2, local_t2p_l863_185c50f04b_3, local_t2p_l864_9b48ecaf9c_4, local_t2p_l865_9958778c42_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l860_be2c5d7a16_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l861_4b34706d3a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l865_9958778c42_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l862_a313879781_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l863_185c50f04b_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_fn_3340____307783866f(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_7060____daea200cad = False
def fn_chunk_react_virtual_mjs_t2p_fn_7060____daea200cad(state, local_t2p_l1416_b1b9360b0e_0, local_t2p_l1417_99a0287a9e_1, local_t2p_l1418_902e7ed3e9_2, local_t2p_l1419_3bca362783_3, local_t2p_l1420_5cc24457d0_4, local_t2p_l1421_7a7f85c6ff_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_7060____daea200cad"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_7060____daea200cad, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_7060____daea200cad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_7060____daea200cad = True
    with state._heap.frame(state, (local_t2p_l1416_b1b9360b0e_0, local_t2p_l1417_99a0287a9e_1, local_t2p_l1418_902e7ed3e9_2, local_t2p_l1419_3bca362783_3, local_t2p_l1420_5cc24457d0_4, local_t2p_l1421_7a7f85c6ff_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("node")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1422_0c1ef68a4a_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("index")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l1423_b61c97da51_13 = value_13
                _roots.scopes[-1].append(local_t2p_l1423_b61c97da51_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1422_0c1ef68a4a_9.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1418_902e7ed3e9_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("target")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l1423_b61c97da51_13
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    try:
                        value_25 = local_t2p_l1417_99a0287a9e_1.get()
                        local_t2p_l1424_668479c746_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l1424_668479c746_25)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l1424_668479c746_25
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = "indexFromElement"
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_28, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l1425_1dcc05f7da_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l1425_1dcc05f7da_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l1424_668479c746_25
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l1425_1dcc05f7da_32
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_35, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l1426_ff7fc8d328_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l1426_ff7fc8d328_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = local_t2p_l1426_ff7fc8d328_38
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l1424_668479c746_25
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = local_t2p_l1425_1dcc05f7da_32
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_46 = local_t2p_l1422_0c1ef68a4a_9.get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _roots.keep(_Vector([value_49], 1))
                            local_t2p_l1427_6d872f23b1_50 = _roots.bind(_Cell(value_50))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_52 = _roots.keep(local_t2p_l1427_6d872f23b1_50)
                        value_53 = value_52
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_41, value_43, value_45, value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = value_55
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_57)
            except (_Return, _Thrown) as _stmt_error:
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
                value_59 = local_t2p_l1422_0c1ef68a4a_9.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("isConnected")
                _stmt_stack[-1].append(value_63)
                value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_62, value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_65)
                value_67 = not (value_66)
                value_68 = value_67
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_70)
                if value_71:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_72 = local_t2p_l1417_99a0287a9e_1.get()
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell("observer")
                                _stmt_stack[-1].append(value_74)
                                value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_73, value_74)
                                _stmt_stack[-1].append(value_75)
                                local_t2p_l1428_22cf8ad1d7_75 = value_75
                                _roots.scopes[-1].append(local_t2p_l1428_22cf8ad1d7_75)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_77 = local_t2p_l1428_22cf8ad1d7_75
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = "unobserve"
                                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_78, value_81)
                                _stmt_stack[-1].append(value_82)
                                local_t2p_l1429_2adeb15a29_82 = value_82
                                _roots.scopes[-1].append(local_t2p_l1429_2adeb15a29_82)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_84 = local_t2p_l1428_22cf8ad1d7_75
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = local_t2p_l1429_2adeb15a29_82
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_85, value_87)
                                _stmt_stack[-1].append(value_88)
                                local_t2p_l1430_1111e09a5c_88 = value_88
                                _roots.scopes[-1].append(local_t2p_l1430_1111e09a5c_88)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_90 = local_t2p_l1430_1111e09a5c_88
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = local_t2p_l1428_22cf8ad1d7_75
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = local_t2p_l1429_2adeb15a29_82
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_96 = local_t2p_l1422_0c1ef68a4a_9.get()
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _roots.keep(_Vector([value_99], 1))
                                    local_t2p_l1431_9c67c33386_100 = _roots.bind(_Cell(value_100))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_102 = _roots.keep(local_t2p_l1431_9c67c33386_100)
                                value_103 = value_102
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_91, value_93, value_95, value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = value_105
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_107 = local_t2p_l1417_99a0287a9e_1.get()
                                _stmt_stack[-1].append(value_107)
                                value_108 = _Cell(value_107)
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell("elementsCache")
                                _stmt_stack[-1].append(value_109)
                                value_110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_108, value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = _Cell(value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfStart_282171____ad3381fc82(state, value_111)
                                _stmt_stack[-1].append(value_112)
                                local_t2p_l1432_f66f0d12da_112 = _roots.bind(_Cell(value_112))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_114 = local_t2p_l1432_f66f0d12da_112.get()
                                _stmt_stack[-1].append(value_114)
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell(0.0)
                                _stmt_stack[-1].append(value_116)
                                value_117 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_115, value_116)
                                local_t2p_l1433_0edc1c16a8_117 = value_117
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_119 = None
                                try:
                                    try:
                                        def value_121():
                                            nonlocal local_t2p_l1433_0edc1c16a8_117
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_122 = local_t2p_l1433_0edc1c16a8_117
                                                        value_123 = value_122 >= 0.0
                                                        value_124 = value_123
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_124:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_125 = local_t2p_l1432_f66f0d12da_112.get()
                                                                _stmt_stack[-1].append(value_125)
                                                                value_126 = _Cell(value_125)
                                                                _stmt_stack[-1].append(value_126)
                                                                value_127 = local_t2p_l1433_0edc1c16a8_117
                                                                value_128 = _Cell(value_127)
                                                                _stmt_stack[-1].append(value_128)
                                                                value_129 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_287012____0c06e1dc07(state, value_126, value_128)
                                                                _stmt_stack[-1].append(value_129)
                                                                value_130 = _Cell(value_129)
                                                                _stmt_stack[-1].append(value_130)
                                                                value_131 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayOf_396999____4efb32e275(state, value_130)
                                                                _stmt_stack[-1].append(value_131)
                                                                local_t2p_l1434_1598aff987_131 = _roots.bind(_Cell(value_131))
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        local_t2p_l1435_bc94475ec9_132 = _roots.bind(_Cell(None, False))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_134 = None
                                                                        try:
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_136 = local_t2p_l1434_1598aff987_131.get()
                                                                                    _stmt_stack[-1].append(value_136)
                                                                                    value_137 = _Cell(value_136)
                                                                                    _stmt_stack[-1].append(value_137)
                                                                                    value_138 = _Cell(0.0)
                                                                                    _stmt_stack[-1].append(value_138)
                                                                                    value_139 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_137, value_138)
                                                                                    _stmt_stack[-1].append(value_139)
                                                                                    local_t2p_l1435_bc94475ec9_132.value = value_139
                                                                            except _Thrown as value_135:
                                                                                if value_135.type_key == "_exception_e18b50ad06c684":
                                                                                    with _roots.heap.scope_context:
                                                                                        local_t2p_l1436_130cf73c22_139 = _roots.bind(_Cell(value_135.value))
                                                                                        with _roots.heap.statement_context:
                                                                                            value_141 = None
                                                                                            try:
                                                                                                try:
                                                                                                    def value_143():
                                                                                                        nonlocal local_t2p_l1433_0edc1c16a8_117
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_144 = None
                                                                                                            try:
                                                                                                                try:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_146 = local_t2p_l1434_1598aff987_131.get()
                                                                                                                        _stmt_stack[-1].append(value_146)
                                                                                                                        value_147 = _Cell(value_146)
                                                                                                                        _stmt_stack[-1].append(value_147)
                                                                                                                        value_148 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_147)
                                                                                                                except _Thrown as value_145:
                                                                                                                    if value_145.type_key == "_exception_e18b50ad06c684":
                                                                                                                        with _roots.heap.scope_context:
                                                                                                                            local_t2p_l1437_9a268fad33_148 = _roots.bind(_Cell(value_145.value))
                                                                                                                    else:
                                                                                                                        raise
                                                                                                            except BaseException as value_145:
                                                                                                                value_144 = value_145
                                                                                                            if not isinstance(value_144, (_Exit, _Abort)):
                                                                                                                try:
                                                                                                                    with _Unwinding(state, value_144):
                                                                                                                        pass
                                                                                                                except BaseException as value_145:
                                                                                                                    value_144 = value_145
                                                                                                            if value_144 is not None:
                                                                                                                raise value_144
                                                                                                    value_143()
                                                                                                except _Thrown as value_142:
                                                                                                    if value_142.type_key == "_exception_e18b50ad06c684":
                                                                                                        with _roots.heap.scope_context:
                                                                                                            local_t2p_l1438_abc0c0ef06_149 = _roots.bind(_Cell(value_142.value))
                                                                                                    else:
                                                                                                        raise
                                                                                            except BaseException as value_142:
                                                                                                value_141 = value_142
                                                                                            if not isinstance(value_141, (_Exit, _Abort)):
                                                                                                try:
                                                                                                    with _Unwinding(state, value_141):
                                                                                                        pass
                                                                                                except BaseException as value_142:
                                                                                                    value_141 = value_142
                                                                                            if value_141 is not None:
                                                                                                raise value_141
                                                                                        with _roots.heap.statement_context:
                                                                                            value_151 = local_t2p_l1436_130cf73c22_139.get()
                                                                                            _stmt_stack[-1].append(value_151)
                                                                                            raise _Thrown("_exception_e18b50ad06c684", value_151, True)
                                                                                else:
                                                                                    raise
                                                                        except BaseException as value_135:
                                                                            value_134 = value_135
                                                                        if not isinstance(value_134, (_Exit, _Abort)):
                                                                            try:
                                                                                with _Unwinding(state, value_134):
                                                                                    pass
                                                                            except BaseException as value_135:
                                                                                value_134 = value_135
                                                                        if value_134 is not None:
                                                                            raise value_134
                                                                    value_152 = local_t2p_l1435_bc94475ec9_132.get()
                                                                    _stmt_stack[-1].append(value_152)
                                                                    value_153 = value_152
                                                                local_t2p_l1439_1cd52adf1f_153 = value_153
                                                                _roots.scopes[-1].append(local_t2p_l1439_1cd52adf1f_153)
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        local_t2p_l1440_c582685831_154 = _roots.bind(_Cell(None, False))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_156 = None
                                                                        try:
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_158 = local_t2p_l1434_1598aff987_131.get()
                                                                                    _stmt_stack[-1].append(value_158)
                                                                                    value_159 = _Cell(value_158)
                                                                                    _stmt_stack[-1].append(value_159)
                                                                                    value_160 = _Cell(1.0)
                                                                                    _stmt_stack[-1].append(value_160)
                                                                                    value_161 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_159, value_160)
                                                                                    _stmt_stack[-1].append(value_161)
                                                                                    local_t2p_l1440_c582685831_154.value = value_161
                                                                            except _Thrown as value_157:
                                                                                if value_157.type_key == "_exception_e18b50ad06c684":
                                                                                    with _roots.heap.scope_context:
                                                                                        local_t2p_l1441_1104785d51_161 = _roots.bind(_Cell(value_157.value))
                                                                                        with _roots.heap.statement_context:
                                                                                            value_163 = None
                                                                                            try:
                                                                                                try:
                                                                                                    def value_165():
                                                                                                        nonlocal local_t2p_l1433_0edc1c16a8_117
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_166 = None
                                                                                                            try:
                                                                                                                try:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_168 = local_t2p_l1434_1598aff987_131.get()
                                                                                                                        _stmt_stack[-1].append(value_168)
                                                                                                                        value_169 = _Cell(value_168)
                                                                                                                        _stmt_stack[-1].append(value_169)
                                                                                                                        value_170 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_169)
                                                                                                                except _Thrown as value_167:
                                                                                                                    if value_167.type_key == "_exception_e18b50ad06c684":
                                                                                                                        with _roots.heap.scope_context:
                                                                                                                            local_t2p_l1442_929abd217e_170 = _roots.bind(_Cell(value_167.value))
                                                                                                                    else:
                                                                                                                        raise
                                                                                                            except BaseException as value_167:
                                                                                                                value_166 = value_167
                                                                                                            if not isinstance(value_166, (_Exit, _Abort)):
                                                                                                                try:
                                                                                                                    with _Unwinding(state, value_166):
                                                                                                                        pass
                                                                                                                except BaseException as value_167:
                                                                                                                    value_166 = value_167
                                                                                                            if value_166 is not None:
                                                                                                                raise value_166
                                                                                                    value_165()
                                                                                                except _Thrown as value_164:
                                                                                                    if value_164.type_key == "_exception_e18b50ad06c684":
                                                                                                        with _roots.heap.scope_context:
                                                                                                            local_t2p_l1443_15e02f24ea_171 = _roots.bind(_Cell(value_164.value))
                                                                                                    else:
                                                                                                        raise
                                                                                            except BaseException as value_164:
                                                                                                value_163 = value_164
                                                                                            if not isinstance(value_163, (_Exit, _Abort)):
                                                                                                try:
                                                                                                    with _Unwinding(state, value_163):
                                                                                                        pass
                                                                                                except BaseException as value_164:
                                                                                                    value_163 = value_164
                                                                                            if value_163 is not None:
                                                                                                raise value_163
                                                                                        with _roots.heap.statement_context:
                                                                                            value_173 = local_t2p_l1441_1104785d51_161.get()
                                                                                            _stmt_stack[-1].append(value_173)
                                                                                            raise _Thrown("_exception_e18b50ad06c684", value_173, True)
                                                                                else:
                                                                                    raise
                                                                        except BaseException as value_157:
                                                                            value_156 = value_157
                                                                        if not isinstance(value_156, (_Exit, _Abort)):
                                                                            try:
                                                                                with _Unwinding(state, value_156):
                                                                                    pass
                                                                            except BaseException as value_157:
                                                                                value_156 = value_157
                                                                        if value_156 is not None:
                                                                            raise value_156
                                                                    value_174 = local_t2p_l1440_c582685831_154.get()
                                                                    _stmt_stack[-1].append(value_174)
                                                                    value_175 = value_174
                                                                local_t2p_l1444_54e75e0d24_175 = value_175
                                                                _roots.scopes[-1].append(local_t2p_l1444_54e75e0d24_175)
                                                            with _roots.heap.statement_context:
                                                                value_177 = local_t2p_l1434_1598aff987_131.get()
                                                                _stmt_stack[-1].append(value_177)
                                                                value_178 = _Cell(value_177)
                                                                _stmt_stack[-1].append(value_178)
                                                                value_179 = _Cell(2.0)
                                                                _stmt_stack[-1].append(value_179)
                                                                value_180 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsDestructureFinish_39875_9482055e31(state, value_178, value_179)
                                                            with _roots.heap.statement_context:
                                                                value_181 = local_t2p_l1444_54e75e0d24_175
                                                                value_182 = _Cell(value_181)
                                                                _stmt_stack[-1].append(value_182)
                                                                value_183 = local_t2p_l1422_0c1ef68a4a_9.get()
                                                                _stmt_stack[-1].append(value_183)
                                                                value_184 = _Cell(value_183)
                                                                _stmt_stack[-1].append(value_184)
                                                                value_185 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_184)
                                                                _stmt_stack[-1].append(value_185)
                                                                value_186 = _Cell(value_185)
                                                                _stmt_stack[-1].append(value_186)
                                                                value_187 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_182, value_186)
                                                                value_188 = value_187
                                                                value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_188,))
                                                                _stmt_stack[-1].append(value_189)
                                                                value_190 = _Cell(value_189)
                                                                _stmt_stack[-1].append(value_190)
                                                                value_191 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_190)
                                                                if value_191:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_192 = local_t2p_l1417_99a0287a9e_1.get()
                                                                                _stmt_stack[-1].append(value_192)
                                                                                value_193 = _Cell(value_192)
                                                                                _stmt_stack[-1].append(value_193)
                                                                                value_194 = _Cell("elementsCache")
                                                                                _stmt_stack[-1].append(value_194)
                                                                                value_195 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_193, value_194)
                                                                                _stmt_stack[-1].append(value_195)
                                                                                local_t2p_l1445_e3624a5e63_195 = value_195
                                                                                _roots.scopes[-1].append(local_t2p_l1445_e3624a5e63_195)
                                                                            with _roots.heap.statement_context:
                                                                                value_197 = local_t2p_l1445_e3624a5e63_195
                                                                                value_198 = _Cell(value_197)
                                                                                _stmt_stack[-1].append(value_198)
                                                                                value_199 = "delete"
                                                                                value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_199,))
                                                                                _stmt_stack[-1].append(value_200)
                                                                                value_201 = _Cell(value_200)
                                                                                _stmt_stack[-1].append(value_201)
                                                                                value_202 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_198, value_201)
                                                                                _stmt_stack[-1].append(value_202)
                                                                                local_t2p_l1446_00fdbe6111_202 = value_202
                                                                                _roots.scopes[-1].append(local_t2p_l1446_00fdbe6111_202)
                                                                            with _roots.heap.statement_context:
                                                                                value_204 = local_t2p_l1445_e3624a5e63_195
                                                                                value_205 = _Cell(value_204)
                                                                                _stmt_stack[-1].append(value_205)
                                                                                value_206 = local_t2p_l1446_00fdbe6111_202
                                                                                value_207 = _Cell(value_206)
                                                                                _stmt_stack[-1].append(value_207)
                                                                                value_208 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_205, value_207)
                                                                                _stmt_stack[-1].append(value_208)
                                                                                local_t2p_l1447_d40dc0db3a_208 = value_208
                                                                                _roots.scopes[-1].append(local_t2p_l1447_d40dc0db3a_208)
                                                                            value_210 = local_t2p_l1447_d40dc0db3a_208
                                                                            value_211 = _Cell(value_210)
                                                                            _stmt_stack[-1].append(value_211)
                                                                            value_212 = local_t2p_l1445_e3624a5e63_195
                                                                            value_213 = _Cell(value_212)
                                                                            _stmt_stack[-1].append(value_213)
                                                                            value_214 = local_t2p_l1446_00fdbe6111_202
                                                                            value_215 = _Cell(value_214)
                                                                            _stmt_stack[-1].append(value_215)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_216 = local_t2p_l1439_1cd52adf1f_153
                                                                                    value_217 = _Cell(value_216)
                                                                                    value_218 = _Vector([value_217], 1)
                                                                                    local_t2p_l1448_57f6fbc394_218 = _roots.bind(_Cell(value_218))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_220 = _roots.keep(local_t2p_l1448_57f6fbc394_218)
                                                                                value_221 = value_220
                                                                            value_222 = _Cell(value_221)
                                                                            _stmt_stack[-1].append(value_222)
                                                                            value_223 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_211, value_213, value_215, value_222)
                                                                            _stmt_stack[-1].append(value_223)
                                                                            value_224 = value_223
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
                                                                else:
                                                                    pass
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_225 = local_t2p_l1432_f66f0d12da_112.get()
                                                            _stmt_stack[-1].append(value_225)
                                                            value_226 = _Cell(value_225)
                                                            _stmt_stack[-1].append(value_226)
                                                            value_227 = local_t2p_l1433_0edc1c16a8_117
                                                            value_228 = value_227 + 1.0
                                                            value_229 = _Cell(value_228)
                                                            _stmt_stack[-1].append(value_229)
                                                            value_230 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_226, value_229)
                                                            local_t2p_l1433_0edc1c16a8_117 = value_230
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_121()
                                    except _Thrown as value_120:
                                        if value_120.type_key == "_exception_e18b50ad06c684":
                                            with _roots.heap.scope_context:
                                                local_t2p_l1449_bccc8241d6_230 = _roots.bind(_Cell(value_120.value))
                                                with _roots.heap.statement_context:
                                                    value_232 = None
                                                    try:
                                                        try:
                                                            def value_234():
                                                                nonlocal local_t2p_l1433_0edc1c16a8_117
                                                                with _roots.heap.statement_context:
                                                                    value_235 = local_t2p_l1432_f66f0d12da_112.get()
                                                                    _stmt_stack[-1].append(value_235)
                                                                    value_236 = _Cell(value_235)
                                                                    _stmt_stack[-1].append(value_236)
                                                                    value_237 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_236)
                                                            value_234()
                                                        except _Thrown as value_233:
                                                            if value_233.type_key == "_exception_e18b50ad06c684":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l1450_b5967a632e_237 = _roots.bind(_Cell(value_233.value))
                                                            else:
                                                                raise
                                                    except BaseException as value_233:
                                                        value_232 = value_233
                                                    if not isinstance(value_232, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_232):
                                                                pass
                                                        except BaseException as value_233:
                                                            value_232 = value_233
                                                    if value_232 is not None:
                                                        raise value_232
                                                _stmt_stack.append([])
                                                try:
                                                    value_239 = local_t2p_l1449_bccc8241d6_230.get()
                                                    _stmt_stack[-1].append(value_239)
                                                    raise _Thrown("_exception_e18b50ad06c684", value_239, True)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                except BaseException as value_120:
                                    value_119 = value_120
                                if not isinstance(value_119, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_119):
                                            def value_240():
                                                nonlocal local_t2p_l1433_0edc1c16a8_117
                                                _stmt_stack.append([])
                                                try:
                                                    value_241 = local_t2p_l1432_f66f0d12da_112.get()
                                                    _stmt_stack[-1].append(value_241)
                                                    value_242 = _Cell(value_241)
                                                    _stmt_stack[-1].append(value_242)
                                                    value_243 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_242)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_240()
                                    except BaseException as value_120:
                                        value_119 = value_120
                                if value_119 is not None:
                                    raise value_119
                    _stmt_stack.append([])
                    try:
                        value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_244)
                        raise _Return(value_244)
                    except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    try:
                        value_245 = local_t2p_l1417_99a0287a9e_1.get()
                        local_t2p_l1451_1d76c18c75_245 = value_245
                        _roots.scopes[-1].append(local_t2p_l1451_1d76c18c75_245)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_247 = local_t2p_l1451_1d76c18c75_245
                        value_248 = _Cell(value_247)
                        _stmt_stack[-1].append(value_248)
                        value_249 = "isIndexInRange"
                        value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_249,))
                        _stmt_stack[-1].append(value_250)
                        value_251 = _Cell(value_250)
                        _stmt_stack[-1].append(value_251)
                        value_252 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_248, value_251)
                        _stmt_stack[-1].append(value_252)
                        local_t2p_l1452_e5cf3b933a_252 = value_252
                        _roots.scopes[-1].append(local_t2p_l1452_e5cf3b933a_252)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_254 = local_t2p_l1451_1d76c18c75_245
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = local_t2p_l1452_e5cf3b933a_252
                        value_257 = _Cell(value_256)
                        _stmt_stack[-1].append(value_257)
                        value_258 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_255, value_257)
                        _stmt_stack[-1].append(value_258)
                        local_t2p_l1453_f235627b99_258 = value_258
                        _roots.scopes[-1].append(local_t2p_l1453_f235627b99_258)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_260 = local_t2p_l1453_f235627b99_258
                    value_261 = _Cell(value_260)
                    _stmt_stack[-1].append(value_261)
                    value_262 = local_t2p_l1451_1d76c18c75_245
                    value_263 = _Cell(value_262)
                    _stmt_stack[-1].append(value_263)
                    value_264 = local_t2p_l1452_e5cf3b933a_252
                    value_265 = _Cell(value_264)
                    _stmt_stack[-1].append(value_265)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_266 = local_t2p_l1423_b61c97da51_13
                            value_267 = _Cell(value_266)
                            _stmt_stack[-1].append(value_267)
                            value_268 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_267)
                            _stmt_stack[-1].append(value_268)
                            value_269 = _Cell(value_268)
                            _stmt_stack[-1].append(value_269)
                            value_270 = _roots.keep(_Vector([value_269], 1))
                            local_t2p_l1454_ea662182fb_270 = _roots.bind(_Cell(value_270))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_272 = _roots.keep(local_t2p_l1454_ea662182fb_270)
                        value_273 = value_272
                    value_274 = _Cell(value_273)
                    _stmt_stack[-1].append(value_274)
                    value_275 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_261, value_263, value_265, value_274)
                    _stmt_stack[-1].append(value_275)
                    value_276 = value_275
                value_277 = _Cell(value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_277)
                value_279 = not (value_278)
                value_280 = value_279
                value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_280,))
                _stmt_stack[-1].append(value_281)
                value_282 = _Cell(value_281)
                _stmt_stack[-1].append(value_282)
                value_283 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_282)
                if value_283:
                    _stmt_stack.append([])
                    try:
                        value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_284)
                        raise _Return(value_284)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_285 = local_t2p_l1417_99a0287a9e_1.get()
                        local_t2p_l1455_12aa55b642_285 = value_285
                        _roots.scopes[-1].append(local_t2p_l1455_12aa55b642_285)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_287 = local_t2p_l1455_12aa55b642_285
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = "shouldMeasureDuringScroll"
                        value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_289,))
                        _stmt_stack[-1].append(value_290)
                        value_291 = _Cell(value_290)
                        _stmt_stack[-1].append(value_291)
                        value_292 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_288, value_291)
                        _stmt_stack[-1].append(value_292)
                        local_t2p_l1456_c9ca9afa10_292 = value_292
                        _roots.scopes[-1].append(local_t2p_l1456_c9ca9afa10_292)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_294 = local_t2p_l1455_12aa55b642_285
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        value_296 = local_t2p_l1456_c9ca9afa10_292
                        value_297 = _Cell(value_296)
                        _stmt_stack[-1].append(value_297)
                        value_298 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_295, value_297)
                        _stmt_stack[-1].append(value_298)
                        local_t2p_l1457_fed9838c88_298 = value_298
                        _roots.scopes[-1].append(local_t2p_l1457_fed9838c88_298)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_300 = local_t2p_l1457_fed9838c88_298
                    value_301 = _Cell(value_300)
                    _stmt_stack[-1].append(value_301)
                    value_302 = local_t2p_l1455_12aa55b642_285
                    value_303 = _Cell(value_302)
                    _stmt_stack[-1].append(value_303)
                    value_304 = local_t2p_l1456_c9ca9afa10_292
                    value_305 = _Cell(value_304)
                    _stmt_stack[-1].append(value_305)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_306 = local_t2p_l1423_b61c97da51_13
                            value_307 = _Cell(value_306)
                            _stmt_stack[-1].append(value_307)
                            value_308 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_307)
                            _stmt_stack[-1].append(value_308)
                            value_309 = _Cell(value_308)
                            _stmt_stack[-1].append(value_309)
                            value_310 = _roots.keep(_Vector([value_309], 1))
                            local_t2p_l1458_85e10000f8_310 = _roots.bind(_Cell(value_310))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_312 = _roots.keep(local_t2p_l1458_85e10000f8_310)
                        value_313 = value_312
                    value_314 = _Cell(value_313)
                    _stmt_stack[-1].append(value_314)
                    value_315 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_301, value_303, value_305, value_314)
                    _stmt_stack[-1].append(value_315)
                    value_316 = value_315
                value_317 = _Cell(value_316)
                _stmt_stack[-1].append(value_317)
                value_318 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_317)
                if value_318:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_319 = local_t2p_l1417_99a0287a9e_1.get()
                                local_t2p_l1459_5bea5bb229_319 = value_319
                                _roots.scopes[-1].append(local_t2p_l1459_5bea5bb229_319)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_321 = local_t2p_l1459_5bea5bb229_319
                                value_322 = _Cell(value_321)
                                _stmt_stack[-1].append(value_322)
                                value_323 = "resizeItem"
                                value_324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_323,))
                                _stmt_stack[-1].append(value_324)
                                value_325 = _Cell(value_324)
                                _stmt_stack[-1].append(value_325)
                                value_326 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_322, value_325)
                                _stmt_stack[-1].append(value_326)
                                local_t2p_l1460_7bb92ece33_326 = value_326
                                _roots.scopes[-1].append(local_t2p_l1460_7bb92ece33_326)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_328 = local_t2p_l1459_5bea5bb229_319
                                value_329 = _Cell(value_328)
                                _stmt_stack[-1].append(value_329)
                                value_330 = local_t2p_l1460_7bb92ece33_326
                                value_331 = _Cell(value_330)
                                _stmt_stack[-1].append(value_331)
                                value_332 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_329, value_331)
                                _stmt_stack[-1].append(value_332)
                                local_t2p_l1461_aebc4dd60f_332 = value_332
                                _roots.scopes[-1].append(local_t2p_l1461_aebc4dd60f_332)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_334 = local_t2p_l1461_aebc4dd60f_332
                            value_335 = _Cell(value_334)
                            _stmt_stack[-1].append(value_335)
                            value_336 = local_t2p_l1459_5bea5bb229_319
                            value_337 = _Cell(value_336)
                            _stmt_stack[-1].append(value_337)
                            value_338 = local_t2p_l1460_7bb92ece33_326
                            value_339 = _Cell(value_338)
                            _stmt_stack[-1].append(value_339)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_340 = local_t2p_l1423_b61c97da51_13
                                    value_341 = _Cell(value_340)
                                    _stmt_stack[-1].append(value_341)
                                    value_342 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_341)
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = _Cell(value_342)
                                    _stmt_stack[-1].append(value_343)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_344 = local_t2p_l1417_99a0287a9e_1.get()
                                            _stmt_stack[-1].append(value_344)
                                            value_345 = _Cell(value_344)
                                            _stmt_stack[-1].append(value_345)
                                            value_346 = _Cell("options")
                                            _stmt_stack[-1].append(value_346)
                                            value_347 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_345, value_346)
                                            _stmt_stack[-1].append(value_347)
                                            local_t2p_l1462_2b7c72c32e_347 = value_347
                                            _roots.scopes[-1].append(local_t2p_l1462_2b7c72c32e_347)
                                        with _roots.heap.statement_context:
                                            value_349 = local_t2p_l1462_2b7c72c32e_347
                                            value_350 = _Cell(value_349)
                                            _stmt_stack[-1].append(value_350)
                                            value_351 = "measureElement"
                                            value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_351,))
                                            _stmt_stack[-1].append(value_352)
                                            value_353 = _Cell(value_352)
                                            _stmt_stack[-1].append(value_353)
                                            value_354 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_350, value_353)
                                            _stmt_stack[-1].append(value_354)
                                            local_t2p_l1463_1d138152f1_354 = value_354
                                            _roots.scopes[-1].append(local_t2p_l1463_1d138152f1_354)
                                        with _roots.heap.statement_context:
                                            value_356 = local_t2p_l1462_2b7c72c32e_347
                                            value_357 = _Cell(value_356)
                                            _stmt_stack[-1].append(value_357)
                                            value_358 = local_t2p_l1463_1d138152f1_354
                                            value_359 = _Cell(value_358)
                                            _stmt_stack[-1].append(value_359)
                                            value_360 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_357, value_359)
                                            _stmt_stack[-1].append(value_360)
                                            local_t2p_l1464_3128207296_360 = value_360
                                            _roots.scopes[-1].append(local_t2p_l1464_3128207296_360)
                                        value_362 = local_t2p_l1464_3128207296_360
                                        value_363 = _Cell(value_362)
                                        _stmt_stack[-1].append(value_363)
                                        value_364 = local_t2p_l1462_2b7c72c32e_347
                                        value_365 = _Cell(value_364)
                                        _stmt_stack[-1].append(value_365)
                                        value_366 = local_t2p_l1463_1d138152f1_354
                                        value_367 = _Cell(value_366)
                                        _stmt_stack[-1].append(value_367)
                                        def value_368():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_369 = local_t2p_l1422_0c1ef68a4a_9.get()
                                                    _stmt_stack[-1].append(value_369)
                                                    value_370 = _Cell(value_369)
                                                    _stmt_stack[-1].append(value_370)
                                                    value_371 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_370)
                                                    _stmt_stack[-1].append(value_371)
                                                    value_372 = _Cell(value_371)
                                                    _stmt_stack[-1].append(value_372)
                                                    value_373 = local_t2p_l1418_902e7ed3e9_2.get()
                                                    _stmt_stack[-1].append(value_373)
                                                    value_374 = _Cell(value_373)
                                                    _stmt_stack[-1].append(value_374)
                                                    value_375 = local_t2p_l1417_99a0287a9e_1.get()
                                                    _stmt_stack[-1].append(value_375)
                                                    value_376 = _Cell(value_375)
                                                    _stmt_stack[-1].append(value_376)
                                                    value_377 = _roots.keep(_Vector([value_372, value_374, value_376], 3))
                                                    local_t2p_l1465_f4a0fcda21_377 = _roots.bind(_Cell(value_377))
                                                value_379 = _roots.keep(local_t2p_l1465_f4a0fcda21_377)
                                                value_380 = value_379
                                            return value_380
                                        value_381 = _roots.keep(value_368())
                                        value_382 = _Cell(value_381)
                                        _stmt_stack[-1].append(value_382)
                                        value_383 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_363, value_365, value_367, value_382)
                                        _stmt_stack[-1].append(value_383)
                                        value_384 = value_383
                                    value_385 = _Cell(value_384)
                                    _stmt_stack[-1].append(value_385)
                                    value_386 = _roots.keep(_Vector([value_343, value_385], 2))
                                    local_t2p_l1466_d158c475a8_386 = _roots.bind(_Cell(value_386))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_388 = _roots.keep(local_t2p_l1466_d158c475a8_386)
                                value_389 = value_388
                            value_390 = _Cell(value_389)
                            _stmt_stack[-1].append(value_390)
                            value_391 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_335, value_337, value_339, value_390)
                            _stmt_stack[-1].append(value_391)
                            value_392 = value_391
                    except (_Return, _Thrown) as _stmt_error:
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
                value_393 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_393)
                raise _Return(value_393)
            except (_Return, _Thrown) as _stmt_error:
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

def fn_chunk_react_virtual_mjs_t2p_call_7060____fa99d41909(state, local_t2p_l1467_43e691ddd3_0, local_t2p_l1468_99361554e0_1, local_t2p_l1469_c888454b4f_2, local_t2p_l1470_f9526dd42e_3, local_t2p_l1471_c1b24d0379_4, local_t2p_l1472_3e9a4efca9_5, local_t2p_l1473_33b15d7068_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_7060____fa99d41909"
    with state._heap.frame(state, (local_t2p_l1467_43e691ddd3_0, local_t2p_l1468_99361554e0_1, local_t2p_l1469_c888454b4f_2, local_t2p_l1470_f9526dd42e_3, local_t2p_l1471_c1b24d0379_4, local_t2p_l1472_3e9a4efca9_5, local_t2p_l1473_33b15d7068_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1467_43e691ddd3_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1468_99361554e0_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1469_c888454b4f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1473_33b15d7068_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1470_f9526dd42e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1471_c1b24d0379_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = fn_chunk_react_virtual_mjs_t2p_fn_7060____daea200cad(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_7716____d9e7d3294b = False
def fn_chunk_react_virtual_mjs_t2p_call_7716____d9e7d3294b(state, local_t2p_l1576_0335a5efcf_0, local_t2p_l1577_59efa7a20f_1, local_t2p_l1578_7ac6d9586f_2, local_t2p_l1579_8206e46504_3, local_t2p_l1580_1909955480_4, local_t2p_l1581_2d87df055c_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_7716____d9e7d3294b"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_7716____d9e7d3294b, unit_b7330de0a65b, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_7716____d9e7d3294b:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_7716____d9e7d3294b = True
    with state._heap.frame(state, (local_t2p_l1576_0335a5efcf_0, local_t2p_l1577_59efa7a20f_1, local_t2p_l1578_7ac6d9586f_2, local_t2p_l1579_8206e46504_3, local_t2p_l1580_1909955480_4, local_t2p_l1581_2d87df055c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1576_0335a5efcf_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1577_59efa7a20f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1581_2d87df055c_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1578_7ac6d9586f_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1579_8206e46504_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1581_2d87df055c_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_fn_7716____eb3bad33db(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_10589___0d3f4a9304 = False
def fn_chunk_react_virtual_mjs_t2p_call_10589___0d3f4a9304(state, local_t2p_l1803_f4c2f3757b_0, local_t2p_l1804_e97a3c71a2_1, local_t2p_l1805_e6b1443515_2, local_t2p_l1806_b3808705ac_3, local_t2p_l1807_3763327257_4, local_t2p_l1808_8d3b704df6_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_10589___0d3f4a9304"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_10589___0d3f4a9304, unit_4b904c3060f4, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_10589___0d3f4a9304:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_0 as unit_4b904c3060f4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_10589___0d3f4a9304 = True
    with state._heap.frame(state, (local_t2p_l1803_f4c2f3757b_0, local_t2p_l1804_e97a3c71a2_1, local_t2p_l1805_e6b1443515_2, local_t2p_l1806_b3808705ac_3, local_t2p_l1807_3763327257_4, local_t2p_l1808_8d3b704df6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1803_f4c2f3757b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1804_e97a3c71a2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1808_8d3b704df6_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1805_e6b1443515_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1806_b3808705ac_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1808_8d3b704df6_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_fn_10589____ad0231573a(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_11705___9f53b7b3e2 = False
def fn_chunk_react_virtual_mjs_t2p_call_11705___9f53b7b3e2(state, local_t2p_l1926_14e96e0839_0, local_t2p_l1927_99582d3672_1, local_t2p_l1928_f233828936_2, local_t2p_l1929_4085aa7148_3, local_t2p_l1930_d101fcf8e2_4, local_t2p_l1931_a8be34675c_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_11705___9f53b7b3e2"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_11705___9f53b7b3e2, unit_408a44ecdc23, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_11705___9f53b7b3e2:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_11705___9f53b7b3e2 = True
    with state._heap.frame(state, (local_t2p_l1926_14e96e0839_0, local_t2p_l1927_99582d3672_1, local_t2p_l1928_f233828936_2, local_t2p_l1929_4085aa7148_3, local_t2p_l1930_d101fcf8e2_4, local_t2p_l1931_a8be34675c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1926_14e96e0839_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1927_99582d3672_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1931_a8be34675c_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1928_f233828936_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1929_4085aa7148_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1931_a8be34675c_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_fn_11705____2a2d956b65(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_12830___56aa17f215 = False
def fn_chunk_react_virtual_mjs_t2p_call_12830___56aa17f215(state, local_t2p_l2070_dfad6d69bb_0, local_t2p_l2071_b6da5a1728_1, local_t2p_l2072_1a51a01082_2, local_t2p_l2073_d9ae32f1cd_3, local_t2p_l2074_aa09c032c7_4, local_t2p_l2075_a1551d4a7a_5, local_t2p_l2076_9111a9729a_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_12830___56aa17f215"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_12830___56aa17f215, unit_4b904c3060f4
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_12830___56aa17f215:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_0 as unit_4b904c3060f4
        _linked_fn_chunk_react_virtual_mjs_t2p_call_12830___56aa17f215 = True
    with state._heap.frame(state, (local_t2p_l2070_dfad6d69bb_0, local_t2p_l2071_b6da5a1728_1, local_t2p_l2072_1a51a01082_2, local_t2p_l2073_d9ae32f1cd_3, local_t2p_l2074_aa09c032c7_4, local_t2p_l2075_a1551d4a7a_5, local_t2p_l2076_9111a9729a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2070_dfad6d69bb_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2071_b6da5a1728_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2072_1a51a01082_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2076_9111a9729a_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2073_d9ae32f1cd_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2074_aa09c032c7_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_fn_12830____7830b16236(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_19709____e4eab5006f = False
def fn_chunk_react_virtual_mjs_t2p_fn_19709____e4eab5006f(state, local_t2p_l2745_c3a590ed24_0, local_t2p_l2746_7441c9b066_1, local_t2p_l2747_90802e0a88_2, local_t2p_l2748_e8f13c4662_3, local_t2p_l2749_60afa86d19_4, local_t2p_l2750_14e7bdb24f_5, local_t2p_l2751_aff6bbbb2e_6, local_t2p_l2752_685f9fc9f1_7, local_t2p_l2753_88e58148f8_8):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_19709____e4eab5006f"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_19709____e4eab5006f, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_19709____e4eab5006f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_19709____e4eab5006f = True
    with state._heap.frame(state, (local_t2p_l2745_c3a590ed24_0, local_t2p_l2746_7441c9b066_1, local_t2p_l2747_90802e0a88_2, local_t2p_l2748_e8f13c4662_3, local_t2p_l2749_60afa86d19_4, local_t2p_l2750_14e7bdb24f_5, local_t2p_l2751_aff6bbbb2e_6, local_t2p_l2752_685f9fc9f1_7, local_t2p_l2753_88e58148f8_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l2752_685f9fc9f1_7.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_11, value_13)
                        value_15 = value_14
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l2754_1df047e3be_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l2754_1df047e3be_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = local_t2p_l2754_1df047e3be_16
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                    if value_20:
                        value_22 = local_t2p_l2754_1df047e3be_16
                        value_21 = value_22
                    else:
                        value_23 = local_t2p_l2753_88e58148f8_8.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_24, value_26)
                        value_28 = value_27
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_21 = value_29
                    value_30 = _roots.keep(value_21)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_31)
                if value_32:
                    with _roots.heap.scope_context:
                        try:
                            value_34 = _Vector([], 0)
                            local_t2p_l2755_79742ea864_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l2755_79742ea864_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_33 = value_39
                else:
                    value_40 = local_t2p_l2749_60afa86d19_4.get()
                    _stmt_stack[-1].append(value_40)
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_42)
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_44 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_44)
                                    local_t2p_l2756_a687941855_44 = value_44
                                    _roots.scopes[-1].append(local_t2p_l2756_a687941855_44)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_46 = local_t2p_l2756_a687941855_44
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell("startIndex")
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = local_t2p_l2752_685f9fc9f1_7.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_47, value_48, value_50)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_52 = local_t2p_l2756_a687941855_44
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell("endIndex")
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = local_t2p_l2753_88e58148f8_8.get()
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_53, value_54, value_56)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_58 = local_t2p_l2756_a687941855_44
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell("overscan")
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = local_t2p_l2750_14e7bdb24f_5.get()
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_59, value_60, value_62)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_64 = local_t2p_l2756_a687941855_44
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell("count")
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = local_t2p_l2751_aff6bbbb2e_6.get()
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_65, value_66, value_68)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_70 = local_t2p_l2756_a687941855_44
                                value_71 = value_70
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _roots.keep(_Vector([value_72], 1))
                            local_t2p_l2757_7ba9223c18_73 = _roots.bind(_Cell(value_73))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_75 = _roots.keep(local_t2p_l2757_7ba9223c18_73)
                        value_76 = value_75
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = _Cell("rangeExtractor")
                    _stmt_stack[-1].append(value_78)
                    value_79 = _Cell(True)
                    _stmt_stack[-1].append(value_79)
                    value_80 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_41, value_43, value_77, value_78, value_79)
                    _stmt_stack[-1].append(value_80)
                    value_33 = value_80
                _roots.operands[0].append(value_33)
                return value_33
            except (_Return, _Thrown) as _stmt_error:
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
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_81)
                return value_81
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_23565____8211afb491 = False
def fn_chunk_react_virtual_mjs_t2p_fn_23565____8211afb491(state, local_t2p_l3079_26785843ae_0, local_t2p_l3080_6973538dc5_1, local_t2p_l3081_1a27c7a923_2, local_t2p_l3082_3eefb7a175_3, local_t2p_l3083_336ea40e31_4, local_t2p_l3084_f685f97cf2_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_23565____8211afb491"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_23565____8211afb491, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_23565____8211afb491:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_23565____8211afb491 = True
    with state._heap.frame(state, (local_t2p_l3079_26785843ae_0, local_t2p_l3080_6973538dc5_1, local_t2p_l3081_1a27c7a923_2, local_t2p_l3082_3eefb7a175_3, local_t2p_l3083_336ea40e31_4, local_t2p_l3084_f685f97cf2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l3080_6973538dc5_1.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3084_f685f97cf2_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = 2.0
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsMultiply_366360____681992e08d(state, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_10, value_17)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_28059___643e6567d1 = False
def fn_chunk_react_virtual_mjs_t2p_call_28059___643e6567d1(state, local_t2p_l3656_2b9d6fabb8_0, local_t2p_l3657_ea21d5970f_1, local_t2p_l3658_b1abc3f158_2, local_t2p_l3659_0fe7a21bfe_3, local_t2p_l3660_1d5d4ce995_4, local_t2p_l3661_4dc90b18b4_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_28059___643e6567d1"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_28059___643e6567d1, unit_b7330de0a65b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_28059___643e6567d1:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_28059___643e6567d1 = True
    with state._heap.frame(state, (local_t2p_l3656_2b9d6fabb8_0, local_t2p_l3657_ea21d5970f_1, local_t2p_l3658_b1abc3f158_2, local_t2p_l3659_0fe7a21bfe_3, local_t2p_l3660_1d5d4ce995_4, local_t2p_l3661_4dc90b18b4_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l3656_2b9d6fabb8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3657_ea21d5970f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3661_4dc90b18b4_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3658_b1abc3f158_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3659_0fe7a21bfe_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_fn_28059____96234f5ad0(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32157____c07c05de5e = False
def fn_chunk_react_virtual_mjs_t2p_fn_32157____c07c05de5e(state, local_t2p_l3989_04040d5027_0, local_t2p_l3990_3d98eaecdf_1, local_t2p_l3991_efba53eae9_2, local_t2p_l3992_857a8a6be4_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32157____c07c05de5e"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32157____c07c05de5e, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32157____c07c05de5e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32157____c07c05de5e = True
    with state._heap.frame(state, (local_t2p_l3989_04040d5027_0, local_t2p_l3990_3d98eaecdf_1, local_t2p_l3991_efba53eae9_2, local_t2p_l3992_857a8a6be4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3989_04040d5027_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            except (_Return, _Thrown) as _stmt_error:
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

def fn_chunk_react_virtual_mjs_t2p_call_32157___132c237223(state, local_t2p_l3993_6f50e87a91_0, local_t2p_l3994_9c532acf9c_1, local_t2p_l3995_07528b0b93_2, local_t2p_l3996_fa46208a0f_3, local_t2p_l3997_04cf8d28bd_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32157___132c237223"
    with state._heap.frame(state, (local_t2p_l3993_6f50e87a91_0, local_t2p_l3994_9c532acf9c_1, local_t2p_l3995_07528b0b93_2, local_t2p_l3996_fa46208a0f_3, local_t2p_l3997_04cf8d28bd_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3993_6f50e87a91_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3997_04cf8d28bd_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3994_9c532acf9c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3995_07528b0b93_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_chunk_react_virtual_mjs_t2p_fn_32157____c07c05de5e(state, value_7, value_9, value_11, value_13)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32190____254d3ec0bd = False
def fn_chunk_react_virtual_mjs_t2p_fn_32190____254d3ec0bd(state, local_t2p_l3998_9b8deb3704_0, local_t2p_l3999_ec311db76f_1, local_t2p_l4000_3044614cec_2, local_t2p_l4001_1b599e42f1_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32190____254d3ec0bd"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32190____254d3ec0bd, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32190____254d3ec0bd:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32190____254d3ec0bd = True
    with state._heap.frame(state, (local_t2p_l3998_9b8deb3704_0, local_t2p_l3999_ec311db76f_1, local_t2p_l4000_3044614cec_2, local_t2p_l4001_1b599e42f1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3998_9b8deb3704_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32318____197227225c = False
def fn_chunk_react_virtual_mjs_t2p_fn_32318____197227225c(state, local_t2p_l4034_243144205d_0, local_t2p_l4035_c0d797d6c3_1, local_t2p_l4036_88f0d5de92_2, local_t2p_l4037_228cf01aed_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32318____197227225c"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32318____197227225c, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32318____197227225c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32318____197227225c = True
    with state._heap.frame(state, (local_t2p_l4034_243144205d_0, local_t2p_l4035_c0d797d6c3_1, local_t2p_l4036_88f0d5de92_2, local_t2p_l4037_228cf01aed_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4034_243144205d_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_191____5272a9956a = False
def fn_chunk_react_virtual_mjs_t2p_fn_191____5272a9956a(state, local_t2p_l4088_a4545e8072_0, local_t2p_l4089_ebfc9f3eb3_1, local_t2p_l4090_9e939c7170_2, local_t2p_l4091_d1dda45a9c_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_191____5272a9956a"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_191____5272a9956a, unit_010ddc700f9b, unit_232313f05355, unit_30ef3e2726d9, unit_3d0c4d3b503e, unit_4029e073410b, unit_408a44ecdc23, unit_4b904c3060f4, unit_4d89f1d7a209, unit_4e31027b0653, unit_51fda80c043a, unit_73e301235121, unit_7ec2e00a4d29, unit_8ce6fe68a7a5, unit_8e3a9c397fa9, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_9e9201baafa1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_aeda36f2ade4, unit_b7330de0a65b, unit_d79bc5f7d0bd, unit_e4a160effbf3, unit_e68ed830658d, unit_eb829ee37b31, unit_f3e69b8f1871, unit_f5afe0c4ff8d, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_191____5272a9956a:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_9 as unit_30ef3e2726d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_f as unit_4029e073410b
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_0 as unit_4b904c3060f4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_2 as unit_7ec2e00a4d29
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_8 as unit_8ce6fe68a7a5
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_7 as unit_9e9201baafa1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_3 as unit_aeda36f2ade4
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_5 as unit_f5afe0c4ff8d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_191____5272a9956a = True
    with state._heap.frame(state, (local_t2p_l4088_a4545e8072_0, local_t2p_l4089_ebfc9f3eb3_1, local_t2p_l4090_9e939c7170_2, local_t2p_l4091_d1dda45a9c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("createLazyMeasurementsView")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l4092_187b056738_7 = value_7
                _roots.scopes[-1].append(local_t2p_l4092_187b056738_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l4092_187b056738_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("memo")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l4093_716d0c82fd_16 = value_16
                _roots.scopes[-1].append(local_t2p_l4093_716d0c82fd_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l4093_716d0c82fd_16
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = _Cell("notUndefined")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l4094_fe32f84f97_25 = value_25
                _roots.scopes[-1].append(local_t2p_l4094_fe32f84f97_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l4094_fe32f84f97_25
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = _Cell("findNearestBinarySearchFlat")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l4095_5bb7b32a6f_34 = value_34
                _roots.scopes[-1].append(local_t2p_l4095_5bb7b32a6f_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l4095_5bb7b32a6f_34
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_37, value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = _Cell("calculateRangeImpl")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                local_t2p_l4096_d157624db5_43 = value_43
                _roots.scopes[-1].append(local_t2p_l4096_d157624db5_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l4096_d157624db5_43
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_46, value_48)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = _Cell("useVirtualizerBase")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(True)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                local_t2p_l4097_4d134b9bbe_52 = value_52
                _roots.scopes[-1].append(local_t2p_l4097_4d134b9bbe_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l4097_4d134b9bbe_52
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = _Cell("useVirtualizer")
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(True)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_59, value_60)
                _stmt_stack[-1].append(value_61)
                local_t2p_l4098_dcc7a6d101_61 = value_61
                _roots.scopes[-1].append(local_t2p_l4098_dcc7a6d101_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l4098_dcc7a6d101_61
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_64, value_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = _Cell("useWindowVirtualizer")
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(True)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_68, value_69)
                _stmt_stack[-1].append(value_70)
                local_t2p_l4099_55d2254279_70 = value_70
                _roots.scopes[-1].append(local_t2p_l4099_55d2254279_70)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_72 = local_t2p_l4099_55d2254279_70
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_73, value_75)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = _Cell("module")
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(True)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_77, value_78)
                _stmt_stack[-1].append(value_79)
                local_t2p_l4100_d643e3f5d9_79 = value_79
                _roots.scopes[-1].append(local_t2p_l4100_d643e3f5d9_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l4100_d643e3f5d9_79
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_82, value_84)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_86 = _Cell("exports")
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(True)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_86, value_87)
                _stmt_stack[-1].append(value_88)
                local_t2p_l4101_1755b4e6e0_88 = value_88
                _roots.scopes[-1].append(local_t2p_l4101_1755b4e6e0_88)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_90 = local_t2p_l4101_1755b4e6e0_88
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_91, value_93)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_95 = _Cell("require_rolldown_runtime")
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(False)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_95, value_96)
                _stmt_stack[-1].append(value_97)
                local_t2p_l4102_783f73f994_97 = value_97
                _roots.scopes[-1].append(local_t2p_l4102_783f73f994_97)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_99 = _Cell("react")
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(True)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_99, value_100)
                _stmt_stack[-1].append(value_101)
                local_t2p_l4103_34a4e98ec9_101 = value_101
                _roots.scopes[-1].append(local_t2p_l4103_34a4e98ec9_101)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_103 = _Cell("react_dom")
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(True)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_103, value_104)
                _stmt_stack[-1].append(value_105)
                local_t2p_l4104_e76c5591b1_105 = value_105
                _roots.scopes[-1].append(local_t2p_l4104_e76c5591b1_105)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_107 = _Cell("approxEqual")
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(False)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_107, value_108)
                _stmt_stack[-1].append(value_109)
                local_t2p_l4105_1cdad312a3_109 = value_109
                _roots.scopes[-1].append(local_t2p_l4105_1cdad312a3_109)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_111 = _Cell("debounce")
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(False)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_111, value_112)
                _stmt_stack[-1].append(value_113)
                local_t2p_l4106_b6111ee578_113 = value_113
                _roots.scopes[-1].append(local_t2p_l4106_b6111ee578_113)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_115 = _Cell("_isIOSResult")
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(True)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_115, value_116)
                _stmt_stack[-1].append(value_117)
                local_t2p_l4107_f3efcf7733_117 = value_117
                _roots.scopes[-1].append(local_t2p_l4107_f3efcf7733_117)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_119 = _Cell("isIOSWebKit")
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(False)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_119, value_120)
                _stmt_stack[-1].append(value_121)
                local_t2p_l4108_5a8e364a50_121 = value_121
                _roots.scopes[-1].append(local_t2p_l4108_5a8e364a50_121)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_123 = _Cell("_resetIOSDetectionForTests")
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(False)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_123, value_124)
                _stmt_stack[-1].append(value_125)
                local_t2p_l4109_22995f6435_125 = value_125
                _roots.scopes[-1].append(local_t2p_l4109_22995f6435_125)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_127 = _Cell("getRect")
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(False)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_127, value_128)
                _stmt_stack[-1].append(value_129)
                local_t2p_l4110_f551861b4f_129 = value_129
                _roots.scopes[-1].append(local_t2p_l4110_f551861b4f_129)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_131 = _Cell("defaultKeyExtractor")
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(False)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_131, value_132)
                _stmt_stack[-1].append(value_133)
                local_t2p_l4111_7483a19298_133 = value_133
                _roots.scopes[-1].append(local_t2p_l4111_7483a19298_133)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_135 = _Cell("defaultRangeExtractor")
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(False)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_135, value_136)
                _stmt_stack[-1].append(value_137)
                local_t2p_l4112_7305eacbac_137 = value_137
                _roots.scopes[-1].append(local_t2p_l4112_7305eacbac_137)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_139 = _Cell("observeElementRect")
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(False)
                _stmt_stack[-1].append(value_140)
                value_141 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_139, value_140)
                _stmt_stack[-1].append(value_141)
                local_t2p_l4113_f7281a916c_141 = value_141
                _roots.scopes[-1].append(local_t2p_l4113_f7281a916c_141)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_143 = _Cell("addEventListenerOptions")
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(False)
                _stmt_stack[-1].append(value_144)
                value_145 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_143, value_144)
                _stmt_stack[-1].append(value_145)
                local_t2p_l4114_4c8fe9d139_145 = value_145
                _roots.scopes[-1].append(local_t2p_l4114_4c8fe9d139_145)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_147 = _Cell("observeWindowRect")
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(False)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_147, value_148)
                _stmt_stack[-1].append(value_149)
                local_t2p_l4115_3b35d9eb44_149 = value_149
                _roots.scopes[-1].append(local_t2p_l4115_3b35d9eb44_149)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_151 = _Cell("supportsScrollend")
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(False)
                _stmt_stack[-1].append(value_152)
                value_153 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_151, value_152)
                _stmt_stack[-1].append(value_153)
                local_t2p_l4116_074f872b18_153 = value_153
                _roots.scopes[-1].append(local_t2p_l4116_074f872b18_153)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_155 = _Cell("observeOffset")
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(False)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_155, value_156)
                _stmt_stack[-1].append(value_157)
                local_t2p_l4117_3188006b9f_157 = value_157
                _roots.scopes[-1].append(local_t2p_l4117_3188006b9f_157)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_159 = _Cell("observeElementOffset")
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(False)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_159, value_160)
                _stmt_stack[-1].append(value_161)
                local_t2p_l4118_82e8a6ae5a_161 = value_161
                _roots.scopes[-1].append(local_t2p_l4118_82e8a6ae5a_161)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_163 = _Cell("observeWindowOffset")
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(False)
                _stmt_stack[-1].append(value_164)
                value_165 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_163, value_164)
                _stmt_stack[-1].append(value_165)
                local_t2p_l4119_433d2e3278_165 = value_165
                _roots.scopes[-1].append(local_t2p_l4119_433d2e3278_165)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_167 = _Cell("measureElement")
                _stmt_stack[-1].append(value_167)
                value_168 = _Cell(False)
                _stmt_stack[-1].append(value_168)
                value_169 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_167, value_168)
                _stmt_stack[-1].append(value_169)
                local_t2p_l4120_7a046de6a2_169 = value_169
                _roots.scopes[-1].append(local_t2p_l4120_7a046de6a2_169)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_171 = _Cell("scrollWithAdjustments")
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(False)
                _stmt_stack[-1].append(value_172)
                value_173 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_171, value_172)
                _stmt_stack[-1].append(value_173)
                local_t2p_l4121_d223039a50_173 = value_173
                _roots.scopes[-1].append(local_t2p_l4121_d223039a50_173)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_175 = _Cell("windowScroll")
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(False)
                _stmt_stack[-1].append(value_176)
                value_177 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_175, value_176)
                _stmt_stack[-1].append(value_177)
                local_t2p_l4122_5101f5d3d0_177 = value_177
                _roots.scopes[-1].append(local_t2p_l4122_5101f5d3d0_177)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_179 = _Cell("elementScroll")
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(False)
                _stmt_stack[-1].append(value_180)
                value_181 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_179, value_180)
                _stmt_stack[-1].append(value_181)
                local_t2p_l4123_e08087cbf6_181 = value_181
                _roots.scopes[-1].append(local_t2p_l4123_e08087cbf6_181)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_183 = _Cell("Virtualizer")
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(True)
                _stmt_stack[-1].append(value_184)
                value_185 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_183, value_184)
                _stmt_stack[-1].append(value_185)
                local_t2p_l4124_75a8497273_185 = value_185
                _roots.scopes[-1].append(local_t2p_l4124_75a8497273_185)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_187 = local_t2p_l4124_75a8497273_185
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_188, value_190)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_192 = _Cell("findNearestBinarySearch")
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(False)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_192, value_193)
                _stmt_stack[-1].append(value_194)
                local_t2p_l4125_91372ee6be_194 = value_194
                _roots.scopes[-1].append(local_t2p_l4125_91372ee6be_194)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_196 = _Cell("esm_exports")
                _stmt_stack[-1].append(value_196)
                value_197 = _Cell(True)
                _stmt_stack[-1].append(value_197)
                value_198 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_196, value_197)
                _stmt_stack[-1].append(value_198)
                local_t2p_l4126_930318b9f3_198 = value_198
                _roots.scopes[-1].append(local_t2p_l4126_930318b9f3_198)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_200 = local_t2p_l4126_930318b9f3_198
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell(value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_201, value_203)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_205 = _Cell("useIsomorphicLayoutEffect")
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(False)
                _stmt_stack[-1].append(value_206)
                value_207 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_205, value_206)
                _stmt_stack[-1].append(value_207)
                local_t2p_l4127_6c655f8061_207 = value_207
                _roots.scopes[-1].append(local_t2p_l4127_6c655f8061_207)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_209 = _Cell("react_virtual_default")
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell(True)
                _stmt_stack[-1].append(value_210)
                value_211 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_209, value_210)
                _stmt_stack[-1].append(value_211)
                local_t2p_l4128_8377bd7df0_211 = value_211
                _roots.scopes[-1].append(local_t2p_l4128_8377bd7df0_211)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_213 = local_t2p_l4128_8377bd7df0_211
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_214, value_216)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_218 = local_t2p_l4092_187b056738_7
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = _Cell("createLazyMeasurementsView")
                _stmt_stack[-1].append(value_220)
                value_221 = _Cell(3.0)
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell("function createLazyMeasurementsView(count,flat,getItemKey){const cache=new Array(count);return new Proxy(cache,{get(target,prop,receiver){if(typeof prop===`string`){const c=prop.charCodeAt(0);if(c>=48&&c<=57){const i=+prop;if(Number.isInteger(i)&&i>=0&&i<count){let v=target[i];if(!v){const s=flat[i*2];v=target[i]={index:i,key:getItemKey(i),start:s,size:flat[i*2+1],end:s+flat[i*2+1],lane:0}}return v}}if(prop===`length`)return count}return Reflect.get(target,prop,receiver)}})}")
                _stmt_stack[-1].append(value_222)
                value_223 = _Cell(True)
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell(True)
                _stmt_stack[-1].append(value_224)
                def value_225():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_451____88302c32b7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_225()
                    return _Function(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_451____88302c32b7, invoke, clone, state._function_code(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_451____88302c32b7), (state, ))
                value_226 = _roots.keep(value_225())
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                value_228 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_220, value_221, value_222, value_223, value_224, value_227)
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_219, value_229)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_231 = local_t2p_l4093_716d0c82fd_16
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = _Cell("memo")
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(3.0)
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell("function memo(getDeps,fn,opts){let deps=opts.initialDeps??[];let result;let isInitial=true;function memoizedFunction(){const newDeps=getDeps();if(!(newDeps.length!==deps.length||newDeps.some((dep,index)=>deps[index]!==dep)))return result;deps=newDeps;result=fn(...newDeps);if((opts==null?void 0:opts.onChange)&&!(isInitial&&opts.skipInitialOnChange))opts.onChange(result);isInitial=false;return result}memoizedFunction.updateDeps=newDeps=>{deps=newDeps};return memoizedFunction}")
                _stmt_stack[-1].append(value_235)
                value_236 = _Cell(True)
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell(True)
                _stmt_stack[-1].append(value_237)
                def value_238():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_930____caaaa3c635(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_238()
                    return _Function(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_930____caaaa3c635, invoke, clone, state._function_code(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_930____caaaa3c635), (state, ))
                value_239 = _roots.keep(value_238())
                value_240 = _Cell(value_239)
                _stmt_stack[-1].append(value_240)
                value_241 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_233, value_234, value_235, value_236, value_237, value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_232, value_242)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_244 = local_t2p_l4094_fe32f84f97_25
                value_245 = _Cell(value_244)
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell("notUndefined")
                _stmt_stack[-1].append(value_246)
                value_247 = _Cell(2.0)
                _stmt_stack[-1].append(value_247)
                value_248 = _Cell("function notUndefined(value,msg){if(value===void 0)throw new Error(`Unexpected undefined${msg?`: ${msg}`:``}`);else return value}")
                _stmt_stack[-1].append(value_248)
                value_249 = _Cell(True)
                _stmt_stack[-1].append(value_249)
                value_250 = _Cell(True)
                _stmt_stack[-1].append(value_250)
                def value_251():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_chunk_react_virtual_mjs_t2p_call_1408____4768b4c91a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_251()
                    return _Function(fn_chunk_react_virtual_mjs_t2p_call_1408____4768b4c91a, invoke, clone, state._function_code(fn_chunk_react_virtual_mjs_t2p_call_1408____4768b4c91a), (state, ))
                value_252 = _roots.keep(value_251())
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_246, value_247, value_248, value_249, value_250, value_253)
                _stmt_stack[-1].append(value_254)
                value_255 = _Cell(value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_245, value_255)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_257 = local_t2p_l4095_5bb7b32a6f_34
                value_258 = _Cell(value_257)
                _stmt_stack[-1].append(value_258)
                value_259 = _Cell("findNearestBinarySearchFlat")
                _stmt_stack[-1].append(value_259)
                value_260 = _Cell(3.0)
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell("function findNearestBinarySearchFlat(flat,high,value){let low=0;while(low<=high){const middle=(low+high)/2|0;const currentValue=flat[middle*2];if(currentValue<value)low=middle+1;else if(currentValue>value)high=middle-1;else return middle}return low>0?low-1:0}")
                _stmt_stack[-1].append(value_261)
                value_262 = _Cell(True)
                _stmt_stack[-1].append(value_262)
                value_263 = _Cell(True)
                _stmt_stack[-1].append(value_263)
                def value_264():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_30328___845b03f2df(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_264()
                    return _Function(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_30328___845b03f2df, invoke, clone, state._function_code(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_30328___845b03f2df), (state, ))
                value_265 = _roots.keep(value_264())
                value_266 = _Cell(value_265)
                _stmt_stack[-1].append(value_266)
                value_267 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_259, value_260, value_261, value_262, value_263, value_266)
                _stmt_stack[-1].append(value_267)
                value_268 = _Cell(value_267)
                _stmt_stack[-1].append(value_268)
                value_269 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_258, value_268)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_270 = local_t2p_l4096_d157624db5_43
                value_271 = _Cell(value_270)
                _stmt_stack[-1].append(value_271)
                value_272 = _Cell("calculateRangeImpl")
                _stmt_stack[-1].append(value_272)
                value_273 = _Cell(5.0)
                _stmt_stack[-1].append(value_273)
                value_274 = _Cell("function calculateRangeImpl(measurements,outerSize,scrollOffset,lanes,flat){const lastIndex=measurements.length-1;if(measurements.length<=lanes)return{startIndex:0,endIndex:lastIndex};if(lanes===1&&flat!==null){const startIndex2=findNearestBinarySearchFlat(flat,lastIndex,scrollOffset);let endIndex2=startIndex2;const limit=scrollOffset+outerSize;while(endIndex2<lastIndex&&flat[endIndex2*2]+flat[endIndex2*2+1]<limit)endIndex2++;return{startIndex:startIndex2,endIndex:endIndex2}}const getStart=index=>measurements[index].start;let startIndex=findNearestBinarySearch(0,lastIndex,getStart,scrollOffset);let endIndex=startIndex;if(lanes===1)while(endIndex<lastIndex&&measurements[endIndex].end<scrollOffset+outerSize)endIndex++;else if(lanes>1){const endPerLane=Array(lanes).fill(0);while(endIndex<lastIndex&&endPerLane.some(pos=>pos<scrollOffset+outerSize)){const item=measurements[endIndex];endPerLane[item.lane]=item.end;endIndex++}const startPerLane=Array(lanes).fill(scrollOffset+outerSize);while(startIndex>=0&&startPerLane.some(pos=>pos>=scrollOffset)){const item=measurements[startIndex];startPerLane[item.lane]=item.start;startIndex--}startIndex=Math.max(0,startIndex-startIndex%lanes);endIndex=Math.min(lastIndex,endIndex+(lanes-1-endIndex%lanes))}return{startIndex,endIndex}}")
                _stmt_stack[-1].append(value_274)
                value_275 = _Cell(True)
                _stmt_stack[-1].append(value_275)
                value_276 = _Cell(True)
                _stmt_stack[-1].append(value_276)
                value_277 = local_t2p_l4125_91372ee6be_194
                value_278 = _Cell(value_277)
                _stmt_stack[-1].append(value_278)
                value_279 = local_t2p_l4095_5bb7b32a6f_34
                value_280 = _Cell(value_279)
                _stmt_stack[-1].append(value_280)
                def value_281(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_30587___c7c952701d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_282 = capture0.get()
                        value_283 = _Cell(value_282)
                        value_284 = capture1.get()
                        value_285 = _Cell(value_284)
                        return value_281(value_283, value_285)
                    return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_30587___c7c952701d, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_30587___c7c952701d), (state, capture0, capture1,))
                value_286 = _roots.keep(value_281(value_278, value_280))
                value_287 = _Cell(value_286)
                _stmt_stack[-1].append(value_287)
                value_288 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_272, value_273, value_274, value_275, value_276, value_287)
                _stmt_stack[-1].append(value_288)
                value_289 = _Cell(value_288)
                _stmt_stack[-1].append(value_289)
                value_290 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_271, value_289)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_291 = local_t2p_l4097_4d134b9bbe_52
                value_292 = _Cell(value_291)
                _stmt_stack[-1].append(value_292)
                value_293 = _Cell("useVirtualizerBase")
                _stmt_stack[-1].append(value_293)
                value_294 = _Cell(1.0)
                _stmt_stack[-1].append(value_294)
                value_295 = _Cell("function useVirtualizerBase({useFlushSync=true,directDomUpdates=false,directDomUpdatesMode=`transform`,...options}){const rerender=react.useReducer(x=>x+1,0)[1];const directRef=react.useRef({enabled:directDomUpdates,mode:directDomUpdatesMode,container:null,lastSize:null,lastPositions:new WeakMap,prevRange:null});directRef.current.enabled=directDomUpdates;directRef.current.mode=directDomUpdatesMode;const applyContainerSize=instance2=>{const state=directRef.current;if(!state.enabled||!state.container)return;const totalSize=instance2.getTotalSize();if(totalSize!==state.lastSize){state.lastSize=totalSize;const sizeAxis=instance2.options.horizontal?`width`:`height`;state.container.style[sizeAxis]=`${totalSize}px`}};const applyDirectStyles=instance2=>{const state=directRef.current;if(!state.enabled||!state.container)return;applyContainerSize(instance2);const horizontal=!!instance2.options.horizontal;const useTransform=state.mode===`transform`;const posAxis=horizontal?`left`:`top`;const scrollMargin=instance2.options.scrollMargin;const items=instance2.getVirtualItems();for(const item of items){const next=item.start-scrollMargin;const el=instance2.elementsCache.get(item.key);if(!el)continue;if(state.lastPositions.get(el)===next)continue;state.lastPositions.set(el,next);if(useTransform)el.style.transform=horizontal?`translate3d(${next}px, 0, 0)`:`translate3d(0, ${next}px, 0)`;else el.style[posAxis]=`${next}px`}};const resolvedOptions={...options,onChange:(instance2,sync)=>{var _a;const state=directRef.current;let shouldRerender=true;if(state.enabled){applyDirectStyles(instance2);const range=instance2.range;const prev=state.prevRange;shouldRerender=!prev||prev.isScrolling!==instance2.isScrolling||prev.startIndex!==(range==null?void 0:range.startIndex)||prev.endIndex!==(range==null?void 0:range.endIndex);if(shouldRerender)state.prevRange=range?{startIndex:range.startIndex,endIndex:range.endIndex,isScrolling:instance2.isScrolling}:null}if(shouldRerender)if(useFlushSync&&sync)(0,react_dom.flushSync)(rerender);else rerender();(_a=options.onChange)==null||_a.call(options,instance2,sync)}};const[instance]=react.useState(()=>{const v=new Virtualizer(resolvedOptions);return Object.assign(v,{containerRef:node=>{const state=directRef.current;state.container=node;state.lastSize=null;if(node&&state.enabled){const total=v.getTotalSize();state.lastSize=total;const axis=v.options.horizontal?`width`:`height`;node.style[axis]=`${total}px`}}})});instance.setOptions(resolvedOptions);useIsomorphicLayoutEffect(()=>{return instance._didMount()},[]);useIsomorphicLayoutEffect(()=>{applyContainerSize(instance);return instance._willUpdate()});useIsomorphicLayoutEffect(()=>{applyDirectStyles(instance)});return instance}")
                _stmt_stack[-1].append(value_295)
                value_296 = _Cell(True)
                _stmt_stack[-1].append(value_296)
                value_297 = _Cell(True)
                _stmt_stack[-1].append(value_297)
                value_298 = local_t2p_l4103_34a4e98ec9_101
                value_299 = _Cell(value_298)
                _stmt_stack[-1].append(value_299)
                value_300 = local_t2p_l4104_e76c5591b1_105
                value_301 = _Cell(value_300)
                _stmt_stack[-1].append(value_301)
                value_302 = local_t2p_l4124_75a8497273_185
                value_303 = _Cell(value_302)
                _stmt_stack[-1].append(value_303)
                value_304 = local_t2p_l4127_6c655f8061_207
                value_305 = _Cell(value_304)
                _stmt_stack[-1].append(value_305)
                def value_306(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_32637___7a6de87ead(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_307 = capture0.get()
                        value_308 = _Cell(value_307)
                        value_309 = capture1.get()
                        value_310 = _Cell(value_309)
                        value_311 = capture2.get()
                        value_312 = _Cell(value_311)
                        value_313 = capture3.get()
                        value_314 = _Cell(value_313)
                        return value_306(value_308, value_310, value_312, value_314)
                    return _Function(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_32637___7a6de87ead, invoke, clone, state._function_code(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_32637___7a6de87ead), (state, capture0, capture1, capture2, capture3,))
                value_315 = _roots.keep(value_306(value_299, value_301, value_303, value_305))
                value_316 = _Cell(value_315)
                _stmt_stack[-1].append(value_316)
                value_317 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_293, value_294, value_295, value_296, value_297, value_316)
                _stmt_stack[-1].append(value_317)
                value_318 = _Cell(value_317)
                _stmt_stack[-1].append(value_318)
                value_319 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_292, value_318)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_320 = local_t2p_l4098_dcc7a6d101_61
                value_321 = _Cell(value_320)
                _stmt_stack[-1].append(value_321)
                value_322 = _Cell("useVirtualizer")
                _stmt_stack[-1].append(value_322)
                value_323 = _Cell(1.0)
                _stmt_stack[-1].append(value_323)
                value_324 = _Cell("function useVirtualizer(options){return useVirtualizerBase({observeElementRect,observeElementOffset,scrollToFn:elementScroll,...options})}")
                _stmt_stack[-1].append(value_324)
                value_325 = _Cell(True)
                _stmt_stack[-1].append(value_325)
                value_326 = _Cell(True)
                _stmt_stack[-1].append(value_326)
                value_327 = local_t2p_l4113_f7281a916c_141
                value_328 = _Cell(value_327)
                _stmt_stack[-1].append(value_328)
                value_329 = local_t2p_l4118_82e8a6ae5a_161
                value_330 = _Cell(value_329)
                _stmt_stack[-1].append(value_330)
                value_331 = local_t2p_l4123_e08087cbf6_181
                value_332 = _Cell(value_331)
                _stmt_stack[-1].append(value_332)
                value_333 = local_t2p_l4097_4d134b9bbe_52
                value_334 = _Cell(value_333)
                _stmt_stack[-1].append(value_334)
                def value_335(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_35369___6ec5464b1f(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_336 = capture0.get()
                        value_337 = _Cell(value_336)
                        value_338 = capture1.get()
                        value_339 = _Cell(value_338)
                        value_340 = capture2.get()
                        value_341 = _Cell(value_340)
                        value_342 = capture3.get()
                        value_343 = _Cell(value_342)
                        return value_335(value_337, value_339, value_341, value_343)
                    return _Function(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_35369___6ec5464b1f, invoke, clone, state._function_code(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_35369___6ec5464b1f), (state, capture0, capture1, capture2, capture3,))
                value_344 = _roots.keep(value_335(value_328, value_330, value_332, value_334))
                value_345 = _Cell(value_344)
                _stmt_stack[-1].append(value_345)
                value_346 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_322, value_323, value_324, value_325, value_326, value_345)
                _stmt_stack[-1].append(value_346)
                value_347 = _Cell(value_346)
                _stmt_stack[-1].append(value_347)
                value_348 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_321, value_347)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_349 = local_t2p_l4099_55d2254279_70
                value_350 = _Cell(value_349)
                _stmt_stack[-1].append(value_350)
                value_351 = _Cell("useWindowVirtualizer")
                _stmt_stack[-1].append(value_351)
                value_352 = _Cell(1.0)
                _stmt_stack[-1].append(value_352)
                value_353 = _Cell("function useWindowVirtualizer(options){return useVirtualizerBase({getScrollElement:()=>typeof document!==`undefined`?window:null,observeElementRect:observeWindowRect,observeElementOffset:observeWindowOffset,scrollToFn:windowScroll,initialOffset:()=>typeof document!==`undefined`?window.scrollY:0,...options})}")
                _stmt_stack[-1].append(value_353)
                value_354 = _Cell(True)
                _stmt_stack[-1].append(value_354)
                value_355 = _Cell(True)
                _stmt_stack[-1].append(value_355)
                value_356 = local_t2p_l4115_3b35d9eb44_149
                value_357 = _Cell(value_356)
                _stmt_stack[-1].append(value_357)
                value_358 = local_t2p_l4119_433d2e3278_165
                value_359 = _Cell(value_358)
                _stmt_stack[-1].append(value_359)
                value_360 = local_t2p_l4122_5101f5d3d0_177
                value_361 = _Cell(value_360)
                _stmt_stack[-1].append(value_361)
                value_362 = local_t2p_l4097_4d134b9bbe_52
                value_363 = _Cell(value_362)
                _stmt_stack[-1].append(value_363)
                def value_364(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_35507___7f79f2bcbd(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_365 = capture0.get()
                        value_366 = _Cell(value_365)
                        value_367 = capture1.get()
                        value_368 = _Cell(value_367)
                        value_369 = capture2.get()
                        value_370 = _Cell(value_369)
                        value_371 = capture3.get()
                        value_372 = _Cell(value_371)
                        return value_364(value_366, value_368, value_370, value_372)
                    return _Function(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_35507___7f79f2bcbd, invoke, clone, state._function_code(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_35507___7f79f2bcbd), (state, capture0, capture1, capture2, capture3,))
                value_373 = _roots.keep(value_364(value_357, value_359, value_361, value_363))
                value_374 = _Cell(value_373)
                _stmt_stack[-1].append(value_374)
                value_375 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_351, value_352, value_353, value_354, value_355, value_374)
                _stmt_stack[-1].append(value_375)
                value_376 = _Cell(value_375)
                _stmt_stack[-1].append(value_376)
                value_377 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_350, value_376)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_378 = local_t2p_l4100_d643e3f5d9_79
                value_379 = _Cell(value_378)
                _stmt_stack[-1].append(value_379)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_380 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_380)
                        local_t2p_l4129_b6e6d2a2b4_380 = value_380
                        _roots.scopes[-1].append(local_t2p_l4129_b6e6d2a2b4_380)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_382 = local_t2p_l4129_b6e6d2a2b4_380
                        value_383 = _Cell(value_382)
                        _stmt_stack[-1].append(value_383)
                        value_384 = _Cell("exports")
                        _stmt_stack[-1].append(value_384)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_385 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_385)
                                local_t2p_l4130_e1626dc40e_385 = value_385
                                _roots.scopes[-1].append(local_t2p_l4130_e1626dc40e_385)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_387 = local_t2p_l4130_e1626dc40e_385
                            value_388 = value_387
                        value_389 = _Cell(value_388)
                        _stmt_stack[-1].append(value_389)
                        value_390 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_383, value_384, value_389)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_391 = local_t2p_l4129_b6e6d2a2b4_380
                    value_392 = value_391
                value_393 = _Cell(value_392)
                _stmt_stack[-1].append(value_393)
                value_394 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_379, value_393)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_395 = local_t2p_l4101_1755b4e6e0_88
                value_396 = _Cell(value_395)
                _stmt_stack[-1].append(value_396)
                value_397 = local_t2p_l4100_d643e3f5d9_79
                value_398 = _Cell(value_397)
                _stmt_stack[-1].append(value_398)
                value_399 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_398)
                _stmt_stack[-1].append(value_399)
                value_400 = _Cell(value_399)
                _stmt_stack[-1].append(value_400)
                value_401 = _Cell("exports")
                _stmt_stack[-1].append(value_401)
                value_402 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_400, value_401)
                _stmt_stack[-1].append(value_402)
                value_403 = _Cell(value_402)
                _stmt_stack[-1].append(value_403)
                value_404 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_396, value_403)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_405 = local_t2p_l4102_783f73f994_97
                value_406 = _Cell(value_405)
                _stmt_stack[-1].append(value_406)
                value_407 = local_t2p_l4091_d1dda45a9c_3.get()
                _stmt_stack[-1].append(value_407)
                value_408 = _Cell(value_407)
                _stmt_stack[-1].append(value_408)
                value_409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_409)
                value_410 = _Cell(value_409)
                _stmt_stack[-1].append(value_410)
                with _roots.heap.scope_context:
                    try:
                        value_411 = "./client.rolldown-runtime.js"
                        value_412 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_411,))
                        value_413 = _Cell(value_412)
                        value_414 = _Vector([value_413], 1)
                        local_t2p_l4131_f8055f8a50_414 = _roots.bind(_Cell(value_414))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_416 = _roots.keep(local_t2p_l4131_f8055f8a50_414)
                    value_417 = value_416
                value_418 = _Cell(value_417)
                _stmt_stack[-1].append(value_418)
                value_419 = _Cell("require")
                _stmt_stack[-1].append(value_419)
                value_420 = _Cell(True)
                _stmt_stack[-1].append(value_420)
                value_421 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_408, value_410, value_418, value_419, value_420)
                _stmt_stack[-1].append(value_421)
                value_422 = _Cell(value_421)
                _stmt_stack[-1].append(value_422)
                value_423 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_406, value_422)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_424 = local_t2p_l4103_34a4e98ec9_101
                value_425 = _Cell(value_424)
                _stmt_stack[-1].append(value_425)
                value_426 = local_t2p_l4091_d1dda45a9c_3.get()
                _stmt_stack[-1].append(value_426)
                value_427 = _Cell(value_426)
                _stmt_stack[-1].append(value_427)
                value_428 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_428)
                value_429 = _Cell(value_428)
                _stmt_stack[-1].append(value_429)
                with _roots.heap.scope_context:
                    try:
                        value_430 = "./client.react.js"
                        value_431 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_430,))
                        value_432 = _Cell(value_431)
                        value_433 = _Vector([value_432], 1)
                        local_t2p_l4132_b949fb7162_433 = _roots.bind(_Cell(value_433))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_435 = _roots.keep(local_t2p_l4132_b949fb7162_433)
                    value_436 = value_435
                value_437 = _Cell(value_436)
                _stmt_stack[-1].append(value_437)
                value_438 = _Cell("require")
                _stmt_stack[-1].append(value_438)
                value_439 = _Cell(True)
                _stmt_stack[-1].append(value_439)
                value_440 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_427, value_429, value_437, value_438, value_439)
                _stmt_stack[-1].append(value_440)
                value_441 = _Cell(value_440)
                _stmt_stack[-1].append(value_441)
                value_442 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_425, value_441)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_443 = local_t2p_l4102_783f73f994_97
                                    value_444 = _Cell(value_443)
                                    _stmt_stack[-1].append(value_444)
                                    value_445 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_444)
                                    _stmt_stack[-1].append(value_445)
                                    local_t2p_l4133_36500eb007_445 = value_445
                                    _roots.scopes[-1].append(local_t2p_l4133_36500eb007_445)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_447 = local_t2p_l4133_36500eb007_445
                                    value_448 = _Cell(value_447)
                                    _stmt_stack[-1].append(value_448)
                                    value_449 = "r"
                                    value_450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_449,))
                                    _stmt_stack[-1].append(value_450)
                                    value_451 = _Cell(value_450)
                                    _stmt_stack[-1].append(value_451)
                                    value_452 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_448, value_451)
                                    _stmt_stack[-1].append(value_452)
                                    local_t2p_l4134_2cc0873372_452 = value_452
                                    _roots.scopes[-1].append(local_t2p_l4134_2cc0873372_452)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_454 = local_t2p_l4133_36500eb007_445
                                    value_455 = _Cell(value_454)
                                    _stmt_stack[-1].append(value_455)
                                    value_456 = local_t2p_l4134_2cc0873372_452
                                    value_457 = _Cell(value_456)
                                    _stmt_stack[-1].append(value_457)
                                    value_458 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_455, value_457)
                                    _stmt_stack[-1].append(value_458)
                                    local_t2p_l4135_7e50de63f2_458 = value_458
                                    _roots.scopes[-1].append(local_t2p_l4135_7e50de63f2_458)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_460 = local_t2p_l4135_7e50de63f2_458
                                value_461 = _Cell(value_460)
                                _stmt_stack[-1].append(value_461)
                                value_462 = local_t2p_l4133_36500eb007_445
                                value_463 = _Cell(value_462)
                                _stmt_stack[-1].append(value_463)
                                value_464 = local_t2p_l4134_2cc0873372_452
                                value_465 = _Cell(value_464)
                                _stmt_stack[-1].append(value_465)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_466 = local_t2p_l4103_34a4e98ec9_101
                                        value_467 = _Cell(value_466)
                                        _stmt_stack[-1].append(value_467)
                                        value_468 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_467)
                                        _stmt_stack[-1].append(value_468)
                                        value_469 = _Cell(value_468)
                                        _stmt_stack[-1].append(value_469)
                                        value_470 = 1.0
                                        value_471 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_470,))
                                        _stmt_stack[-1].append(value_471)
                                        value_472 = _Cell(value_471)
                                        _stmt_stack[-1].append(value_472)
                                        value_473 = _roots.keep(_Vector([value_469, value_472], 2))
                                        local_t2p_l4136_2bf4e64c3c_473 = _roots.bind(_Cell(value_473))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_475 = _roots.keep(local_t2p_l4136_2bf4e64c3c_473)
                                    value_476 = value_475
                                value_477 = _Cell(value_476)
                                _stmt_stack[-1].append(value_477)
                                value_478 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_461, value_463, value_465, value_477)
                                _stmt_stack[-1].append(value_478)
                                value_479 = value_478
                            local_t2p_l4137_ad8cb80933_479 = value_479
                            _roots.scopes[-1].append(local_t2p_l4137_ad8cb80933_479)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_481 = local_t2p_l4103_34a4e98ec9_101
                            value_482 = _Cell(value_481)
                            _stmt_stack[-1].append(value_482)
                            value_483 = local_t2p_l4137_ad8cb80933_479
                            value_484 = _Cell(value_483)
                            _stmt_stack[-1].append(value_484)
                            value_485 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_482, value_484)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_486 = local_t2p_l4137_ad8cb80933_479
                        value_487 = value_486
                    value_488 = _roots.keep(value_487)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_489 = local_t2p_l4104_e76c5591b1_105
                value_490 = _Cell(value_489)
                _stmt_stack[-1].append(value_490)
                value_491 = local_t2p_l4091_d1dda45a9c_3.get()
                _stmt_stack[-1].append(value_491)
                value_492 = _Cell(value_491)
                _stmt_stack[-1].append(value_492)
                value_493 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_493)
                value_494 = _Cell(value_493)
                _stmt_stack[-1].append(value_494)
                with _roots.heap.scope_context:
                    try:
                        value_495 = "./client.react-dom.js"
                        value_496 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_495,))
                        value_497 = _Cell(value_496)
                        value_498 = _Vector([value_497], 1)
                        local_t2p_l4138_803ad005a5_498 = _roots.bind(_Cell(value_498))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_500 = _roots.keep(local_t2p_l4138_803ad005a5_498)
                    value_501 = value_500
                value_502 = _Cell(value_501)
                _stmt_stack[-1].append(value_502)
                value_503 = _Cell("require")
                _stmt_stack[-1].append(value_503)
                value_504 = _Cell(True)
                _stmt_stack[-1].append(value_504)
                value_505 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_492, value_494, value_502, value_503, value_504)
                _stmt_stack[-1].append(value_505)
                value_506 = _Cell(value_505)
                _stmt_stack[-1].append(value_506)
                value_507 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_490, value_506)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_508 = local_t2p_l4105_1cdad312a3_109
                value_509 = _Cell(value_508)
                _stmt_stack[-1].append(value_509)
                value_510 = _Cell("approxEqual")
                _stmt_stack[-1].append(value_510)
                value_511 = _Cell(2.0)
                _stmt_stack[-1].append(value_511)
                value_512 = _Cell("(a,b)=>Math.abs(a-b)<1.01")
                _stmt_stack[-1].append(value_512)
                value_513 = _Cell(False)
                _stmt_stack[-1].append(value_513)
                value_514 = _Cell(True)
                _stmt_stack[-1].append(value_514)
                def value_515():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_1555____6a9563955f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_515()
                    return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_1555____6a9563955f, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_1555____6a9563955f), (state, ))
                value_516 = _roots.keep(value_515())
                value_517 = _Cell(value_516)
                _stmt_stack[-1].append(value_517)
                value_518 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_510, value_511, value_512, value_513, value_514, value_517)
                _stmt_stack[-1].append(value_518)
                value_519 = _Cell(value_518)
                _stmt_stack[-1].append(value_519)
                value_520 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_509, value_519)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_521 = local_t2p_l4106_b6111ee578_113
                value_522 = _Cell(value_521)
                _stmt_stack[-1].append(value_522)
                value_523 = _Cell("debounce")
                _stmt_stack[-1].append(value_523)
                value_524 = _Cell(3.0)
                _stmt_stack[-1].append(value_524)
                value_525 = _Cell("(targetWindow,fn,ms)=>{let timeoutId;return Object.assign(function(...args){targetWindow.clearTimeout(timeoutId);timeoutId=targetWindow.setTimeout(()=>fn.apply(this,args),ms)},{cancel:()=>{targetWindow.clearTimeout(timeoutId)}})}")
                _stmt_stack[-1].append(value_525)
                value_526 = _Cell(False)
                _stmt_stack[-1].append(value_526)
                value_527 = _Cell(True)
                _stmt_stack[-1].append(value_527)
                def value_528():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_1596____2346ca5bf6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_528()
                    return _Function(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_1596____2346ca5bf6, invoke, clone, state._function_code(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_1596____2346ca5bf6), (state, ))
                value_529 = _roots.keep(value_528())
                value_530 = _Cell(value_529)
                _stmt_stack[-1].append(value_530)
                value_531 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_523, value_524, value_525, value_526, value_527, value_530)
                _stmt_stack[-1].append(value_531)
                value_532 = _Cell(value_531)
                _stmt_stack[-1].append(value_532)
                value_533 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_522, value_532)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_534 = local_t2p_l4107_f3efcf7733_117
                value_535 = _Cell(value_534)
                _stmt_stack[-1].append(value_535)
                value_536 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_536)
                value_537 = _Cell(value_536)
                _stmt_stack[-1].append(value_537)
                value_538 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_535, value_537)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_539 = local_t2p_l4108_5a8e364a50_121
                value_540 = _Cell(value_539)
                _stmt_stack[-1].append(value_540)
                value_541 = _Cell("isIOSWebKit")
                _stmt_stack[-1].append(value_541)
                value_542 = _Cell(0.0)
                _stmt_stack[-1].append(value_542)
                value_543 = _Cell("()=>{if(_isIOSResult!==void 0)return _isIOSResult;if(typeof navigator===`undefined`)return _isIOSResult=false;if(/iP(hone|od|ad)/.test(navigator.userAgent))return _isIOSResult=true;const mtp=navigator.maxTouchPoints;return _isIOSResult=navigator.platform===`MacIntel`&&mtp!==void 0&&mtp>0}")
                _stmt_stack[-1].append(value_543)
                value_544 = _Cell(False)
                _stmt_stack[-1].append(value_544)
                value_545 = _Cell(True)
                _stmt_stack[-1].append(value_545)
                value_546 = local_t2p_l4107_f3efcf7733_117
                value_547 = _Cell(value_546)
                _stmt_stack[-1].append(value_547)
                def value_548(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_1861____ee108e5890(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_549 = capture0.get()
                        value_550 = _Cell(value_549)
                        return value_548(value_550)
                    return _Function(unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_1861____ee108e5890, invoke, clone, state._function_code(unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_1861____ee108e5890), (state, capture0,))
                value_551 = _roots.keep(value_548(value_547))
                value_552 = _Cell(value_551)
                _stmt_stack[-1].append(value_552)
                value_553 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_541, value_542, value_543, value_544, value_545, value_552)
                _stmt_stack[-1].append(value_553)
                value_554 = _Cell(value_553)
                _stmt_stack[-1].append(value_554)
                value_555 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_540, value_554)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_556 = local_t2p_l4109_22995f6435_125
                value_557 = _Cell(value_556)
                _stmt_stack[-1].append(value_557)
                value_558 = _Cell("_resetIOSDetectionForTests")
                _stmt_stack[-1].append(value_558)
                value_559 = _Cell(0.0)
                _stmt_stack[-1].append(value_559)
                value_560 = _Cell("()=>{_isIOSResult=void 0}")
                _stmt_stack[-1].append(value_560)
                value_561 = _Cell(False)
                _stmt_stack[-1].append(value_561)
                value_562 = _Cell(True)
                _stmt_stack[-1].append(value_562)
                value_563 = local_t2p_l4107_f3efcf7733_117
                value_564 = _Cell(value_563)
                _stmt_stack[-1].append(value_564)
                def value_565(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_2184____74327b5010(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_566 = capture0.get()
                        value_567 = _Cell(value_566)
                        return value_565(value_567)
                    return _Function(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_2184____74327b5010, invoke, clone, state._function_code(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_2184____74327b5010), (state, capture0,))
                value_568 = _roots.keep(value_565(value_564))
                value_569 = _Cell(value_568)
                _stmt_stack[-1].append(value_569)
                value_570 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_558, value_559, value_560, value_561, value_562, value_569)
                _stmt_stack[-1].append(value_570)
                value_571 = _Cell(value_570)
                _stmt_stack[-1].append(value_571)
                value_572 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_557, value_571)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_573 = local_t2p_l4110_f551861b4f_129
                value_574 = _Cell(value_573)
                _stmt_stack[-1].append(value_574)
                value_575 = _Cell("getRect")
                _stmt_stack[-1].append(value_575)
                value_576 = _Cell(1.0)
                _stmt_stack[-1].append(value_576)
                value_577 = _Cell("element=>{const{offsetWidth,offsetHeight}=element;return{width:offsetWidth,height:offsetHeight}}")
                _stmt_stack[-1].append(value_577)
                value_578 = _Cell(False)
                _stmt_stack[-1].append(value_578)
                value_579 = _Cell(True)
                _stmt_stack[-1].append(value_579)
                def value_580():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_2224____6d2f2c6637(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_580()
                    return _Function(unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_2224____6d2f2c6637, invoke, clone, state._function_code(unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_2224____6d2f2c6637), (state, ))
                value_581 = _roots.keep(value_580())
                value_582 = _Cell(value_581)
                _stmt_stack[-1].append(value_582)
                value_583 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_575, value_576, value_577, value_578, value_579, value_582)
                _stmt_stack[-1].append(value_583)
                value_584 = _Cell(value_583)
                _stmt_stack[-1].append(value_584)
                value_585 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_574, value_584)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_586 = local_t2p_l4111_7483a19298_133
                value_587 = _Cell(value_586)
                _stmt_stack[-1].append(value_587)
                value_588 = _Cell("defaultKeyExtractor")
                _stmt_stack[-1].append(value_588)
                value_589 = _Cell(1.0)
                _stmt_stack[-1].append(value_589)
                value_590 = _Cell("index=>index")
                _stmt_stack[-1].append(value_590)
                value_591 = _Cell(False)
                _stmt_stack[-1].append(value_591)
                value_592 = _Cell(True)
                _stmt_stack[-1].append(value_592)
                def value_593():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_2347____3e8e596c0d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_593()
                    return _Function(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_2347____3e8e596c0d, invoke, clone, state._function_code(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_2347____3e8e596c0d), (state, ))
                value_594 = _roots.keep(value_593())
                value_595 = _Cell(value_594)
                _stmt_stack[-1].append(value_595)
                value_596 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_588, value_589, value_590, value_591, value_592, value_595)
                _stmt_stack[-1].append(value_596)
                value_597 = _Cell(value_596)
                _stmt_stack[-1].append(value_597)
                value_598 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_587, value_597)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_599 = local_t2p_l4112_7305eacbac_137
                value_600 = _Cell(value_599)
                _stmt_stack[-1].append(value_600)
                value_601 = _Cell("defaultRangeExtractor")
                _stmt_stack[-1].append(value_601)
                value_602 = _Cell(1.0)
                _stmt_stack[-1].append(value_602)
                value_603 = _Cell("range=>{const start=Math.max(range.startIndex-range.overscan,0);const len=Math.min(range.endIndex+range.overscan,range.count-1)-start+1;const arr=new Array(len);for(let i=0;i<len;i++)arr[i]=start+i;return arr}")
                _stmt_stack[-1].append(value_603)
                value_604 = _Cell(False)
                _stmt_stack[-1].append(value_604)
                value_605 = _Cell(True)
                _stmt_stack[-1].append(value_605)
                def value_606():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_2388____3f003de0b9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_606()
                    return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_2388____3f003de0b9, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_2388____3f003de0b9), (state, ))
                value_607 = _roots.keep(value_606())
                value_608 = _Cell(value_607)
                _stmt_stack[-1].append(value_608)
                value_609 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_601, value_602, value_603, value_604, value_605, value_608)
                _stmt_stack[-1].append(value_609)
                value_610 = _Cell(value_609)
                _stmt_stack[-1].append(value_610)
                value_611 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_600, value_610)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_612 = local_t2p_l4113_f7281a916c_141
                value_613 = _Cell(value_612)
                _stmt_stack[-1].append(value_613)
                value_614 = _Cell("observeElementRect")
                _stmt_stack[-1].append(value_614)
                value_615 = _Cell(2.0)
                _stmt_stack[-1].append(value_615)
                value_616 = _Cell("(instance,cb)=>{const element=instance.scrollElement;if(!element)return;const targetWindow=instance.targetWindow;if(!targetWindow)return;const handler=rect=>{const{width,height}=rect;cb({width:Math.round(width),height:Math.round(height)})};handler(getRect(element));if(!targetWindow.ResizeObserver)return()=>{};const observer=new targetWindow.ResizeObserver(entries=>{const run=()=>{const entry=entries[0];if(entry==null?void 0:entry.borderBoxSize){const box=entry.borderBoxSize[0];if(box){handler({width:box.inlineSize,height:box.blockSize});return}}handler(getRect(element))};instance.options.useAnimationFrameWithResizeObserver?requestAnimationFrame(run):run()});observer.observe(element,{box:`border-box`});return()=>{observer.unobserve(element)}}")
                _stmt_stack[-1].append(value_616)
                value_617 = _Cell(False)
                _stmt_stack[-1].append(value_617)
                value_618 = _Cell(True)
                _stmt_stack[-1].append(value_618)
                value_619 = local_t2p_l4110_f551861b4f_129
                value_620 = _Cell(value_619)
                _stmt_stack[-1].append(value_620)
                def value_621(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_2623____e7d53b5a01(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_622 = capture0.get()
                        value_623 = _Cell(value_622)
                        return value_621(value_623)
                    return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_2623____e7d53b5a01, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_2623____e7d53b5a01), (state, capture0,))
                value_624 = _roots.keep(value_621(value_620))
                value_625 = _Cell(value_624)
                _stmt_stack[-1].append(value_625)
                value_626 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_614, value_615, value_616, value_617, value_618, value_625)
                _stmt_stack[-1].append(value_626)
                value_627 = _Cell(value_626)
                _stmt_stack[-1].append(value_627)
                value_628 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_613, value_627)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_629 = local_t2p_l4114_4c8fe9d139_145
                value_630 = _Cell(value_629)
                _stmt_stack[-1].append(value_630)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_631 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_631)
                        local_t2p_l4139_2f7d79d12c_631 = value_631
                        _roots.scopes[-1].append(local_t2p_l4139_2f7d79d12c_631)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_633 = local_t2p_l4139_2f7d79d12c_631
                        value_634 = _Cell(value_633)
                        _stmt_stack[-1].append(value_634)
                        value_635 = _Cell("passive")
                        _stmt_stack[-1].append(value_635)
                        value_636 = True
                        value_637 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_636,))
                        _stmt_stack[-1].append(value_637)
                        value_638 = _Cell(value_637)
                        _stmt_stack[-1].append(value_638)
                        value_639 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_634, value_635, value_638)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_640 = local_t2p_l4139_2f7d79d12c_631
                    value_641 = value_640
                value_642 = _Cell(value_641)
                _stmt_stack[-1].append(value_642)
                value_643 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_630, value_642)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_644 = local_t2p_l4115_3b35d9eb44_149
                value_645 = _Cell(value_644)
                _stmt_stack[-1].append(value_645)
                value_646 = _Cell("observeWindowRect")
                _stmt_stack[-1].append(value_646)
                value_647 = _Cell(2.0)
                _stmt_stack[-1].append(value_647)
                value_648 = _Cell("(instance,cb)=>{const element=instance.scrollElement;if(!element)return;const handler=()=>{cb({width:element.innerWidth,height:element.innerHeight})};handler();element.addEventListener(`resize`,handler,addEventListenerOptions);return()=>{element.removeEventListener(`resize`,handler)}}")
                _stmt_stack[-1].append(value_648)
                value_649 = _Cell(False)
                _stmt_stack[-1].append(value_649)
                value_650 = _Cell(True)
                _stmt_stack[-1].append(value_650)
                value_651 = local_t2p_l4114_4c8fe9d139_145
                value_652 = _Cell(value_651)
                _stmt_stack[-1].append(value_652)
                def value_653(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_3444____5e19137510(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_654 = capture0.get()
                        value_655 = _Cell(value_654)
                        return value_653(value_655)
                    return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_3444____5e19137510, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_3444____5e19137510), (state, capture0,))
                value_656 = _roots.keep(value_653(value_652))
                value_657 = _Cell(value_656)
                _stmt_stack[-1].append(value_657)
                value_658 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_646, value_647, value_648, value_649, value_650, value_657)
                _stmt_stack[-1].append(value_658)
                value_659 = _Cell(value_658)
                _stmt_stack[-1].append(value_659)
                value_660 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_645, value_659)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_661 = local_t2p_l4116_074f872b18_153
                value_662 = _Cell(value_661)
                _stmt_stack[-1].append(value_662)
                value_663 = _Cell("window")
                _stmt_stack[-1].append(value_663)
                value_664 = _Cell(True)
                _stmt_stack[-1].append(value_664)
                value_665 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, value_663, value_664)
                value_666 = value_665
                value_667 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_666,))
                _stmt_stack[-1].append(value_667)
                value_668 = _Cell(value_667)
                _stmt_stack[-1].append(value_668)
                value_669 = "undefined"
                value_670 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_669,))
                _stmt_stack[-1].append(value_670)
                value_671 = _Cell(value_670)
                _stmt_stack[-1].append(value_671)
                value_672 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_668, value_671)
                value_673 = value_672
                value_674 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_673,))
                _stmt_stack[-1].append(value_674)
                value_675 = _Cell(value_674)
                _stmt_stack[-1].append(value_675)
                value_676 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_675)
                if value_676:
                    value_678 = True
                    value_679 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_678,))
                    _stmt_stack[-1].append(value_679)
                    value_677 = value_679
                else:
                    value_680 = _Cell("window")
                    _stmt_stack[-1].append(value_680)
                    value_681 = _Cell(True)
                    _stmt_stack[-1].append(value_681)
                    value_682 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_680, value_681)
                    _stmt_stack[-1].append(value_682)
                    value_683 = _Cell(value_682)
                    _stmt_stack[-1].append(value_683)
                    value_684 = "onscrollend"
                    value_685 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_684,))
                    _stmt_stack[-1].append(value_685)
                    value_686 = _Cell(value_685)
                    _stmt_stack[-1].append(value_686)
                    value_687 = unit_73e301235121.fn_t2p_rt_core_ts_jsIn_394998____501b123f07(state, value_683, value_686)
                    value_688 = value_687
                    value_689 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_688,))
                    _stmt_stack[-1].append(value_689)
                    value_677 = value_689
                value_690 = _Cell(value_677)
                _stmt_stack[-1].append(value_690)
                value_691 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_662, value_690)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_692 = local_t2p_l4117_3188006b9f_157
                value_693 = _Cell(value_692)
                _stmt_stack[-1].append(value_693)
                value_694 = _Cell("observeOffset")
                _stmt_stack[-1].append(value_694)
                value_695 = _Cell(3.0)
                _stmt_stack[-1].append(value_695)
                value_696 = _Cell("(instance,cb,readOffset)=>{const element=instance.scrollElement;if(!element)return;const targetWindow=instance.targetWindow;if(!targetWindow)return;const registerScrollendEvent=instance.options.useScrollendEvent&&supportsScrollend;let offset=0;const fallback=registerScrollendEvent?null:debounce(targetWindow,()=>cb(offset,false),instance.options.isScrollingResetDelay);const createHandler=isScrolling=>()=>{offset=readOffset(element);fallback?.();cb(offset,isScrolling)};const handler=createHandler(true);const endHandler=createHandler(false);element.addEventListener(`scroll`,handler,addEventListenerOptions);if(registerScrollendEvent)element.addEventListener(`scrollend`,endHandler,addEventListenerOptions);return()=>{element.removeEventListener(`scroll`,handler);if(registerScrollendEvent)element.removeEventListener(`scrollend`,endHandler);fallback?.cancel()}}")
                _stmt_stack[-1].append(value_696)
                value_697 = _Cell(False)
                _stmt_stack[-1].append(value_697)
                value_698 = _Cell(True)
                _stmt_stack[-1].append(value_698)
                value_699 = local_t2p_l4106_b6111ee578_113
                value_700 = _Cell(value_699)
                _stmt_stack[-1].append(value_700)
                value_701 = local_t2p_l4114_4c8fe9d139_145
                value_702 = _Cell(value_701)
                _stmt_stack[-1].append(value_702)
                value_703 = local_t2p_l4116_074f872b18_153
                value_704 = _Cell(value_703)
                _stmt_stack[-1].append(value_704)
                def value_705(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_3829____68e16d9893(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_706 = capture0.get()
                        value_707 = _Cell(value_706)
                        value_708 = capture1.get()
                        value_709 = _Cell(value_708)
                        value_710 = capture2.get()
                        value_711 = _Cell(value_710)
                        return value_705(value_707, value_709, value_711)
                    return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_3829____68e16d9893, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_3829____68e16d9893), (state, capture0, capture1, capture2,))
                value_712 = _roots.keep(value_705(value_700, value_702, value_704))
                value_713 = _Cell(value_712)
                _stmt_stack[-1].append(value_713)
                value_714 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_694, value_695, value_696, value_697, value_698, value_713)
                _stmt_stack[-1].append(value_714)
                value_715 = _Cell(value_714)
                _stmt_stack[-1].append(value_715)
                value_716 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_693, value_715)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_717 = local_t2p_l4118_82e8a6ae5a_161
                value_718 = _Cell(value_717)
                _stmt_stack[-1].append(value_718)
                value_719 = _Cell("observeElementOffset")
                _stmt_stack[-1].append(value_719)
                value_720 = _Cell(2.0)
                _stmt_stack[-1].append(value_720)
                value_721 = _Cell("(instance,cb)=>observeOffset(instance,cb,el=>{const{horizontal,isRtl}=instance.options;return horizontal?el.scrollLeft*(isRtl&&-1||1):el.scrollTop})")
                _stmt_stack[-1].append(value_721)
                value_722 = _Cell(False)
                _stmt_stack[-1].append(value_722)
                value_723 = _Cell(True)
                _stmt_stack[-1].append(value_723)
                value_724 = local_t2p_l4117_3188006b9f_157
                value_725 = _Cell(value_724)
                _stmt_stack[-1].append(value_725)
                def value_726(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_4722____2465485266(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_727 = capture0.get()
                        value_728 = _Cell(value_727)
                        return value_726(value_728)
                    return _Function(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_4722____2465485266, invoke, clone, state._function_code(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_4722____2465485266), (state, capture0,))
                value_729 = _roots.keep(value_726(value_725))
                value_730 = _Cell(value_729)
                _stmt_stack[-1].append(value_730)
                value_731 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_719, value_720, value_721, value_722, value_723, value_730)
                _stmt_stack[-1].append(value_731)
                value_732 = _Cell(value_731)
                _stmt_stack[-1].append(value_732)
                value_733 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_718, value_732)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_734 = local_t2p_l4119_433d2e3278_165
                value_735 = _Cell(value_734)
                _stmt_stack[-1].append(value_735)
                value_736 = _Cell("observeWindowOffset")
                _stmt_stack[-1].append(value_736)
                value_737 = _Cell(2.0)
                _stmt_stack[-1].append(value_737)
                value_738 = _Cell("(instance,cb)=>observeOffset(instance,cb,win=>instance.options.horizontal?win.scrollX:win.scrollY)")
                _stmt_stack[-1].append(value_738)
                value_739 = _Cell(False)
                _stmt_stack[-1].append(value_739)
                value_740 = _Cell(True)
                _stmt_stack[-1].append(value_740)
                value_741 = local_t2p_l4117_3188006b9f_157
                value_742 = _Cell(value_741)
                _stmt_stack[-1].append(value_742)
                def value_743(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_4897____f1d4c0624f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_744 = capture0.get()
                        value_745 = _Cell(value_744)
                        return value_743(value_745)
                    return _Function(unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_4897____f1d4c0624f, invoke, clone, state._function_code(unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_4897____f1d4c0624f), (state, capture0,))
                value_746 = _roots.keep(value_743(value_742))
                value_747 = _Cell(value_746)
                _stmt_stack[-1].append(value_747)
                value_748 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_736, value_737, value_738, value_739, value_740, value_747)
                _stmt_stack[-1].append(value_748)
                value_749 = _Cell(value_748)
                _stmt_stack[-1].append(value_749)
                value_750 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_735, value_749)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_751 = local_t2p_l4120_7a046de6a2_169
                value_752 = _Cell(value_751)
                _stmt_stack[-1].append(value_752)
                value_753 = _Cell("measureElement")
                _stmt_stack[-1].append(value_753)
                value_754 = _Cell(3.0)
                _stmt_stack[-1].append(value_754)
                value_755 = _Cell("(element,entry,instance)=>{if(instance.options.useCachedMeasurements){const index=instance.indexFromElement(element);const key=instance.options.getItemKey(index);return instance.itemSizeCache.get(key)??instance.options.estimateSize(index)}if(entry==null?void 0:entry.borderBoxSize){const box=entry.borderBoxSize[0];if(box)return Math.round(box[instance.options.horizontal?`inlineSize`:`blockSize`])}if(!entry){const index=instance.indexFromElement(element);const key=instance.options.getItemKey(index);const cachedSize=instance.itemSizeCache.get(key);if(cachedSize!==void 0)return cachedSize}return element[instance.options.horizontal?`offsetWidth`:`offsetHeight`]}")
                _stmt_stack[-1].append(value_755)
                value_756 = _Cell(False)
                _stmt_stack[-1].append(value_756)
                value_757 = _Cell(True)
                _stmt_stack[-1].append(value_757)
                def value_758():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_5017____6dec66f5c3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_758()
                    return _Function(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_5017____6dec66f5c3, invoke, clone, state._function_code(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_5017____6dec66f5c3), (state, ))
                value_759 = _roots.keep(value_758())
                value_760 = _Cell(value_759)
                _stmt_stack[-1].append(value_760)
                value_761 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_753, value_754, value_755, value_756, value_757, value_760)
                _stmt_stack[-1].append(value_761)
                value_762 = _Cell(value_761)
                _stmt_stack[-1].append(value_762)
                value_763 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_752, value_762)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_764 = local_t2p_l4121_d223039a50_173
                value_765 = _Cell(value_764)
                _stmt_stack[-1].append(value_765)
                value_766 = _Cell("scrollWithAdjustments")
                _stmt_stack[-1].append(value_766)
                value_767 = _Cell(3.0)
                _stmt_stack[-1].append(value_767)
                value_768 = _Cell("(offset,{adjustments=0,behavior},instance)=>{var _a,_b;(_b=(_a=instance.scrollElement)==null?void 0:_a.scrollTo)==null||_b.call(_a,{[instance.options.horizontal?`left`:`top`]:offset+adjustments,behavior})}")
                _stmt_stack[-1].append(value_768)
                value_769 = _Cell(False)
                _stmt_stack[-1].append(value_769)
                value_770 = _Cell(True)
                _stmt_stack[-1].append(value_770)
                def value_771():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_5711____5f5fb33eca(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_771()
                    return _Function(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_5711____5f5fb33eca, invoke, clone, state._function_code(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_5711____5f5fb33eca), (state, ))
                value_772 = _roots.keep(value_771())
                value_773 = _Cell(value_772)
                _stmt_stack[-1].append(value_773)
                value_774 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_766, value_767, value_768, value_769, value_770, value_773)
                _stmt_stack[-1].append(value_774)
                value_775 = _Cell(value_774)
                _stmt_stack[-1].append(value_775)
                value_776 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_765, value_775)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_777 = local_t2p_l4122_5101f5d3d0_177
                value_778 = _Cell(value_777)
                _stmt_stack[-1].append(value_778)
                value_779 = local_t2p_l4121_d223039a50_173
                value_780 = _Cell(value_779)
                _stmt_stack[-1].append(value_780)
                value_781 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_780)
                _stmt_stack[-1].append(value_781)
                value_782 = _Cell(value_781)
                _stmt_stack[-1].append(value_782)
                value_783 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_778, value_782)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_784 = local_t2p_l4123_e08087cbf6_181
                value_785 = _Cell(value_784)
                _stmt_stack[-1].append(value_785)
                value_786 = local_t2p_l4121_d223039a50_173
                value_787 = _Cell(value_786)
                _stmt_stack[-1].append(value_787)
                value_788 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_787)
                _stmt_stack[-1].append(value_788)
                value_789 = _Cell(value_788)
                _stmt_stack[-1].append(value_789)
                value_790 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_785, value_789)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_791 = local_t2p_l4124_75a8497273_185
                value_792 = _Cell(value_791)
                _stmt_stack[-1].append(value_792)
                value_793 = local_t2p_l4092_187b056738_7
                value_794 = _Cell(value_793)
                _stmt_stack[-1].append(value_794)
                value_795 = local_t2p_l4093_716d0c82fd_16
                value_796 = _Cell(value_795)
                _stmt_stack[-1].append(value_796)
                value_797 = local_t2p_l4094_fe32f84f97_25
                value_798 = _Cell(value_797)
                _stmt_stack[-1].append(value_798)
                value_799 = local_t2p_l4105_1cdad312a3_109
                value_800 = _Cell(value_799)
                _stmt_stack[-1].append(value_800)
                value_801 = local_t2p_l4108_5a8e364a50_121
                value_802 = _Cell(value_801)
                _stmt_stack[-1].append(value_802)
                value_803 = local_t2p_l4111_7483a19298_133
                value_804 = _Cell(value_803)
                _stmt_stack[-1].append(value_804)
                value_805 = local_t2p_l4112_7305eacbac_137
                value_806 = _Cell(value_805)
                _stmt_stack[-1].append(value_806)
                value_807 = local_t2p_l4114_4c8fe9d139_145
                value_808 = _Cell(value_807)
                _stmt_stack[-1].append(value_808)
                value_809 = local_t2p_l4120_7a046de6a2_169
                value_810 = _Cell(value_809)
                _stmt_stack[-1].append(value_810)
                value_811 = local_t2p_l4125_91372ee6be_194
                value_812 = _Cell(value_811)
                _stmt_stack[-1].append(value_812)
                value_813 = local_t2p_l4096_d157624db5_43
                value_814 = _Cell(value_813)
                _stmt_stack[-1].append(value_814)
                value_815 = unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_class_expres_7239f5bcef(state, value_794, value_796, value_798, value_800, value_802, value_804, value_806, value_808, value_810, value_812, value_814)
                _stmt_stack[-1].append(value_815)
                value_816 = _Cell(value_815)
                _stmt_stack[-1].append(value_816)
                value_817 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_792, value_816)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_818 = local_t2p_l4125_91372ee6be_194
                value_819 = _Cell(value_818)
                _stmt_stack[-1].append(value_819)
                value_820 = _Cell("findNearestBinarySearch")
                _stmt_stack[-1].append(value_820)
                value_821 = _Cell(4.0)
                _stmt_stack[-1].append(value_821)
                value_822 = _Cell("(low,high,getCurrentValue,value)=>{while(low<=high){const middle=(low+high)/2|0;const currentValue=getCurrentValue(middle);if(currentValue<value)low=middle+1;else if(currentValue>value)high=middle-1;else return middle}if(low>0)return low-1;else return 0}")
                _stmt_stack[-1].append(value_822)
                value_823 = _Cell(False)
                _stmt_stack[-1].append(value_823)
                value_824 = _Cell(True)
                _stmt_stack[-1].append(value_824)
                def value_825():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_30073___905e36d4d5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_825()
                    return _Function(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_30073___905e36d4d5, invoke, clone, state._function_code(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_30073___905e36d4d5), (state, ))
                value_826 = _roots.keep(value_825())
                value_827 = _Cell(value_826)
                _stmt_stack[-1].append(value_827)
                value_828 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_820, value_821, value_822, value_823, value_824, value_827)
                _stmt_stack[-1].append(value_828)
                value_829 = _Cell(value_828)
                _stmt_stack[-1].append(value_829)
                value_830 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_819, value_829)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_831 = local_t2p_l4126_930318b9f3_198
                value_832 = _Cell(value_831)
                _stmt_stack[-1].append(value_832)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_833 = local_t2p_l4102_783f73f994_97
                        value_834 = _Cell(value_833)
                        _stmt_stack[-1].append(value_834)
                        value_835 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_834)
                        _stmt_stack[-1].append(value_835)
                        local_t2p_l4140_381be2339f_835 = value_835
                        _roots.scopes[-1].append(local_t2p_l4140_381be2339f_835)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_837 = local_t2p_l4140_381be2339f_835
                        value_838 = _Cell(value_837)
                        _stmt_stack[-1].append(value_838)
                        value_839 = "n"
                        value_840 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_839,))
                        _stmt_stack[-1].append(value_840)
                        value_841 = _Cell(value_840)
                        _stmt_stack[-1].append(value_841)
                        value_842 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_838, value_841)
                        _stmt_stack[-1].append(value_842)
                        local_t2p_l4141_0e4760964c_842 = value_842
                        _roots.scopes[-1].append(local_t2p_l4141_0e4760964c_842)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_844 = local_t2p_l4140_381be2339f_835
                        value_845 = _Cell(value_844)
                        _stmt_stack[-1].append(value_845)
                        value_846 = local_t2p_l4141_0e4760964c_842
                        value_847 = _Cell(value_846)
                        _stmt_stack[-1].append(value_847)
                        value_848 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_845, value_847)
                        _stmt_stack[-1].append(value_848)
                        local_t2p_l4142_3cbdb2ed28_848 = value_848
                        _roots.scopes[-1].append(local_t2p_l4142_3cbdb2ed28_848)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_850 = local_t2p_l4142_3cbdb2ed28_848
                    value_851 = _Cell(value_850)
                    _stmt_stack[-1].append(value_851)
                    value_852 = local_t2p_l4140_381be2339f_835
                    value_853 = _Cell(value_852)
                    _stmt_stack[-1].append(value_853)
                    value_854 = local_t2p_l4141_0e4760964c_842
                    value_855 = _Cell(value_854)
                    _stmt_stack[-1].append(value_855)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_856 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_856)
                                    local_t2p_l4143_43b65b1995_856 = value_856
                                    _roots.scopes[-1].append(local_t2p_l4143_43b65b1995_856)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_858 = local_t2p_l4143_43b65b1995_856
                                    value_859 = _Cell(value_858)
                                    _stmt_stack[-1].append(value_859)
                                    value_860 = _Cell("Virtualizer")
                                    _stmt_stack[-1].append(value_860)
                                    value_861 = _Cell("Virtualizer")
                                    _stmt_stack[-1].append(value_861)
                                    value_862 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_862)
                                    value_863 = _Cell("()=>Virtualizer")
                                    _stmt_stack[-1].append(value_863)
                                    value_864 = _Cell(False)
                                    _stmt_stack[-1].append(value_864)
                                    value_865 = _Cell(True)
                                    _stmt_stack[-1].append(value_865)
                                    value_866 = local_t2p_l4124_75a8497273_185
                                    value_867 = _Cell(value_866)
                                    _stmt_stack[-1].append(value_867)
                                    def value_868(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_31927___fd4cd687da(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_869 = capture0.get()
                                            value_870 = _Cell(value_869)
                                            return value_868(value_870)
                                        return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_31927___fd4cd687da, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_31927___fd4cd687da), (state, capture0,))
                                    value_871 = _roots.keep(value_868(value_867))
                                    value_872 = _Cell(value_871)
                                    _stmt_stack[-1].append(value_872)
                                    value_873 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_861, value_862, value_863, value_864, value_865, value_872)
                                    _stmt_stack[-1].append(value_873)
                                    value_874 = _Cell(value_873)
                                    _stmt_stack[-1].append(value_874)
                                    value_875 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_859, value_860, value_874)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_876 = local_t2p_l4143_43b65b1995_856
                                    value_877 = _Cell(value_876)
                                    _stmt_stack[-1].append(value_877)
                                    value_878 = _Cell("_resetIOSDetectionForTests")
                                    _stmt_stack[-1].append(value_878)
                                    value_879 = _Cell("_resetIOSDetectionForTests")
                                    _stmt_stack[-1].append(value_879)
                                    value_880 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_880)
                                    value_881 = _Cell("()=>_resetIOSDetectionForTests")
                                    _stmt_stack[-1].append(value_881)
                                    value_882 = _Cell(False)
                                    _stmt_stack[-1].append(value_882)
                                    value_883 = _Cell(True)
                                    _stmt_stack[-1].append(value_883)
                                    value_884 = local_t2p_l4109_22995f6435_125
                                    value_885 = _Cell(value_884)
                                    _stmt_stack[-1].append(value_885)
                                    def value_886(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_31970___301b9745c0(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_887 = capture0.get()
                                            value_888 = _Cell(value_887)
                                            return value_886(value_888)
                                        return _Function(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_31970___301b9745c0, invoke, clone, state._function_code(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_31970___301b9745c0), (state, capture0,))
                                    value_889 = _roots.keep(value_886(value_885))
                                    value_890 = _Cell(value_889)
                                    _stmt_stack[-1].append(value_890)
                                    value_891 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_879, value_880, value_881, value_882, value_883, value_890)
                                    _stmt_stack[-1].append(value_891)
                                    value_892 = _Cell(value_891)
                                    _stmt_stack[-1].append(value_892)
                                    value_893 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_877, value_878, value_892)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_894 = local_t2p_l4143_43b65b1995_856
                                    value_895 = _Cell(value_894)
                                    _stmt_stack[-1].append(value_895)
                                    value_896 = _Cell("approxEqual")
                                    _stmt_stack[-1].append(value_896)
                                    value_897 = _Cell("approxEqual")
                                    _stmt_stack[-1].append(value_897)
                                    value_898 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_898)
                                    value_899 = _Cell("()=>approxEqual")
                                    _stmt_stack[-1].append(value_899)
                                    value_900 = _Cell(False)
                                    _stmt_stack[-1].append(value_900)
                                    value_901 = _Cell(True)
                                    _stmt_stack[-1].append(value_901)
                                    value_902 = local_t2p_l4105_1cdad312a3_109
                                    value_903 = _Cell(value_902)
                                    _stmt_stack[-1].append(value_903)
                                    def value_904(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_32013___3106cfa222(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_905 = capture0.get()
                                            value_906 = _Cell(value_905)
                                            return value_904(value_906)
                                        return _Function(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_32013___3106cfa222, invoke, clone, state._function_code(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_32013___3106cfa222), (state, capture0,))
                                    value_907 = _roots.keep(value_904(value_903))
                                    value_908 = _Cell(value_907)
                                    _stmt_stack[-1].append(value_908)
                                    value_909 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_897, value_898, value_899, value_900, value_901, value_908)
                                    _stmt_stack[-1].append(value_909)
                                    value_910 = _Cell(value_909)
                                    _stmt_stack[-1].append(value_910)
                                    value_911 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_895, value_896, value_910)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_912 = local_t2p_l4143_43b65b1995_856
                                    value_913 = _Cell(value_912)
                                    _stmt_stack[-1].append(value_913)
                                    value_914 = _Cell("debounce")
                                    _stmt_stack[-1].append(value_914)
                                    value_915 = _Cell("debounce")
                                    _stmt_stack[-1].append(value_915)
                                    value_916 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_916)
                                    value_917 = _Cell("()=>debounce")
                                    _stmt_stack[-1].append(value_917)
                                    value_918 = _Cell(False)
                                    _stmt_stack[-1].append(value_918)
                                    value_919 = _Cell(True)
                                    _stmt_stack[-1].append(value_919)
                                    value_920 = local_t2p_l4106_b6111ee578_113
                                    value_921 = _Cell(value_920)
                                    _stmt_stack[-1].append(value_921)
                                    def value_922(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_32038___2c770f6181(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_923 = capture0.get()
                                            value_924 = _Cell(value_923)
                                            return value_922(value_924)
                                        return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_32038___2c770f6181, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_32038___2c770f6181), (state, capture0,))
                                    value_925 = _roots.keep(value_922(value_921))
                                    value_926 = _Cell(value_925)
                                    _stmt_stack[-1].append(value_926)
                                    value_927 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_915, value_916, value_917, value_918, value_919, value_926)
                                    _stmt_stack[-1].append(value_927)
                                    value_928 = _Cell(value_927)
                                    _stmt_stack[-1].append(value_928)
                                    value_929 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_913, value_914, value_928)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_930 = local_t2p_l4143_43b65b1995_856
                                    value_931 = _Cell(value_930)
                                    _stmt_stack[-1].append(value_931)
                                    value_932 = _Cell("defaultKeyExtractor")
                                    _stmt_stack[-1].append(value_932)
                                    value_933 = _Cell("defaultKeyExtractor")
                                    _stmt_stack[-1].append(value_933)
                                    value_934 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_934)
                                    value_935 = _Cell("()=>defaultKeyExtractor")
                                    _stmt_stack[-1].append(value_935)
                                    value_936 = _Cell(False)
                                    _stmt_stack[-1].append(value_936)
                                    value_937 = _Cell(True)
                                    _stmt_stack[-1].append(value_937)
                                    value_938 = local_t2p_l4111_7483a19298_133
                                    value_939 = _Cell(value_938)
                                    _stmt_stack[-1].append(value_939)
                                    def value_940(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_32071___60f5ac9e7e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_941 = capture0.get()
                                            value_942 = _Cell(value_941)
                                            return value_940(value_942)
                                        return _Function(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_32071___60f5ac9e7e, invoke, clone, state._function_code(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_32071___60f5ac9e7e), (state, capture0,))
                                    value_943 = _roots.keep(value_940(value_939))
                                    value_944 = _Cell(value_943)
                                    _stmt_stack[-1].append(value_944)
                                    value_945 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_933, value_934, value_935, value_936, value_937, value_944)
                                    _stmt_stack[-1].append(value_945)
                                    value_946 = _Cell(value_945)
                                    _stmt_stack[-1].append(value_946)
                                    value_947 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_931, value_932, value_946)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_948 = local_t2p_l4143_43b65b1995_856
                                    value_949 = _Cell(value_948)
                                    _stmt_stack[-1].append(value_949)
                                    value_950 = _Cell("defaultRangeExtractor")
                                    _stmt_stack[-1].append(value_950)
                                    value_951 = _Cell("defaultRangeExtractor")
                                    _stmt_stack[-1].append(value_951)
                                    value_952 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_952)
                                    value_953 = _Cell("()=>defaultRangeExtractor")
                                    _stmt_stack[-1].append(value_953)
                                    value_954 = _Cell(False)
                                    _stmt_stack[-1].append(value_954)
                                    value_955 = _Cell(True)
                                    _stmt_stack[-1].append(value_955)
                                    value_956 = local_t2p_l4112_7305eacbac_137
                                    value_957 = _Cell(value_956)
                                    _stmt_stack[-1].append(value_957)
                                    def value_958(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_32117___b604c8ae99(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_959 = capture0.get()
                                            value_960 = _Cell(value_959)
                                            return value_958(value_960)
                                        return _Function(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_32117___b604c8ae99, invoke, clone, state._function_code(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_32117___b604c8ae99), (state, capture0,))
                                    value_961 = _roots.keep(value_958(value_957))
                                    value_962 = _Cell(value_961)
                                    _stmt_stack[-1].append(value_962)
                                    value_963 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_951, value_952, value_953, value_954, value_955, value_962)
                                    _stmt_stack[-1].append(value_963)
                                    value_964 = _Cell(value_963)
                                    _stmt_stack[-1].append(value_964)
                                    value_965 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_949, value_950, value_964)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_966 = local_t2p_l4143_43b65b1995_856
                                    value_967 = _Cell(value_966)
                                    _stmt_stack[-1].append(value_967)
                                    value_968 = _Cell("elementScroll")
                                    _stmt_stack[-1].append(value_968)
                                    value_969 = _Cell("elementScroll")
                                    _stmt_stack[-1].append(value_969)
                                    value_970 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_970)
                                    value_971 = _Cell("()=>elementScroll")
                                    _stmt_stack[-1].append(value_971)
                                    value_972 = _Cell(False)
                                    _stmt_stack[-1].append(value_972)
                                    value_973 = _Cell(True)
                                    _stmt_stack[-1].append(value_973)
                                    value_974 = local_t2p_l4123_e08087cbf6_181
                                    value_975 = _Cell(value_974)
                                    _stmt_stack[-1].append(value_975)
                                    def value_976(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return fn_chunk_react_virtual_mjs_t2p_call_32157___132c237223(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_977 = capture0.get()
                                            value_978 = _Cell(value_977)
                                            return value_976(value_978)
                                        return _Function(fn_chunk_react_virtual_mjs_t2p_call_32157___132c237223, invoke, clone, state._function_code(fn_chunk_react_virtual_mjs_t2p_call_32157___132c237223), (state, capture0,))
                                    value_979 = _roots.keep(value_976(value_975))
                                    value_980 = _Cell(value_979)
                                    _stmt_stack[-1].append(value_980)
                                    value_981 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_969, value_970, value_971, value_972, value_973, value_980)
                                    _stmt_stack[-1].append(value_981)
                                    value_982 = _Cell(value_981)
                                    _stmt_stack[-1].append(value_982)
                                    value_983 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_967, value_968, value_982)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_984 = local_t2p_l4143_43b65b1995_856
                                    value_985 = _Cell(value_984)
                                    _stmt_stack[-1].append(value_985)
                                    value_986 = _Cell("measureElement")
                                    _stmt_stack[-1].append(value_986)
                                    value_987 = _Cell("measureElement")
                                    _stmt_stack[-1].append(value_987)
                                    value_988 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_988)
                                    value_989 = _Cell("()=>measureElement")
                                    _stmt_stack[-1].append(value_989)
                                    value_990 = _Cell(False)
                                    _stmt_stack[-1].append(value_990)
                                    value_991 = _Cell(True)
                                    _stmt_stack[-1].append(value_991)
                                    value_992 = local_t2p_l4120_7a046de6a2_169
                                    value_993 = _Cell(value_992)
                                    _stmt_stack[-1].append(value_993)
                                    def value_994(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_32190___207950cb95(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_995 = capture0.get()
                                            value_996 = _Cell(value_995)
                                            return value_994(value_996)
                                        return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_32190___207950cb95, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_32190___207950cb95), (state, capture0,))
                                    value_997 = _roots.keep(value_994(value_993))
                                    value_998 = _Cell(value_997)
                                    _stmt_stack[-1].append(value_998)
                                    value_999 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_987, value_988, value_989, value_990, value_991, value_998)
                                    _stmt_stack[-1].append(value_999)
                                    value_1000 = _Cell(value_999)
                                    _stmt_stack[-1].append(value_1000)
                                    value_1001 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_985, value_986, value_1000)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1002 = local_t2p_l4143_43b65b1995_856
                                    value_1003 = _Cell(value_1002)
                                    _stmt_stack[-1].append(value_1003)
                                    value_1004 = _Cell("memo")
                                    _stmt_stack[-1].append(value_1004)
                                    value_1005 = _Cell("memo")
                                    _stmt_stack[-1].append(value_1005)
                                    value_1006 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_1006)
                                    value_1007 = _Cell("()=>memo")
                                    _stmt_stack[-1].append(value_1007)
                                    value_1008 = _Cell(False)
                                    _stmt_stack[-1].append(value_1008)
                                    value_1009 = _Cell(True)
                                    _stmt_stack[-1].append(value_1009)
                                    value_1010 = local_t2p_l4093_716d0c82fd_16
                                    value_1011 = _Cell(value_1010)
                                    _stmt_stack[-1].append(value_1011)
                                    def value_1012(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_32214___0f62c80b59(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_1013 = capture0.get()
                                            value_1014 = _Cell(value_1013)
                                            return value_1012(value_1014)
                                        return _Function(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_32214___0f62c80b59, invoke, clone, state._function_code(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_32214___0f62c80b59), (state, capture0,))
                                    value_1015 = _roots.keep(value_1012(value_1011))
                                    value_1016 = _Cell(value_1015)
                                    _stmt_stack[-1].append(value_1016)
                                    value_1017 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1005, value_1006, value_1007, value_1008, value_1009, value_1016)
                                    _stmt_stack[-1].append(value_1017)
                                    value_1018 = _Cell(value_1017)
                                    _stmt_stack[-1].append(value_1018)
                                    value_1019 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1003, value_1004, value_1018)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1020 = local_t2p_l4143_43b65b1995_856
                                    value_1021 = _Cell(value_1020)
                                    _stmt_stack[-1].append(value_1021)
                                    value_1022 = _Cell("notUndefined")
                                    _stmt_stack[-1].append(value_1022)
                                    value_1023 = _Cell("notUndefined")
                                    _stmt_stack[-1].append(value_1023)
                                    value_1024 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_1024)
                                    value_1025 = _Cell("()=>notUndefined")
                                    _stmt_stack[-1].append(value_1025)
                                    value_1026 = _Cell(False)
                                    _stmt_stack[-1].append(value_1026)
                                    value_1027 = _Cell(True)
                                    _stmt_stack[-1].append(value_1027)
                                    value_1028 = local_t2p_l4094_fe32f84f97_25
                                    value_1029 = _Cell(value_1028)
                                    _stmt_stack[-1].append(value_1029)
                                    def value_1030(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_32236___2eb8a65bef(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_1031 = capture0.get()
                                            value_1032 = _Cell(value_1031)
                                            return value_1030(value_1032)
                                        return _Function(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_32236___2eb8a65bef, invoke, clone, state._function_code(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_32236___2eb8a65bef), (state, capture0,))
                                    value_1033 = _roots.keep(value_1030(value_1029))
                                    value_1034 = _Cell(value_1033)
                                    _stmt_stack[-1].append(value_1034)
                                    value_1035 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1023, value_1024, value_1025, value_1026, value_1027, value_1034)
                                    _stmt_stack[-1].append(value_1035)
                                    value_1036 = _Cell(value_1035)
                                    _stmt_stack[-1].append(value_1036)
                                    value_1037 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1021, value_1022, value_1036)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1038 = local_t2p_l4143_43b65b1995_856
                                    value_1039 = _Cell(value_1038)
                                    _stmt_stack[-1].append(value_1039)
                                    value_1040 = _Cell("observeElementOffset")
                                    _stmt_stack[-1].append(value_1040)
                                    value_1041 = _Cell("observeElementOffset")
                                    _stmt_stack[-1].append(value_1041)
                                    value_1042 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_1042)
                                    value_1043 = _Cell("()=>observeElementOffset")
                                    _stmt_stack[-1].append(value_1043)
                                    value_1044 = _Cell(False)
                                    _stmt_stack[-1].append(value_1044)
                                    value_1045 = _Cell(True)
                                    _stmt_stack[-1].append(value_1045)
                                    value_1046 = local_t2p_l4118_82e8a6ae5a_161
                                    value_1047 = _Cell(value_1046)
                                    _stmt_stack[-1].append(value_1047)
                                    def value_1048(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_32274___ae458778f0(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_1049 = capture0.get()
                                            value_1050 = _Cell(value_1049)
                                            return value_1048(value_1050)
                                        return _Function(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_32274___ae458778f0, invoke, clone, state._function_code(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_32274___ae458778f0), (state, capture0,))
                                    value_1051 = _roots.keep(value_1048(value_1047))
                                    value_1052 = _Cell(value_1051)
                                    _stmt_stack[-1].append(value_1052)
                                    value_1053 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1041, value_1042, value_1043, value_1044, value_1045, value_1052)
                                    _stmt_stack[-1].append(value_1053)
                                    value_1054 = _Cell(value_1053)
                                    _stmt_stack[-1].append(value_1054)
                                    value_1055 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1039, value_1040, value_1054)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1056 = local_t2p_l4143_43b65b1995_856
                                    value_1057 = _Cell(value_1056)
                                    _stmt_stack[-1].append(value_1057)
                                    value_1058 = _Cell("observeElementRect")
                                    _stmt_stack[-1].append(value_1058)
                                    value_1059 = _Cell("observeElementRect")
                                    _stmt_stack[-1].append(value_1059)
                                    value_1060 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_1060)
                                    value_1061 = _Cell("()=>observeElementRect")
                                    _stmt_stack[-1].append(value_1061)
                                    value_1062 = _Cell(False)
                                    _stmt_stack[-1].append(value_1062)
                                    value_1063 = _Cell(True)
                                    _stmt_stack[-1].append(value_1063)
                                    value_1064 = local_t2p_l4113_f7281a916c_141
                                    value_1065 = _Cell(value_1064)
                                    _stmt_stack[-1].append(value_1065)
                                    def value_1066(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_32318___3155d40d2f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_1067 = capture0.get()
                                            value_1068 = _Cell(value_1067)
                                            return value_1066(value_1068)
                                        return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_32318___3155d40d2f, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_32318___3155d40d2f), (state, capture0,))
                                    value_1069 = _roots.keep(value_1066(value_1065))
                                    value_1070 = _Cell(value_1069)
                                    _stmt_stack[-1].append(value_1070)
                                    value_1071 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1059, value_1060, value_1061, value_1062, value_1063, value_1070)
                                    _stmt_stack[-1].append(value_1071)
                                    value_1072 = _Cell(value_1071)
                                    _stmt_stack[-1].append(value_1072)
                                    value_1073 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1057, value_1058, value_1072)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1074 = local_t2p_l4143_43b65b1995_856
                                    value_1075 = _Cell(value_1074)
                                    _stmt_stack[-1].append(value_1075)
                                    value_1076 = _Cell("observeWindowOffset")
                                    _stmt_stack[-1].append(value_1076)
                                    value_1077 = _Cell("observeWindowOffset")
                                    _stmt_stack[-1].append(value_1077)
                                    value_1078 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_1078)
                                    value_1079 = _Cell("()=>observeWindowOffset")
                                    _stmt_stack[-1].append(value_1079)
                                    value_1080 = _Cell(False)
                                    _stmt_stack[-1].append(value_1080)
                                    value_1081 = _Cell(True)
                                    _stmt_stack[-1].append(value_1081)
                                    value_1082 = local_t2p_l4119_433d2e3278_165
                                    value_1083 = _Cell(value_1082)
                                    _stmt_stack[-1].append(value_1083)
                                    def value_1084(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_32361___8ba47185ab(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_1085 = capture0.get()
                                            value_1086 = _Cell(value_1085)
                                            return value_1084(value_1086)
                                        return _Function(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_32361___8ba47185ab, invoke, clone, state._function_code(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_32361___8ba47185ab), (state, capture0,))
                                    value_1087 = _roots.keep(value_1084(value_1083))
                                    value_1088 = _Cell(value_1087)
                                    _stmt_stack[-1].append(value_1088)
                                    value_1089 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1077, value_1078, value_1079, value_1080, value_1081, value_1088)
                                    _stmt_stack[-1].append(value_1089)
                                    value_1090 = _Cell(value_1089)
                                    _stmt_stack[-1].append(value_1090)
                                    value_1091 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1075, value_1076, value_1090)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1092 = local_t2p_l4143_43b65b1995_856
                                    value_1093 = _Cell(value_1092)
                                    _stmt_stack[-1].append(value_1093)
                                    value_1094 = _Cell("observeWindowRect")
                                    _stmt_stack[-1].append(value_1094)
                                    value_1095 = _Cell("observeWindowRect")
                                    _stmt_stack[-1].append(value_1095)
                                    value_1096 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_1096)
                                    value_1097 = _Cell("()=>observeWindowRect")
                                    _stmt_stack[-1].append(value_1097)
                                    value_1098 = _Cell(False)
                                    _stmt_stack[-1].append(value_1098)
                                    value_1099 = _Cell(True)
                                    _stmt_stack[-1].append(value_1099)
                                    value_1100 = local_t2p_l4115_3b35d9eb44_149
                                    value_1101 = _Cell(value_1100)
                                    _stmt_stack[-1].append(value_1101)
                                    def value_1102(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_32403___534dfe5620(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_1103 = capture0.get()
                                            value_1104 = _Cell(value_1103)
                                            return value_1102(value_1104)
                                        return _Function(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_32403___534dfe5620, invoke, clone, state._function_code(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_32403___534dfe5620), (state, capture0,))
                                    value_1105 = _roots.keep(value_1102(value_1101))
                                    value_1106 = _Cell(value_1105)
                                    _stmt_stack[-1].append(value_1106)
                                    value_1107 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1095, value_1096, value_1097, value_1098, value_1099, value_1106)
                                    _stmt_stack[-1].append(value_1107)
                                    value_1108 = _Cell(value_1107)
                                    _stmt_stack[-1].append(value_1108)
                                    value_1109 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1093, value_1094, value_1108)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1110 = local_t2p_l4143_43b65b1995_856
                                    value_1111 = _Cell(value_1110)
                                    _stmt_stack[-1].append(value_1111)
                                    value_1112 = _Cell("useVirtualizer")
                                    _stmt_stack[-1].append(value_1112)
                                    value_1113 = _Cell("useVirtualizer")
                                    _stmt_stack[-1].append(value_1113)
                                    value_1114 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_1114)
                                    value_1115 = _Cell("()=>useVirtualizer")
                                    _stmt_stack[-1].append(value_1115)
                                    value_1116 = _Cell(False)
                                    _stmt_stack[-1].append(value_1116)
                                    value_1117 = _Cell(True)
                                    _stmt_stack[-1].append(value_1117)
                                    value_1118 = local_t2p_l4098_dcc7a6d101_61
                                    value_1119 = _Cell(value_1118)
                                    _stmt_stack[-1].append(value_1119)
                                    def value_1120(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_32440___8a8617bc4d(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_1121 = capture0.get()
                                            value_1122 = _Cell(value_1121)
                                            return value_1120(value_1122)
                                        return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_32440___8a8617bc4d, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_32440___8a8617bc4d), (state, capture0,))
                                    value_1123 = _roots.keep(value_1120(value_1119))
                                    value_1124 = _Cell(value_1123)
                                    _stmt_stack[-1].append(value_1124)
                                    value_1125 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1113, value_1114, value_1115, value_1116, value_1117, value_1124)
                                    _stmt_stack[-1].append(value_1125)
                                    value_1126 = _Cell(value_1125)
                                    _stmt_stack[-1].append(value_1126)
                                    value_1127 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1111, value_1112, value_1126)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1128 = local_t2p_l4143_43b65b1995_856
                                    value_1129 = _Cell(value_1128)
                                    _stmt_stack[-1].append(value_1129)
                                    value_1130 = _Cell("useWindowVirtualizer")
                                    _stmt_stack[-1].append(value_1130)
                                    value_1131 = _Cell("useWindowVirtualizer")
                                    _stmt_stack[-1].append(value_1131)
                                    value_1132 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_1132)
                                    value_1133 = _Cell("()=>useWindowVirtualizer")
                                    _stmt_stack[-1].append(value_1133)
                                    value_1134 = _Cell(False)
                                    _stmt_stack[-1].append(value_1134)
                                    value_1135 = _Cell(True)
                                    _stmt_stack[-1].append(value_1135)
                                    value_1136 = local_t2p_l4099_55d2254279_70
                                    value_1137 = _Cell(value_1136)
                                    _stmt_stack[-1].append(value_1137)
                                    def value_1138(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_32480___1ae19366f4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_1139 = capture0.get()
                                            value_1140 = _Cell(value_1139)
                                            return value_1138(value_1140)
                                        return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_32480___1ae19366f4, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_32480___1ae19366f4), (state, capture0,))
                                    value_1141 = _roots.keep(value_1138(value_1137))
                                    value_1142 = _Cell(value_1141)
                                    _stmt_stack[-1].append(value_1142)
                                    value_1143 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1131, value_1132, value_1133, value_1134, value_1135, value_1142)
                                    _stmt_stack[-1].append(value_1143)
                                    value_1144 = _Cell(value_1143)
                                    _stmt_stack[-1].append(value_1144)
                                    value_1145 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1129, value_1130, value_1144)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1146 = local_t2p_l4143_43b65b1995_856
                                    value_1147 = _Cell(value_1146)
                                    _stmt_stack[-1].append(value_1147)
                                    value_1148 = _Cell("windowScroll")
                                    _stmt_stack[-1].append(value_1148)
                                    value_1149 = _Cell("windowScroll")
                                    _stmt_stack[-1].append(value_1149)
                                    value_1150 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_1150)
                                    value_1151 = _Cell("()=>windowScroll")
                                    _stmt_stack[-1].append(value_1151)
                                    value_1152 = _Cell(False)
                                    _stmt_stack[-1].append(value_1152)
                                    value_1153 = _Cell(True)
                                    _stmt_stack[-1].append(value_1153)
                                    value_1154 = local_t2p_l4122_5101f5d3d0_177
                                    value_1155 = _Cell(value_1154)
                                    _stmt_stack[-1].append(value_1155)
                                    def value_1156(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_32518___8949d6acb9(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_1157 = capture0.get()
                                            value_1158 = _Cell(value_1157)
                                            return value_1156(value_1158)
                                        return _Function(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_32518___8949d6acb9, invoke, clone, state._function_code(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_32518___8949d6acb9), (state, capture0,))
                                    value_1159 = _roots.keep(value_1156(value_1155))
                                    value_1160 = _Cell(value_1159)
                                    _stmt_stack[-1].append(value_1160)
                                    value_1161 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1149, value_1150, value_1151, value_1152, value_1153, value_1160)
                                    _stmt_stack[-1].append(value_1161)
                                    value_1162 = _Cell(value_1161)
                                    _stmt_stack[-1].append(value_1162)
                                    value_1163 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1147, value_1148, value_1162)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1164 = local_t2p_l4143_43b65b1995_856
                                value_1165 = value_1164
                            value_1166 = _Cell(value_1165)
                            _stmt_stack[-1].append(value_1166)
                            value_1167 = _roots.keep(_Vector([value_1166], 1))
                            local_t2p_l4144_a925c78a45_1167 = _roots.bind(_Cell(value_1167))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1169 = _roots.keep(local_t2p_l4144_a925c78a45_1167)
                        value_1170 = value_1169
                    value_1171 = _Cell(value_1170)
                    _stmt_stack[-1].append(value_1171)
                    value_1172 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_851, value_853, value_855, value_1171)
                    _stmt_stack[-1].append(value_1172)
                    value_1173 = value_1172
                value_1174 = _Cell(value_1173)
                _stmt_stack[-1].append(value_1174)
                value_1175 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_832, value_1174)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1176 = local_t2p_l4127_6c655f8061_207
                value_1177 = _Cell(value_1176)
                _stmt_stack[-1].append(value_1177)
                value_1178 = _Cell("document")
                _stmt_stack[-1].append(value_1178)
                value_1179 = _Cell(True)
                _stmt_stack[-1].append(value_1179)
                value_1180 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, value_1178, value_1179)
                value_1181 = value_1180
                value_1182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1181,))
                _stmt_stack[-1].append(value_1182)
                value_1183 = _Cell(value_1182)
                _stmt_stack[-1].append(value_1183)
                value_1184 = "undefined"
                value_1185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1184,))
                _stmt_stack[-1].append(value_1185)
                value_1186 = _Cell(value_1185)
                _stmt_stack[-1].append(value_1186)
                value_1187 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1183, value_1186)
                value_1188 = not (value_1187)
                value_1189 = value_1188
                value_1190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1189,))
                _stmt_stack[-1].append(value_1190)
                value_1191 = _Cell(value_1190)
                _stmt_stack[-1].append(value_1191)
                value_1192 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1191)
                if value_1192:
                    value_1194 = local_t2p_l4103_34a4e98ec9_101
                    value_1195 = _Cell(value_1194)
                    _stmt_stack[-1].append(value_1195)
                    value_1196 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1195)
                    _stmt_stack[-1].append(value_1196)
                    value_1197 = _Cell(value_1196)
                    _stmt_stack[-1].append(value_1197)
                    value_1198 = _Cell("useLayoutEffect")
                    _stmt_stack[-1].append(value_1198)
                    value_1199 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1197, value_1198)
                    _stmt_stack[-1].append(value_1199)
                    value_1193 = value_1199
                else:
                    value_1200 = local_t2p_l4103_34a4e98ec9_101
                    value_1201 = _Cell(value_1200)
                    _stmt_stack[-1].append(value_1201)
                    value_1202 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1201)
                    _stmt_stack[-1].append(value_1202)
                    value_1203 = _Cell(value_1202)
                    _stmt_stack[-1].append(value_1203)
                    value_1204 = _Cell("useEffect")
                    _stmt_stack[-1].append(value_1204)
                    value_1205 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1203, value_1204)
                    _stmt_stack[-1].append(value_1205)
                    value_1193 = value_1205
                value_1206 = _Cell(value_1193)
                _stmt_stack[-1].append(value_1206)
                value_1207 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1177, value_1206)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1208 = local_t2p_l4128_8377bd7df0_211
                value_1209 = _Cell(value_1208)
                _stmt_stack[-1].append(value_1209)
                value_1210 = local_t2p_l4126_930318b9f3_198
                value_1211 = _Cell(value_1210)
                _stmt_stack[-1].append(value_1211)
                value_1212 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1211)
                _stmt_stack[-1].append(value_1212)
                value_1213 = _Cell(value_1212)
                _stmt_stack[-1].append(value_1213)
                value_1214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1209, value_1213)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1215 = local_t2p_l4100_d643e3f5d9_79
                        value_1216 = _Cell(value_1215)
                        _stmt_stack[-1].append(value_1216)
                        value_1217 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1216)
                        _stmt_stack[-1].append(value_1217)
                        local_t2p_l4145_8b0ffa2aab_1217 = value_1217
                        _roots.scopes[-1].append(local_t2p_l4145_8b0ffa2aab_1217)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1219 = "exports"
                        value_1220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1219,))
                        local_t2p_l4146_65b59192b6_1220 = value_1220
                        _roots.scopes[-1].append(local_t2p_l4146_65b59192b6_1220)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1222 = local_t2p_l4128_8377bd7df0_211
                            value_1223 = _Cell(value_1222)
                            _stmt_stack[-1].append(value_1223)
                            value_1224 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1223)
                            _stmt_stack[-1].append(value_1224)
                            local_t2p_l4147_15515b1cc0_1224 = value_1224
                            _roots.scopes[-1].append(local_t2p_l4147_15515b1cc0_1224)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1226 = local_t2p_l4145_8b0ffa2aab_1217
                            value_1227 = _Cell(value_1226)
                            _stmt_stack[-1].append(value_1227)
                            value_1228 = local_t2p_l4146_65b59192b6_1220
                            value_1229 = _Cell(value_1228)
                            _stmt_stack[-1].append(value_1229)
                            value_1230 = local_t2p_l4147_15515b1cc0_1224
                            value_1231 = _Cell(value_1230)
                            _stmt_stack[-1].append(value_1231)
                            value_1232 = _Cell(True)
                            _stmt_stack[-1].append(value_1232)
                            value_1233 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_1227, value_1229, value_1231, value_1232)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1234 = local_t2p_l4147_15515b1cc0_1224
                        value_1235 = value_1234
                    value_1236 = _roots.keep(value_1235)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1237 = local_t2p_l4100_d643e3f5d9_79
                value_1238 = _Cell(value_1237)
                _stmt_stack[-1].append(value_1238)
                value_1239 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1238)
                _stmt_stack[-1].append(value_1239)
                value_1240 = _Cell(value_1239)
                _stmt_stack[-1].append(value_1240)
                value_1241 = _Cell("exports")
                _stmt_stack[-1].append(value_1241)
                value_1242 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1240, value_1241)
                _stmt_stack[-1].append(value_1242)
                _roots.operands[0].append(value_1242)
                return value_1242
            except (_Return, _Thrown) as _stmt_error:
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
                value_1243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_1243)
                return value_1243
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
