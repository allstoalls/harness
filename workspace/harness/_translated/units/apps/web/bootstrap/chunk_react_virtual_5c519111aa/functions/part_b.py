# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_virtual_mjs_t2p_top_1____dba3f616ee = False
def fn_chunk_react_virtual_mjs_t2p_top_1____dba3f616ee(state) -> None:
    "Generated function: fn_chunk_react_virtual_mjs_t2p_top_1____dba3f616ee"
    global _linked_fn_chunk_react_virtual_mjs_t2p_top_1____dba3f616ee, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e4a160effbf3
    if not _linked_fn_chunk_react_virtual_mjs_t2p_top_1____dba3f616ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        _linked_fn_chunk_react_virtual_mjs_t2p_top_1____dba3f616ee = True
    try:
        value_1 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "window", True, True)
        value_2 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_1, "__ModuleLoader__", True)
        local_t2p_l1_135d58562b_2 = value_2
        value_4 = local_t2p_l1_135d58562b_2
        value_5 = "load"
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
        value_7 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_4, value_6, True)
        local_t2p_l2_2f5406a576_7 = value_7
        value_9 = local_t2p_l1_135d58562b_2
        value_10 = local_t2p_l2_2f5406a576_7
        value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_9, value_10, True)
        local_t2p_l3_4724bf89c3_11 = value_11
        value_13 = local_t2p_l3_4724bf89c3_11
        value_14 = local_t2p_l1_135d58562b_2
        value_15 = local_t2p_l2_2f5406a576_7
        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l4_683efe3e44_16 = value_16
        value_18 = local_t2p_l4_683efe3e44_16
        value_19 = "@deepseek-ai/dsh-client-ui-react"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_18, "id", value_20, True)
        value_22 = local_t2p_l4_683efe3e44_16
        value_23 = "client.react-virtual.js"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_22, "chunk", value_24, True)
        value_26 = local_t2p_l4_683efe3e44_16
        value_27 = "./client.rolldown-runtime.js"
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
        value_29 = _Cell(value_28)
        value_30 = "./client.react.js"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = _Cell(value_31)
        value_33 = "./client.react-dom.js"
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
        value_35 = _Cell(value_34)
        value_36 = _Vector([value_29, value_32, value_35], 3)
        local_t2p_l5_b0cb50bf84_36 = _Cell(value_36)
        value_38 = local_t2p_l5_b0cb50bf84_36
        value_39 = value_38
        value_40 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_39, True)
        value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_26, "deps", value_40, True)
        value_42 = local_t2p_l4_683efe3e44_16
        def value_43():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_191____d3bfb94785(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_43()
            return _Function(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_191____d3bfb94785, invoke, clone, state._function_code(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_191____d3bfb94785), (state, ))
        value_44 = value_43()
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "factory", 1.0, "require=>{var module={exports:{}};var exports=module.exports;const require_rolldown_runtime=require(\"./client.rolldown-runtime.js\");let react=require(\"./client.react.js\");react=require_rolldown_runtime.r(react,1);let react_dom=require(\"./client.react-dom.js\");function createLazyMeasurementsView(count,flat,getItemKey){const cache=new Array(count);return new Proxy(cache,{get(target,prop,receiver){if(typeof prop===`string`){const c=prop.charCodeAt(0);if(c>=48&&c<=57){const i=+prop;if(Number.isInteger(i)&&i>=0&&i<count){let v=target[i];if(!v){const s=flat[i*2];v=target[i]={index:i,key:getItemKey(i),start:s,size:flat[i*2+1],end:s+flat[i*2+1],lane:0}}return v}}if(prop===`length`)return count}return Reflect.get(target,prop,receiver)}})}function memo(getDeps,fn,opts){let deps=opts.initialDeps??[];let result;let isInitial=true;function memoizedFunction(){const newDeps=getDeps();if(!(newDeps.length!==deps.length||newDeps.some((dep,index)=>deps[index]!==dep)))return result;deps=newDeps;result=fn(...newDeps);if((opts==null?void 0:opts.onChange)&&!(isInitial&&opts.skipInitialOnChange))opts.onChange(result);isInitial=false;return result}memoizedFunction.updateDeps=newDeps=>{deps=newDeps};return memoizedFunction}function notUndefined(value,msg){if(value===void 0)throw new Error(`Unexpected undefined${msg?`: ${msg}`:``}`);else return value}const approxEqual=(a,b)=>Math.abs(a-b)<1.01;const debounce=(targetWindow,fn,ms)=>{let timeoutId;return Object.assign(function(...args){targetWindow.clearTimeout(timeoutId);timeoutId=targetWindow.setTimeout(()=>fn.apply(this,args),ms)},{cancel:()=>{targetWindow.clearTimeout(timeoutId)}})};let _isIOSResult;const isIOSWebKit=()=>{if(_isIOSResult!==void 0)return _isIOSResult;if(typeof navigator===`undefined`)return _isIOSResult=false;if(/iP(hone|od|ad)/.test(navigator.userAgent))return _isIOSResult=true;const mtp=navigator.maxTouchPoints;return _isIOSResult=navigator.platform===`MacIntel`&&mtp!==void 0&&mtp>0};const _resetIOSDetectionForTests=()=>{_isIOSResult=void 0};const getRect=element=>{const{offsetWidth,offsetHeight}=element;return{width:offsetWidth,height:offsetHeight}};const defaultKeyExtractor=index=>index;const defaultRangeExtractor=range=>{const start=Math.max(range.startIndex-range.overscan,0);const len=Math.min(range.endIndex+range.overscan,range.count-1)-start+1;const arr=new Array(len);for(let i=0;i<len;i++)arr[i]=start+i;return arr};const observeElementRect=(instance,cb)=>{const element=instance.scrollElement;if(!element)return;const targetWindow=instance.targetWindow;if(!targetWindow)return;const handler=rect=>{const{width,height}=rect;cb({width:Math.round(width),height:Math.round(height)})};handler(getRect(element));if(!targetWindow.ResizeObserver)return()=>{};const observer=new targetWindow.ResizeObserver(entries=>{const run=()=>{const entry=entries[0];if(entry==null?void 0:entry.borderBoxSize){const box=entry.borderBoxSize[0];if(box){handler({width:box.inlineSize,height:box.blockSize});return}}handler(getRect(element))};instance.options.useAnimationFrameWithResizeObserver?requestAnimationFrame(run):run()});observer.observe(element,{box:`border-box`});return()=>{observer.unobserve(element)}};const addEventListenerOptions={passive:true};const observeWindowRect=(instance,cb)=>{const element=instance.scrollElement;if(!element)return;const handler=()=>{cb({width:element.innerWidth,height:element.innerHeight})};handler();element.addEventListener(`resize`,handler,addEventListenerOptions);return()=>{element.removeEventListener(`resize`,handler)}};const supportsScrollend=typeof window==`undefined`?true:`onscrollend`in window;const observeOffset=(instance,cb,readOffset)=>{const element=instance.scrollElement;if(!element)return;const targetWindow=instance.targetWindow;if(!targetWindow)return;const registerScrollendEvent=instance.options.useScrollendEvent&&supportsScrollend;let offset=0;const fallback=registerScrollendEvent?null:debounce(targetWindow,()=>cb(offset,false),instance.options.isScrollingResetDelay);const createHandler=isScrolling=>()=>{offset=readOffset(element);fallback?.();cb(offset,isScrolling)};const handler=createHandler(true);const endHandler=createHandler(false);element.addEventListener(`scroll`,handler,addEventListenerOptions);if(registerScrollendEvent)element.addEventListener(`scrollend`,endHandler,addEventListenerOptions);return()=>{element.removeEventListener(`scroll`,handler);if(registerScrollendEvent)element.removeEventListener(`scrollend`,endHandler);fallback?.cancel()}};const observeElementOffset=(instance,cb)=>observeOffset(instance,cb,el=>{const{horizontal,isRtl}=instance.options;return horizontal?el.scrollLeft*(isRtl&&-1||1):el.scrollTop});const observeWindowOffset=(instance,cb)=>observeOffset(instance,cb,win=>instance.options.horizontal?win.scrollX:win.scrollY);const measureElement=(element,entry,instance)=>{if(instance.options.useCachedMeasurements){const index=instance.indexFromElement(element);const key=instance.options.getItemKey(index);return instance.itemSizeCache.get(key)??instance.options.estimateSize(index)}if(entry==null?void 0:entry.borderBoxSize){const box=entry.borderBoxSize[0];if(box)return Math.round(box[instance.options.horizontal?`inlineSize`:`blockSize`])}if(!entry){const index=instance.indexFromElement(element);const key=instance.options.getItemKey(index);const cachedSize=instance.itemSizeCache.get(key);if(cachedSize!==void 0)return cachedSize}return element[instance.options.horizontal?`offsetWidth`:`offsetHeight`]};const scrollWithAdjustments=(offset,{adjustments=0,behavior},instance)=>{var _a,_b;(_b=(_a=instance.scrollElement)==null?void 0:_a.scrollTo)==null||_b.call(_a,{[instance.options.horizontal?`left`:`top`]:offset+adjustments,behavior})};const windowScroll=scrollWithAdjustments;const elementScroll=scrollWithAdjustments;var Virtualizer=class{constructor(opts){this.unsubs=[];this.scrollElement=null;this.targetWindow=null;this.isScrolling=false;this.scrollState=null;this.measurementsCache=[];this._flatMeasurements=null;this.itemSizeCache=new Map;this.itemSizeCacheVersion=0;this.laneAssignments=new Map;this.pendingMin=null;this.prevLanes=void 0;this.lanesChangedFlag=false;this.lanesSettling=false;this.pendingScrollAnchor=null;this.scrollRect=null;this.scrollOffset=null;this.scrollDirection=null;this.scrollAdjustments=0;this._iosDeferredAdjustment=0;this._iosTouching=false;this._iosJustTouchEnded=false;this._iosTouchEndTimerId=null;this._intendedScrollOffset=null;this.elementsCache=new Map;this.now=()=>{var _a,_b,_c;return((_c=(_b=(_a=this.targetWindow)==null?void 0:_a.performance)==null?void 0:_b.now)==null?void 0:_c.call(_b))??Date.now()};this.observer=(()=>{let _ro=null;const get=()=>{if(_ro)return _ro;if(!this.targetWindow||!this.targetWindow.ResizeObserver)return null;return _ro=new this.targetWindow.ResizeObserver(entries=>{entries.forEach(entry=>{const run=()=>{const node=entry.target;const index=this.indexFromElement(node);if(!node.isConnected){this.observer.unobserve(node);for(const[cacheKey,cachedNode]of this.elementsCache)if(cachedNode===node){this.elementsCache.delete(cacheKey);break}return}if(!this.isIndexInRange(index))return;if(this.shouldMeasureDuringScroll(index))this.resizeItem(index,this.options.measureElement(node,entry,this))};this.options.useAnimationFrameWithResizeObserver?requestAnimationFrame(run):run()})})};return{disconnect:()=>{var _a;(_a=get())==null||_a.disconnect();_ro=null},observe:target=>{var _a;return(_a=get())==null?void 0:_a.observe(target,{box:`border-box`})},unobserve:target=>{var _a;return(_a=get())==null?void 0:_a.unobserve(target)}}})();this.range=null;this.setOptions=opts2=>{var _a,_b;const merged={debug:false,initialOffset:0,overscan:1,paddingStart:0,paddingEnd:0,scrollPaddingStart:0,scrollPaddingEnd:0,horizontal:false,getItemKey:defaultKeyExtractor,rangeExtractor:defaultRangeExtractor,onChange:()=>{},measureElement,initialRect:{width:0,height:0},scrollMargin:0,gap:0,indexAttribute:`data-index`,initialMeasurementsCache:[],lanes:1,anchorTo:`start`,followOnAppend:false,scrollEndThreshold:1,isScrollingResetDelay:150,enabled:true,isRtl:false,useScrollendEvent:false,useAnimationFrameWithResizeObserver:false,laneAssignmentMode:`estimate`,useCachedMeasurements:false};for(const key in opts2){const v=opts2[key];if(v!==void 0)merged[key]=v}const prevOptions=this.options;let anchor=null;let followOnAppend=null;let edgeKeysChanged=false;if(prevOptions!==void 0&&prevOptions.enabled&&merged.enabled&&merged.anchorTo===`end`&&this.scrollElement!==null){const prevCount=prevOptions.count;const nextCount=merged.count;const measurements=this.getMeasurements();const prevFirstKey=prevCount>0?((_a=measurements[0])==null?void 0:_a.key)??prevOptions.getItemKey(0):null;const prevLastKey=prevCount>0?((_b=measurements[prevCount-1])==null?void 0:_b.key)??prevOptions.getItemKey(prevCount-1):null;if(nextCount!==prevCount||prevCount>0&&nextCount>0&&(merged.getItemKey(0)!==prevFirstKey||merged.getItemKey(nextCount-1)!==prevLastKey)){edgeKeysChanged=true;const item=prevCount>0?this.getVirtualItemForOffset(this.getScrollOffset())??measurements[0]:null;if(item)anchor=[item.key,this.getScrollOffset()-item.start];const behavior=merged.followOnAppend===true?`auto`:merged.followOnAppend||null;if(behavior&&nextCount>prevCount&&this.isAtEnd(prevOptions.scrollEndThreshold)&&(prevCount===0||merged.getItemKey(nextCount-1)!==prevLastKey))followOnAppend=behavior}}this.options=merged;if(edgeKeysChanged){this.pendingMin=0;this.itemSizeCacheVersion++}let anchorResolved=false;let anchorDelta=0;if(anchor&&this.scrollOffset!==null){const[anchorKey,anchorOffset]=anchor;const newMeasurements=this.getMeasurements();const{count,getItemKey}=this.options;let idx=0;while(idx<count&&getItemKey(idx)!==anchorKey)idx++;if(idx<count){const anchorItem=newMeasurements[idx];if(anchorItem){const newOffset=Math.max(0,anchorItem.start+anchorOffset);if(newOffset!==this.scrollOffset){anchorDelta=newOffset-this.scrollOffset;this.scrollOffset=newOffset;anchorResolved=true}}}}if(anchorResolved||followOnAppend)this.pendingScrollAnchor=[anchorResolved?anchor[0]:null,anchorResolved?anchor[1]:0,followOnAppend,anchorDelta]};this.notify=sync=>{var _a,_b;(_b=(_a=this.options).onChange)==null||_b.call(_a,this,sync)};this.maybeNotify=memo(()=>{this.calculateRange();return[this.isScrolling,this.range?this.range.startIndex:null,this.range?this.range.endIndex:null]},isScrolling=>{this.notify(isScrolling)},{key:false,debug:()=>this.options.debug,initialDeps:[this.isScrolling,this.range?this.range.startIndex:null,this.range?this.range.endIndex:null]});this.cleanup=()=>{this.unsubs.filter(Boolean).forEach(d=>d());this.unsubs=[];this.observer.disconnect();if(this.rafId!=null&&this.targetWindow){this.targetWindow.cancelAnimationFrame(this.rafId);this.rafId=null}this.scrollState=null;this.isScrolling=false;this.scrollDirection=null;this._iosDeferredAdjustment=0;this._iosTouching=false;this._iosJustTouchEnded=false;this.scrollElement=null;this.targetWindow=null};this._didMount=()=>{return()=>{this.cleanup()}};this._willUpdate=()=>{var _a;const scrollElement=this.options.enabled?this.options.getScrollElement():null;if(this.scrollElement!==scrollElement){this.cleanup();if(!scrollElement){this.maybeNotify();return}this.scrollElement=scrollElement;if(this.scrollElement&&`ownerDocument`in this.scrollElement)this.targetWindow=this.scrollElement.ownerDocument.defaultView;else this.targetWindow=((_a=this.scrollElement)==null?void 0:_a.window)??null;this.elementsCache.forEach(cached=>{this.observer.observe(cached)});this.unsubs.push(this.options.observeElementRect(this,rect=>{this.scrollRect=rect;this.maybeNotify()}));this.unsubs.push(this.options.observeElementOffset(this,(offset,isScrolling)=>{if(isScrolling&&this._intendedScrollOffset===null&&offset===this.scrollOffset)return;if(this._intendedScrollOffset!==null&&Math.abs(offset-this._intendedScrollOffset)<1.5)offset=this._intendedScrollOffset;this._intendedScrollOffset=null;this.scrollAdjustments=0;const prevOffset=this.getScrollOffset();this.scrollDirection=isScrolling?prevOffset===offset?this.scrollDirection:prevOffset<offset?`forward`:`backward`:null;this.scrollOffset=offset;this.isScrolling=isScrolling;this._flushIosDeferredIfReady();if(this.scrollState)this.scheduleScrollReconcile();this.maybeNotify()}));if(`addEventListener`in this.scrollElement){const scrollEl=this.scrollElement;const onTouchStart=()=>{this._iosTouching=true;this._iosJustTouchEnded=false;if(this._iosTouchEndTimerId!==null&&this.targetWindow!=null){this.targetWindow.clearTimeout(this._iosTouchEndTimerId);this._iosTouchEndTimerId=null}};const onTouchEnd=()=>{this._iosTouching=false;if(!isIOSWebKit()||this.targetWindow==null)return;this._iosJustTouchEnded=true;this._iosTouchEndTimerId=this.targetWindow.setTimeout(()=>{this._iosJustTouchEnded=false;this._iosTouchEndTimerId=null;this._flushIosDeferredIfReady()},150)};scrollEl.addEventListener(`touchstart`,onTouchStart,addEventListenerOptions);scrollEl.addEventListener(`touchend`,onTouchEnd,addEventListenerOptions);this.unsubs.push(()=>{scrollEl.removeEventListener(`touchstart`,onTouchStart);scrollEl.removeEventListener(`touchend`,onTouchEnd);if(this._iosTouchEndTimerId!==null&&this.targetWindow!=null){this.targetWindow.clearTimeout(this._iosTouchEndTimerId);this._iosTouchEndTimerId=null}})}this._scrollToOffset(this.getScrollOffset(),{adjustments:void 0,behavior:void 0})}const anchor=this.pendingScrollAnchor;this.pendingScrollAnchor=null;if(anchor&&this.scrollElement&&this.options.enabled){const[key,_offset,followOnAppend,anchorDelta]=anchor;if(key!==null&&!followOnAppend)if(isIOSWebKit()&&(this.isScrolling||this._iosTouching||this._iosJustTouchEnded)){if(anchorDelta!==0)this._iosDeferredAdjustment+=anchorDelta}else this._scrollToOffset(this.getScrollOffset(),{adjustments:void 0,behavior:void 0});if(followOnAppend)this.scrollToEnd({behavior:followOnAppend})}};this._flushIosDeferredIfReady=()=>{if(this._iosDeferredAdjustment===0)return;if(this.isScrolling)return;if(this._iosTouching)return;if(this._iosJustTouchEnded)return;const cur=this.getScrollOffset();const max=this.getMaxScrollOffset();if(cur<0||cur>max)return;if(this._iosDeferredAdjustment<0&&cur>=max-1){this._iosDeferredAdjustment=0;return}const delta=this._iosDeferredAdjustment;this._iosDeferredAdjustment=0;this._scrollToOffset(cur,{adjustments:this.scrollAdjustments+=delta,behavior:void 0})};this.rafId=null;this.getSize=()=>{if(!this.options.enabled){this.scrollRect=null;return 0}this.scrollRect=this.scrollRect??this.options.initialRect;return this.scrollRect[this.options.horizontal?`width`:`height`]};this.getScrollOffset=()=>{if(!this.options.enabled){this.scrollOffset=null;return 0}this.scrollOffset=this.scrollOffset??(typeof this.options.initialOffset===`function`?this.options.initialOffset():this.options.initialOffset);return this.scrollOffset};this.getMeasurementOptions=memo(()=>[this.options.count,this.options.paddingStart,this.options.scrollMargin,this.options.getItemKey,this.options.enabled,this.options.lanes,this.options.laneAssignmentMode,this.options.gap],(count,paddingStart,scrollMargin,getItemKey,enabled,lanes,laneAssignmentMode,gap)=>{if(this.prevLanes!==void 0&&this.prevLanes!==lanes)this.lanesChangedFlag=true;this.prevLanes=lanes;this.pendingMin=null;return{count,paddingStart,scrollMargin,getItemKey,enabled,lanes,laneAssignmentMode,gap}},{key:false});this.isIndexInRange=index=>index>=0&&index<this.options.count;this.getMeasurements=memo(()=>[this.getMeasurementOptions(),this.itemSizeCacheVersion],({count,paddingStart,scrollMargin,getItemKey,enabled,lanes,laneAssignmentMode,gap},_itemSizeCacheVersion)=>{const itemSizeCache=this.itemSizeCache;if(!enabled){this.measurementsCache=[];this.itemSizeCache.clear();this.laneAssignments.clear();return[]}if(this.laneAssignments.size>count){for(const index of this.laneAssignments.keys())if(index>=count)this.laneAssignments.delete(index)}if(this.lanesChangedFlag){this.lanesChangedFlag=false;this.lanesSettling=true;this.measurementsCache=[];this.itemSizeCache.clear();this.laneAssignments.clear();this.pendingMin=null}if(this.measurementsCache.length===0&&!this.lanesSettling){this.measurementsCache=this.options.initialMeasurementsCache;this.measurementsCache.forEach(item=>{this.itemSizeCache.set(item.key,item.size)})}const min=this.lanesSettling?0:this.pendingMin??0;this.pendingMin=null;if(this.lanesSettling&&this.measurementsCache.length===count)this.lanesSettling=false;if(lanes===1){const need=count*2;let flat=this._flatMeasurements;if(!flat||flat.length<need){const next=new Float64Array(need);if(flat&&min>0)next.set(flat.subarray(0,min*2));flat=next;this._flatMeasurements=flat}let runningStart;if(min===0)runningStart=paddingStart+scrollMargin;else{const prevIdx=min-1;runningStart=flat[prevIdx*2]+flat[prevIdx*2+1]+gap}for(let i=min;i<count;i++){const key=getItemKey(i);const measuredSize=itemSizeCache.get(key);const size=typeof measuredSize===`number`?measuredSize:this.options.estimateSize(i);flat[i*2]=runningStart;flat[i*2+1]=size;runningStart+=size+gap}const view=createLazyMeasurementsView(count,flat,getItemKey);this.measurementsCache=view;return view}const measurements=this.measurementsCache.slice(0,min);const laneLastIndex=new Array(lanes).fill(void 0);const laneEnds=new Float64Array(lanes);let filledLanes=0;for(let m=0;m<min;m++){const item=measurements[m];if(item){if(laneLastIndex[item.lane]===void 0)filledLanes++;laneLastIndex[item.lane]=m;laneEnds[item.lane]=item.end}}for(let i=min;i<count;i++){const key=getItemKey(i);const cachedLane=this.laneAssignments.get(i);let lane;let start;const shouldCacheLane=laneAssignmentMode===`estimate`||itemSizeCache.has(key);if(cachedLane!==void 0&&this.options.lanes>1){lane=cachedLane;const prevIndex=laneLastIndex[lane];const prevInLane=prevIndex!==void 0?measurements[prevIndex]:void 0;start=prevInLane?prevInLane.end+gap:paddingStart+scrollMargin}else if(filledLanes===lanes){let bestLane=0;let bestEnd=laneEnds[0];let bestIdx=laneLastIndex[0];for(let l=1;l<lanes;l++){const e=laneEnds[l];if(e<bestEnd||e===bestEnd&&laneLastIndex[l]<bestIdx){bestLane=l;bestEnd=e;bestIdx=laneLastIndex[l]}}lane=bestLane;start=bestEnd+gap;if(shouldCacheLane)this.laneAssignments.set(i,lane)}else{lane=i%this.options.lanes;start=paddingStart+scrollMargin;if(shouldCacheLane)this.laneAssignments.set(i,lane)}const measuredSize=itemSizeCache.get(key);const size=typeof measuredSize===`number`?measuredSize:this.options.estimateSize(i);const end=start+size;measurements[i]={index:i,start,size,end,key,lane};if(laneLastIndex[lane]===void 0)filledLanes++;laneLastIndex[lane]=i;laneEnds[lane]=end}this.measurementsCache=measurements;return measurements},{key:false,debug:()=>this.options.debug});this.calculateRange=memo(()=>[this.getMeasurements(),this.getSize(),this.getScrollOffset(),this.options.lanes],(measurements,outerSize,scrollOffset,lanes)=>{if(measurements.length===0||outerSize===0){this.range=null;return null}this.range=calculateRangeImpl(measurements,outerSize,scrollOffset,lanes,lanes===1&&this._flatMeasurements!=null?this._flatMeasurements:null);return this.range},{key:false,debug:()=>this.options.debug});this.getVirtualIndexes=memo(()=>{let startIndex=null;let endIndex=null;const range=this.calculateRange();if(range){startIndex=range.startIndex;endIndex=range.endIndex}this.maybeNotify.updateDeps([this.isScrolling,startIndex,endIndex]);return[this.options.rangeExtractor,this.options.overscan,this.options.count,startIndex,endIndex]},(rangeExtractor,overscan,count,startIndex,endIndex)=>{return startIndex===null||endIndex===null?[]:rangeExtractor({startIndex,endIndex,overscan,count})},{key:false,debug:()=>this.options.debug});this.indexFromElement=node=>{const attributeName=this.options.indexAttribute;const indexStr=node.getAttribute(attributeName);if(!indexStr){console.warn(`Missing attribute name '${attributeName}={index}' on measured element.`);return-1}return parseInt(indexStr,10)};this.shouldMeasureDuringScroll=index=>{var _a;if(!this.scrollState||this.scrollState.behavior!==`smooth`)return true;const scrollIndex=this.scrollState.index??((_a=this.getVirtualItemForOffset(this.scrollState.lastTargetOffset))==null?void 0:_a.index);if(scrollIndex!==void 0&&this.range){const bufferSize=Math.max(this.options.overscan,Math.ceil((this.range.endIndex-this.range.startIndex)/2));const minIndex=Math.max(0,scrollIndex-bufferSize);const maxIndex=Math.min(this.options.count-1,scrollIndex+bufferSize);return index>=minIndex&&index<=maxIndex}return true};this.measureElement=node=>{if(!node){this.elementsCache.forEach((cached,key2)=>{if(!cached.isConnected){this.observer.unobserve(cached);this.elementsCache.delete(key2)}});return}const index=this.indexFromElement(node);if(!this.isIndexInRange(index))return;const key=this.options.getItemKey(index);const prevNode=this.elementsCache.get(key);if(prevNode!==node){if(prevNode)this.observer.unobserve(prevNode);this.observer.observe(node);this.elementsCache.set(key,node)}if((!this.isScrolling||this.scrollState)&&this.shouldMeasureDuringScroll(index))this.resizeItem(index,this.options.measureElement(node,void 0,this))};this.resizeItem=(index,size)=>{var _a,_b;if(!this.isIndexInRange(index))return;let cachedSize;let itemStart;let key;const flat=this._flatMeasurements;if(this.options.lanes===1&&flat!==null){key=this.options.getItemKey(index);itemStart=flat[index*2];cachedSize=flat[index*2+1]}else{const item=this.measurementsCache[index];if(!item)return;key=item.key;itemStart=item.start;cachedSize=item.size}const itemSize=this.itemSizeCache.get(key)??cachedSize;const delta=size-itemSize;if(delta!==0){const wasAtEnd=this.options.anchorTo===`end`&&((_a=this.scrollState)==null?void 0:_a.behavior)!==`smooth`&&this.getVirtualDistanceFromEnd()<=this.options.scrollEndThreshold;const prevTotalSize=wasAtEnd?this.getTotalSize():0;const scrollOffsetWithAdj=this.getScrollOffset()+this.scrollAdjustments;const defaultShouldAdjust=!this.itemSizeCache.has(key)?itemStart<scrollOffsetWithAdj:itemStart+itemSize<=scrollOffsetWithAdj&&this.scrollDirection!==`backward`;const shouldAdjustScroll=((_b=this.scrollState)==null?void 0:_b.behavior)!==`smooth`&&(this.shouldAdjustScrollPositionOnItemSizeChange!==void 0?this.shouldAdjustScrollPositionOnItemSizeChange(this.measurementsCache[index]??{index,key,start:itemStart,size:cachedSize,end:itemStart+cachedSize,lane:0},delta,this):defaultShouldAdjust);if(this.pendingMin===null||index<this.pendingMin)this.pendingMin=index;this.itemSizeCache.set(key,size);this.itemSizeCacheVersion++;let adjustedSync=false;if(wasAtEnd)adjustedSync=this.applyScrollAdjustment(this.getTotalSize()-prevTotalSize);else if(shouldAdjustScroll)adjustedSync=this.applyScrollAdjustment(delta);this.notify(adjustedSync)}};this.getVirtualItems=memo(()=>[this.getVirtualIndexes(),this.getMeasurements()],(indexes,measurements)=>{const virtualItems=[];for(let k=0,len=indexes.length;k<len;k++){const measurement=measurements[indexes[k]];virtualItems.push(measurement)}return virtualItems},{key:false,debug:()=>this.options.debug});this.getVirtualItemForOffset=offset=>{const measurements=this.getMeasurements();if(measurements.length===0)return;const flat=this._flatMeasurements;const useFlat=this.options.lanes===1&&flat!=null;return notUndefined(measurements[findNearestBinarySearch(0,measurements.length-1,useFlat?i=>flat[i*2]:i=>notUndefined(measurements[i]).start,offset)])};this.getMaxScrollOffset=()=>{if(!this.scrollElement)return 0;if(`scrollHeight`in this.scrollElement)return this.options.horizontal?this.scrollElement.scrollWidth-this.scrollElement.clientWidth:this.scrollElement.scrollHeight-this.scrollElement.clientHeight;else{const doc=this.scrollElement.document.documentElement;return this.options.horizontal?doc.scrollWidth-this.scrollElement.innerWidth:doc.scrollHeight-this.scrollElement.innerHeight}};this.getVirtualDistanceFromEnd=()=>{return Math.max(this.getTotalSize()-this.getSize()-this.getScrollOffset(),0)};this.getDistanceFromEnd=()=>{return Math.max(this.getMaxScrollOffset()-this.getScrollOffset(),0)};this.isAtEnd=(threshold=this.options.scrollEndThreshold)=>{return this.getDistanceFromEnd()<=threshold};this.getOffsetForAlignment=(toOffset,align,itemSize=0)=>{if(!this.scrollElement)return 0;const size=this.getSize();const scrollOffset=this.getScrollOffset();if(align===`auto`)align=toOffset>=scrollOffset+size?`end`:`start`;if(align===`center`)toOffset+=(itemSize-size)/2;else if(align===`end`)toOffset-=size;const maxOffset=this.getMaxScrollOffset();return Math.max(Math.min(maxOffset,toOffset),0)};this.getOffsetForIndex=(index,align=`auto`)=>{index=Math.max(0,Math.min(index,this.options.count-1));const size=this.getSize();const scrollOffset=this.getScrollOffset();const item=this.measurementsCache[index];if(!item)return;if(align===`auto`)if(item.end>=scrollOffset+size-this.options.scrollPaddingEnd)align=`end`;else if(item.start<=scrollOffset+this.options.scrollPaddingStart)align=`start`;else return[scrollOffset,align];if(align===`end`&&index===this.options.count-1)return[this.getMaxScrollOffset(),align];const toOffset=align===`end`?item.end+this.options.scrollPaddingEnd:item.start-this.options.scrollPaddingStart;return[this.getOffsetForAlignment(toOffset,align,item.size),align]};this.scrollToOffset=(toOffset,{align=`start`,behavior=`auto`}={})=>{this._iosDeferredAdjustment=0;const offset=this.getOffsetForAlignment(toOffset,align);const now=this.now();this.scrollState={index:null,align,behavior,startedAt:now,lastTargetOffset:offset,stableFrames:0};this._scrollToOffset(offset,{adjustments:void 0,behavior});this.scheduleScrollReconcile()};this.scrollToIndex=(index,{align:initialAlign=`auto`,behavior=`auto`}={})=>{this._iosDeferredAdjustment=0;index=Math.max(0,Math.min(index,this.options.count-1));const offsetInfo=this.getOffsetForIndex(index,initialAlign);if(!offsetInfo)return;const[offset,align]=offsetInfo;const now=this.now();this.scrollState={index,align,behavior,startedAt:now,lastTargetOffset:offset,stableFrames:0};this._scrollToOffset(offset,{adjustments:void 0,behavior});this.scheduleScrollReconcile()};this.scrollBy=(delta,{behavior=`auto`}={})=>{const offset=this.getScrollOffset()+delta;const now=this.now();this.scrollState={index:null,align:`start`,behavior,startedAt:now,lastTargetOffset:offset,stableFrames:0};this._scrollToOffset(offset,{adjustments:void 0,behavior});this.scheduleScrollReconcile()};this.scrollToEnd=({behavior=`auto`}={})=>{if(this.options.count>0){this.scrollToIndex(this.options.count-1,{align:`end`,behavior});return}this.scrollToOffset(Math.max(this.getTotalSize()-this.getSize(),0),{behavior})};this.getTotalSize=()=>{var _a;const measurements=this.getMeasurements();let end;if(measurements.length===0)end=this.options.paddingStart;else if(this.options.lanes===1){const lastIdx=measurements.length-1;const flat=this._flatMeasurements;if(flat!=null)end=flat[lastIdx*2]+flat[lastIdx*2+1];else end=((_a=measurements[lastIdx])==null?void 0:_a.end)??0}else{const endByLane=Array(this.options.lanes).fill(null);let endIndex=measurements.length-1;while(endIndex>=0&&endByLane.some(val=>val===null)){const item=measurements[endIndex];if(endByLane[item.lane]===null)endByLane[item.lane]=item.end;endIndex--}end=Math.max(...endByLane.filter(val=>val!==null))}return Math.max(end-this.options.scrollMargin+this.options.paddingEnd,0)};this.takeSnapshot=()=>{const snapshot=[];if(this.itemSizeCache.size===0)return snapshot;const m=this.getMeasurements();for(const item of m)if(item&&this.itemSizeCache.has(item.key))snapshot.push({index:item.index,key:item.key,start:item.start,size:item.size,end:item.end,lane:item.lane});return snapshot};this._scrollToOffset=(offset,{adjustments,behavior})=>{this._intendedScrollOffset=offset+(adjustments??0);this.options.scrollToFn(offset,{behavior,adjustments},this)};this.measure=()=>{this.pendingMin=null;this.itemSizeCache.clear();this.laneAssignments.clear();this.itemSizeCacheVersion++;this.notify(false)};this.setOptions(opts)}applyScrollAdjustment(delta,behavior){if(delta===0)return false;if(isIOSWebKit()&&(this.isScrolling||this._iosTouching||this._iosJustTouchEnded)){this._iosDeferredAdjustment+=delta;return false}else{this._scrollToOffset(this.getScrollOffset(),{adjustments:this.scrollAdjustments+=delta,behavior});if(this.scrollOffset!==null){this.scrollOffset+=this.scrollAdjustments;if(this.scrollOffset<0)this.scrollOffset=0;this.scrollAdjustments=0}return true}}scheduleScrollReconcile(){if(!this.targetWindow){this.scrollState=null;return}if(this.rafId!=null)return;this.rafId=this.targetWindow.requestAnimationFrame(()=>{this.rafId=null;this.reconcileScroll()})}reconcileScroll(){if(!this.scrollState)return;if(!this.scrollElement)return;if(this.now()-this.scrollState.startedAt>5e3){this.scrollState=null;return}const offsetInfo=this.scrollState.index!=null?this.getOffsetForIndex(this.scrollState.index,this.scrollState.align):void 0;const targetOffset=offsetInfo?offsetInfo[0]:this.scrollState.lastTargetOffset;const STABLE_FRAMES=1;const targetChanged=targetOffset!==this.scrollState.lastTargetOffset;if(!targetChanged&&approxEqual(targetOffset,this.getScrollOffset())){this.scrollState.stableFrames++;if(this.scrollState.stableFrames>=STABLE_FRAMES){if(this.getScrollOffset()!==targetOffset)this._scrollToOffset(targetOffset,{adjustments:void 0,behavior:`auto`});this.scrollState=null;return}}else{this.scrollState.stableFrames=0;if(targetChanged){const viewport=this.getSize()||600;const distance=Math.abs(targetOffset-this.getScrollOffset());const keepSmooth=this.scrollState.behavior===`smooth`&&distance>viewport;this.scrollState.lastTargetOffset=targetOffset;if(!keepSmooth)this.scrollState.behavior=`auto`;this._scrollToOffset(targetOffset,{adjustments:void 0,behavior:keepSmooth?`smooth`:`auto`})}}this.scheduleScrollReconcile()}};const findNearestBinarySearch=(low,high,getCurrentValue,value)=>{while(low<=high){const middle=(low+high)/2|0;const currentValue=getCurrentValue(middle);if(currentValue<value)low=middle+1;else if(currentValue>value)high=middle-1;else return middle}if(low>0)return low-1;else return 0};function findNearestBinarySearchFlat(flat,high,value){let low=0;while(low<=high){const middle=(low+high)/2|0;const currentValue=flat[middle*2];if(currentValue<value)low=middle+1;else if(currentValue>value)high=middle-1;else return middle}return low>0?low-1:0}function calculateRangeImpl(measurements,outerSize,scrollOffset,lanes,flat){const lastIndex=measurements.length-1;if(measurements.length<=lanes)return{startIndex:0,endIndex:lastIndex};if(lanes===1&&flat!==null){const startIndex2=findNearestBinarySearchFlat(flat,lastIndex,scrollOffset);let endIndex2=startIndex2;const limit=scrollOffset+outerSize;while(endIndex2<lastIndex&&flat[endIndex2*2]+flat[endIndex2*2+1]<limit)endIndex2++;return{startIndex:startIndex2,endIndex:endIndex2}}const getStart=index=>measurements[index].start;let startIndex=findNearestBinarySearch(0,lastIndex,getStart,scrollOffset);let endIndex=startIndex;if(lanes===1)while(endIndex<lastIndex&&measurements[endIndex].end<scrollOffset+outerSize)endIndex++;else if(lanes>1){const endPerLane=Array(lanes).fill(0);while(endIndex<lastIndex&&endPerLane.some(pos=>pos<scrollOffset+outerSize)){const item=measurements[endIndex];endPerLane[item.lane]=item.end;endIndex++}const startPerLane=Array(lanes).fill(scrollOffset+outerSize);while(startIndex>=0&&startPerLane.some(pos=>pos>=scrollOffset)){const item=measurements[startIndex];startPerLane[item.lane]=item.start;startIndex--}startIndex=Math.max(0,startIndex-startIndex%lanes);endIndex=Math.min(lastIndex,endIndex+(lanes-1-endIndex%lanes))}return{startIndex,endIndex}}var esm_exports=require_rolldown_runtime.n({Virtualizer:()=>Virtualizer,_resetIOSDetectionForTests:()=>_resetIOSDetectionForTests,approxEqual:()=>approxEqual,debounce:()=>debounce,defaultKeyExtractor:()=>defaultKeyExtractor,defaultRangeExtractor:()=>defaultRangeExtractor,elementScroll:()=>elementScroll,measureElement:()=>measureElement,memo:()=>memo,notUndefined:()=>notUndefined,observeElementOffset:()=>observeElementOffset,observeElementRect:()=>observeElementRect,observeWindowOffset:()=>observeWindowOffset,observeWindowRect:()=>observeWindowRect,useVirtualizer:()=>useVirtualizer,useWindowVirtualizer:()=>useWindowVirtualizer,windowScroll:()=>windowScroll});const useIsomorphicLayoutEffect=typeof document!==`undefined`?react.useLayoutEffect:react.useEffect;function useVirtualizerBase({useFlushSync=true,directDomUpdates=false,directDomUpdatesMode=`transform`,...options}){const rerender=react.useReducer(x=>x+1,0)[1];const directRef=react.useRef({enabled:directDomUpdates,mode:directDomUpdatesMode,container:null,lastSize:null,lastPositions:new WeakMap,prevRange:null});directRef.current.enabled=directDomUpdates;directRef.current.mode=directDomUpdatesMode;const applyContainerSize=instance2=>{const state=directRef.current;if(!state.enabled||!state.container)return;const totalSize=instance2.getTotalSize();if(totalSize!==state.lastSize){state.lastSize=totalSize;const sizeAxis=instance2.options.horizontal?`width`:`height`;state.container.style[sizeAxis]=`${totalSize}px`}};const applyDirectStyles=instance2=>{const state=directRef.current;if(!state.enabled||!state.container)return;applyContainerSize(instance2);const horizontal=!!instance2.options.horizontal;const useTransform=state.mode===`transform`;const posAxis=horizontal?`left`:`top`;const scrollMargin=instance2.options.scrollMargin;const items=instance2.getVirtualItems();for(const item of items){const next=item.start-scrollMargin;const el=instance2.elementsCache.get(item.key);if(!el)continue;if(state.lastPositions.get(el)===next)continue;state.lastPositions.set(el,next);if(useTransform)el.style.transform=horizontal?`translate3d(${next}px, 0, 0)`:`translate3d(0, ${next}px, 0)`;else el.style[posAxis]=`${next}px`}};const resolvedOptions={...options,onChange:(instance2,sync)=>{var _a;const state=directRef.current;let shouldRerender=true;if(state.enabled){applyDirectStyles(instance2);const range=instance2.range;const prev=state.prevRange;shouldRerender=!prev||prev.isScrolling!==instance2.isScrolling||prev.startIndex!==(range==null?void 0:range.startIndex)||prev.endIndex!==(range==null?void 0:range.endIndex);if(shouldRerender)state.prevRange=range?{startIndex:range.startIndex,endIndex:range.endIndex,isScrolling:instance2.isScrolling}:null}if(shouldRerender)if(useFlushSync&&sync)(0,react_dom.flushSync)(rerender);else rerender();(_a=options.onChange)==null||_a.call(options,instance2,sync)}};const[instance]=react.useState(()=>{const v=new Virtualizer(resolvedOptions);return Object.assign(v,{containerRef:node=>{const state=directRef.current;state.container=node;state.lastSize=null;if(node&&state.enabled){const total=v.getTotalSize();state.lastSize=total;const axis=v.options.horizontal?`width`:`height`;node.style[axis]=`${total}px`}}})});instance.setOptions(resolvedOptions);useIsomorphicLayoutEffect(()=>{return instance._didMount()},[]);useIsomorphicLayoutEffect(()=>{applyContainerSize(instance);return instance._willUpdate()});useIsomorphicLayoutEffect(()=>{applyDirectStyles(instance)});return instance}function useVirtualizer(options){return useVirtualizerBase({observeElementRect,observeElementOffset,scrollToFn:elementScroll,...options})}function useWindowVirtualizer(options){return useVirtualizerBase({getScrollElement:()=>typeof document!==`undefined`?window:null,observeElementRect:observeWindowRect,observeElementOffset:observeWindowOffset,scrollToFn:windowScroll,initialOffset:()=>typeof document!==`undefined`?window.scrollY:0,...options})}var react_virtual_default=esm_exports;module.exports=react_virtual_default;return module.exports}", False, True, value_44, True)
        value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_42, "factory", value_45, True)
        value_47 = local_t2p_l4_683efe3e44_16
        value_48 = value_47
        value_49 = _Cell(value_48)
        value_50 = _Vector([value_49], 1)
        local_t2p_l6_67104717c4_50 = _Cell(value_50)
        value_52 = local_t2p_l6_67104717c4_50
        value_53 = value_52
        value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_13, value_14, value_15, value_53, True)
        value_55 = value_54
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_563____91b09a7395 = False
def fn_chunk_react_virtual_mjs_t2p_fn_563____91b09a7395(state, local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l15_c11a0aeb31_3, local_t2p_l16_0ee134e0ea_4, local_t2p_l17_abcbcd630c_5, local_t2p_l18_8601e4b9fd_6, local_t2p_l19_4c1a73dcb3_7, local_t2p_l20_414de710bd_8, local_t2p_l21_5df930dc86_9, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_563____91b09a7395"
    if not _by_value:
        local_t2p_l12_ce5cecb714_0 = local_t2p_l12_ce5cecb714_0._value if not local_t2p_l12_ce5cecb714_0._state else local_t2p_l12_ce5cecb714_0.get()
        local_t2p_l13_7c5e0b83ce_1 = local_t2p_l13_7c5e0b83ce_1._value if not local_t2p_l13_7c5e0b83ce_1._state else local_t2p_l13_7c5e0b83ce_1.get()
        local_t2p_l14_1e0578a88a_2 = local_t2p_l14_1e0578a88a_2._value if not local_t2p_l14_1e0578a88a_2._state else local_t2p_l14_1e0578a88a_2.get()
        local_t2p_l19_4c1a73dcb3_7 = local_t2p_l19_4c1a73dcb3_7._value if not local_t2p_l19_4c1a73dcb3_7._state else local_t2p_l19_4c1a73dcb3_7.get()
        local_t2p_l20_414de710bd_8 = local_t2p_l20_414de710bd_8._value if not local_t2p_l20_414de710bd_8._state else local_t2p_l20_414de710bd_8.get()
        local_t2p_l21_5df930dc86_9 = local_t2p_l21_5df930dc86_9._value if not local_t2p_l21_5df930dc86_9._state else local_t2p_l21_5df930dc86_9.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_563____91b09a7395, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_563____91b09a7395:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_563____91b09a7395 = True
    try:
        value_11 = local_t2p_l20_414de710bd_8
        value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = "string"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_14, value_16, True)
        value_18 = value_17
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_19, True)
        if value_20:
            value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "c", False, True)
            local_t2p_l22_ac72df1520_21 = value_21
            value_23 = local_t2p_l22_ac72df1520_21
            value_24 = local_t2p_l20_414de710bd_8
            local_t2p_l23_70c7383ef8_24 = value_24
            value_26 = local_t2p_l23_70c7383ef8_24
            value_27 = "charCodeAt"
            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
            value_29 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_26, value_28, True)
            local_t2p_l24_80c640f929_29 = value_29
            value_31 = local_t2p_l23_70c7383ef8_24
            value_32 = local_t2p_l24_80c640f929_29
            value_33 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_31, value_32, True)
            local_t2p_l25_e68f9c066f_33 = value_33
            value_35 = local_t2p_l25_e68f9c066f_33
            value_36 = local_t2p_l23_70c7383ef8_24
            value_37 = local_t2p_l24_80c640f929_29
            value_38 = 0.0
            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_38,))
            value_40 = _Cell(value_39)
            value_41 = _Vector([value_40], 1)
            local_t2p_l26_3953cfda15_41 = _Cell(value_41)
            value_43 = local_t2p_l26_3953cfda15_41
            value_44 = value_43
            value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_35, value_36, value_37, value_44, True)
            value_46 = value_45
            value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_23, value_46, True)
            value_48 = local_t2p_l22_ac72df1520_21
            value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
            value_50 = 48.0
            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_50,))
            value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_49, value_51, "Ge", True)
            value_53 = value_52
            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
            local_t2p_l27_bbe1d21ecf_54 = value_54
            value_56 = local_t2p_l27_bbe1d21ecf_54
            value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_56, True)
            if value_57:
                value_59 = local_t2p_l22_ac72df1520_21
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59, True)
                value_61 = 57.0
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_61,))
                value_63 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_60, value_62, "Le", True)
                value_64 = value_63
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_64,))
                value_58 = value_65
            else:
                value_66 = local_t2p_l27_bbe1d21ecf_54
                value_58 = value_66
            value_67 = value_58
            value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_67, True)
            if value_68:
                value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "i", False, True)
                local_t2p_l28_fa5f01525c_69 = value_69
                value_71 = local_t2p_l28_fa5f01525c_69
                value_72 = local_t2p_l20_414de710bd_8
                value_73 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsToNumber_368104____a5f74b5277(state, value_72, True)
                value_74 = value_73
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_74,))
                value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_71, value_75, True)
                value_77 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Number", True, True)
                local_t2p_l29_4c5d1997b2_77 = value_77
                value_79 = local_t2p_l29_4c5d1997b2_77
                value_80 = "isInteger"
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                value_82 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_79, value_81, True)
                local_t2p_l30_f4b3324412_82 = value_82
                value_84 = local_t2p_l29_4c5d1997b2_77
                value_85 = local_t2p_l30_f4b3324412_82
                value_86 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_84, value_85, True)
                local_t2p_l31_c45a39a612_86 = value_86
                value_88 = local_t2p_l31_c45a39a612_86
                value_89 = local_t2p_l29_4c5d1997b2_77
                value_90 = local_t2p_l30_f4b3324412_82
                value_91 = local_t2p_l28_fa5f01525c_69
                value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91, True)
                value_93 = _Cell(value_92)
                value_94 = _Vector([value_93], 1)
                local_t2p_l32_adacdc6612_94 = _Cell(value_94)
                value_96 = local_t2p_l32_adacdc6612_94
                value_97 = value_96
                value_98 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_88, value_89, value_90, value_97, True)
                value_99 = value_98
                local_t2p_l33_2273933e52_99 = _Cell(value_99)
                while True:
                    value_101 = True
                    if not value_101:
                        break
                    try:
                        value_102 = local_t2p_l33_2273933e52_99._value if not local_t2p_l33_2273933e52_99._state else local_t2p_l33_2273933e52_99.get()
                        value_103 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_102, True)
                        if value_103:
                            def value_104():
                                nonlocal local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l19_4c1a73dcb3_7, local_t2p_l20_414de710bd_8, local_t2p_l21_5df930dc86_9
                                value_105 = local_t2p_l28_fa5f01525c_69
                                value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105, True)
                                value_107 = 0.0
                                value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_107,))
                                value_109 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_106, value_108, "Ge", True)
                                value_110 = value_109
                                value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_110,))
                                local_t2p_l33_2273933e52_99._value = value_111
                                local_t2p_l33_2273933e52_99._state = 0
                            value_104()
                        else:
                            def value_112():
                                nonlocal local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l19_4c1a73dcb3_7, local_t2p_l20_414de710bd_8, local_t2p_l21_5df930dc86_9
                                raise _Break()
                            value_112()
                        value_113 = local_t2p_l33_2273933e52_99._value if not local_t2p_l33_2273933e52_99._state else local_t2p_l33_2273933e52_99.get()
                        value_114 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_113, True)
                        if value_114:
                            def value_115():
                                nonlocal local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l19_4c1a73dcb3_7, local_t2p_l20_414de710bd_8, local_t2p_l21_5df930dc86_9
                                value_116 = local_t2p_l28_fa5f01525c_69
                                value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116, True)
                                value_118 = local_t2p_l12_ce5cecb714_0
                                value_119 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_117, value_118, "Lt", True)
                                value_120 = value_119
                                value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_120,))
                                local_t2p_l33_2273933e52_99._value = value_121
                                local_t2p_l33_2273933e52_99._state = 0
                            value_115()
                        else:
                            def value_122():
                                nonlocal local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l19_4c1a73dcb3_7, local_t2p_l20_414de710bd_8, local_t2p_l21_5df930dc86_9
                                raise _Break()
                            value_122()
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
                value_123 = local_t2p_l33_2273933e52_99._value if not local_t2p_l33_2273933e52_99._state else local_t2p_l33_2273933e52_99.get()
                value_124 = value_123
                value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_124, True)
                if value_125:
                    value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "v", True, True)
                    local_t2p_l34_ff37ecc8ca_126 = value_126
                    value_128 = local_t2p_l34_ff37ecc8ca_126
                    value_129 = local_t2p_l19_4c1a73dcb3_7
                    value_130 = local_t2p_l28_fa5f01525c_69
                    value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130, True)
                    value_132 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_129, value_131, True)
                    value_133 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_128, value_132, True)
                    value_134 = local_t2p_l34_ff37ecc8ca_126
                    value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134, True)
                    value_136 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_135, True)
                    value_137 = not (value_136)
                    value_138 = value_137
                    value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_138,))
                    value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_139, True)
                    if value_140:
                        value_141 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "s", False, True)
                        local_t2p_l35_b2aa569bbd_141 = value_141
                        value_143 = local_t2p_l35_b2aa569bbd_141
                        value_144 = local_t2p_l13_7c5e0b83ce_1
                        value_145 = local_t2p_l28_fa5f01525c_69
                        value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_145, True)
                        value_147 = 2.0
                        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_147,))
                        value_149 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_146, value_148, True)
                        value_150 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_144, value_149, True)
                        value_151 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_143, value_150, True)
                        def value_152():
                            nonlocal local_t2p_l12_ce5cecb714_0, local_t2p_l13_7c5e0b83ce_1, local_t2p_l14_1e0578a88a_2, local_t2p_l19_4c1a73dcb3_7, local_t2p_l20_414de710bd_8, local_t2p_l21_5df930dc86_9
                            value_153 = local_t2p_l19_4c1a73dcb3_7
                            local_t2p_l36_817f2a98e4_153 = value_153
                            value_155 = local_t2p_l28_fa5f01525c_69
                            value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155, True)
                            local_t2p_l37_91a9f6584d_156 = value_156
                            value_158 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                            local_t2p_l38_1ba6fabe56_158 = value_158
                            value_160 = local_t2p_l38_1ba6fabe56_158
                            value_161 = local_t2p_l28_fa5f01525c_69
                            value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_161, True)
                            value_163 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_160, "index", value_162, True)
                            value_164 = local_t2p_l38_1ba6fabe56_158
                            value_165 = local_t2p_l14_1e0578a88a_2
                            value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_167 = local_t2p_l28_fa5f01525c_69
                            value_168 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_167, True)
                            value_169 = _Cell(value_168)
                            value_170 = _Vector([value_169], 1)
                            local_t2p_l39_f5e4bdac94_170 = _Cell(value_170)
                            value_172 = local_t2p_l39_f5e4bdac94_170
                            value_173 = value_172
                            value_174 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_165, value_166, value_173, "getItemKey", True, True)
                            value_175 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_164, "key", value_174, True)
                            value_176 = local_t2p_l38_1ba6fabe56_158
                            value_177 = local_t2p_l35_b2aa569bbd_141
                            value_178 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_177, True)
                            value_179 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_176, "start", value_178, True)
                            value_180 = local_t2p_l38_1ba6fabe56_158
                            value_181 = local_t2p_l13_7c5e0b83ce_1
                            value_182 = local_t2p_l28_fa5f01525c_69
                            value_183 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_182, True)
                            value_184 = 2.0
                            value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_184,))
                            value_186 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_183, value_185, True)
                            value_187 = 1.0
                            value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_187,))
                            value_189 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_186, value_188, True)
                            value_190 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_181, value_189, True)
                            value_191 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_180, "size", value_190, True)
                            value_192 = local_t2p_l38_1ba6fabe56_158
                            value_193 = local_t2p_l35_b2aa569bbd_141
                            value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193, True)
                            value_195 = local_t2p_l13_7c5e0b83ce_1
                            value_196 = local_t2p_l28_fa5f01525c_69
                            value_197 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_196, True)
                            value_198 = 2.0
                            value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_198,))
                            value_200 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_197, value_199, True)
                            value_201 = 1.0
                            value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_201,))
                            value_203 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_200, value_202, True)
                            value_204 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_195, value_203, True)
                            value_205 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_194, value_204, True)
                            value_206 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_192, "end", value_205, True)
                            value_207 = local_t2p_l38_1ba6fabe56_158
                            value_208 = 0.0
                            value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_208,))
                            value_210 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_207, "lane", value_209, True)
                            value_211 = local_t2p_l38_1ba6fabe56_158
                            value_212 = value_211
                            local_t2p_l40_8779ef86a9_212 = value_212
                            value_214 = local_t2p_l36_817f2a98e4_153
                            value_215 = local_t2p_l37_91a9f6584d_156
                            value_216 = local_t2p_l40_8779ef86a9_212
                            value_217 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_214, value_215, value_216, True, True)
                            value_218 = local_t2p_l40_8779ef86a9_212
                            value_219 = value_218
                            value_220 = value_219
                            local_t2p_l41_2e65edf862_220 = value_220
                            value_222 = local_t2p_l34_ff37ecc8ca_126
                            value_223 = local_t2p_l41_2e65edf862_220
                            value_224 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_222, value_223, True)
                            value_225 = local_t2p_l41_2e65edf862_220
                            value_226 = value_225
                            value_227 = value_226
                            return value_227
                        value_228 = value_152()
                    else:
                        pass
                    value_229 = local_t2p_l34_ff37ecc8ca_126
                    value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_229, True)
                    return value_230
                else:
                    pass
            else:
                pass
            value_231 = local_t2p_l20_414de710bd_8
            value_232 = "length"
            value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_232,))
            value_234 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_231, value_233, True)
            value_235 = value_234
            value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_235,))
            value_237 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_236, True)
            if value_237:
                value_238 = local_t2p_l12_ce5cecb714_0
                return value_238
            else:
                pass
        else:
            pass
        value_239 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l42_cf6373f4d7_239 = value_239
        value_241 = local_t2p_l42_cf6373f4d7_239
        value_242 = "get"
        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_242,))
        value_244 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_241, value_243, True)
        local_t2p_l43_afdf41e8b9_244 = value_244
        value_246 = local_t2p_l42_cf6373f4d7_239
        value_247 = local_t2p_l43_afdf41e8b9_244
        value_248 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_246, value_247, True)
        local_t2p_l44_98e87f3811_248 = value_248
        value_250 = local_t2p_l44_98e87f3811_248
        value_251 = local_t2p_l42_cf6373f4d7_239
        value_252 = local_t2p_l43_afdf41e8b9_244
        value_253 = local_t2p_l19_4c1a73dcb3_7
        value_254 = _Cell(value_253)
        value_255 = local_t2p_l20_414de710bd_8
        value_256 = _Cell(value_255)
        value_257 = local_t2p_l21_5df930dc86_9
        value_258 = _Cell(value_257)
        value_259 = _Vector([value_254, value_256, value_258], 3)
        local_t2p_l45_43479e4ff3_259 = _Cell(value_259)
        value_261 = local_t2p_l45_43479e4ff3_259
        value_262 = value_261
        value_263 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_250, value_251, value_252, value_262, True)
        value_264 = value_263
        return value_264
        value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_265
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_1408____4768b4c91a = False
def fn_chunk_react_virtual_mjs_t2p_call_1408____4768b4c91a(state, local_t2p_l154_d6377fcd0c_0, local_t2p_l155_a896252f35_1, local_t2p_l156_cfe87aebb9_2, local_t2p_l157_50fb04dc1b_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_1408____4768b4c91a"
    if not _by_value:
        local_t2p_l154_d6377fcd0c_0 = local_t2p_l154_d6377fcd0c_0._value if not local_t2p_l154_d6377fcd0c_0._state else local_t2p_l154_d6377fcd0c_0.get()
        local_t2p_l155_a896252f35_1 = local_t2p_l155_a896252f35_1._value if not local_t2p_l155_a896252f35_1._state else local_t2p_l155_a896252f35_1.get()
        local_t2p_l156_cfe87aebb9_2 = local_t2p_l156_cfe87aebb9_2._value if not local_t2p_l156_cfe87aebb9_2._state else local_t2p_l156_cfe87aebb9_2.get()
        local_t2p_l157_50fb04dc1b_3 = local_t2p_l157_50fb04dc1b_3._value if not local_t2p_l157_50fb04dc1b_3._state else local_t2p_l157_50fb04dc1b_3.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_1408____4768b4c91a, unit_51fda80c043a, unit_e68ed830658d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_1408____4768b4c91a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_1408____4768b4c91a = True
    try:
        value_5 = local_t2p_l157_50fb04dc1b_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l154_d6377fcd0c_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l155_a896252f35_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l156_cfe87aebb9_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l157_50fb04dc1b_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l157_50fb04dc1b_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_fn_1408____426a4e3283(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_2981____ece9762c8e = False
def fn_chunk_react_virtual_mjs_t2p_fn_2981____ece9762c8e(state, local_t2p_l832_11000a4a39_0, local_t2p_l833_1647a4a6e9_1, local_t2p_l834_20f6b72b5c_2, local_t2p_l835_11a38ffe53_3, local_t2p_l836_70b0063153_4, local_t2p_l837_b176fe1916_5, local_t2p_l838_d87e7a1018_6, local_t2p_l839_a396722b54_7, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_2981____ece9762c8e"
    if not _by_value:
        local_t2p_l832_11000a4a39_0 = local_t2p_l832_11000a4a39_0._value if not local_t2p_l832_11000a4a39_0._state else local_t2p_l832_11000a4a39_0.get()
        local_t2p_l833_1647a4a6e9_1 = local_t2p_l833_1647a4a6e9_1._value if not local_t2p_l833_1647a4a6e9_1._state else local_t2p_l833_1647a4a6e9_1.get()
        local_t2p_l834_20f6b72b5c_2 = local_t2p_l834_20f6b72b5c_2._value if not local_t2p_l834_20f6b72b5c_2._state else local_t2p_l834_20f6b72b5c_2.get()
        local_t2p_l835_11a38ffe53_3 = local_t2p_l835_11a38ffe53_3._value if not local_t2p_l835_11a38ffe53_3._state else local_t2p_l835_11a38ffe53_3.get()
        local_t2p_l839_a396722b54_7 = local_t2p_l839_a396722b54_7._value if not local_t2p_l839_a396722b54_7._state else local_t2p_l839_a396722b54_7.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_2981____ece9762c8e, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b7330de0a65b, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_2981____ece9762c8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_2981____ece9762c8e = True
    try:
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "run", False, True)
        local_t2p_l840_306f836722_9 = value_9
        value_11 = local_t2p_l840_306f836722_9
        value_12 = local_t2p_l832_11000a4a39_0
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l834_20f6b72b5c_2
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l835_11a38ffe53_3
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l839_a396722b54_7
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_3001____da6a4043d9(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _Cell(value_21)
                value_23 = capture1._value if not capture1._state else capture1.get()
                value_24 = _Cell(value_23)
                value_25 = capture2._value if not capture2._state else capture2.get()
                value_26 = _Cell(value_25)
                value_27 = capture3._value if not capture3._state else capture3.get()
                value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                value_29 = _Cell(value_28)
                return value_20(value_22, value_24, value_26, value_29)
            return _Function(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_3001____da6a4043d9, invoke, clone, state._function_code(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_3001____da6a4043d9), (state, capture0, capture1, capture2, capture3,))
        value_30 = value_20(value_13, value_15, value_17, value_19)
        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "run", 0.0, "()=>{const entry=entries[0];if(entry==null?void 0:entry.borderBoxSize){const box=entry.borderBoxSize[0];if(box){handler({width:box.inlineSize,height:box.blockSize});return}}handler(getRect(element))}", False, True, value_30, True)
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_31, True)
        value_33 = local_t2p_l833_1647a4a6e9_1
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "options", True)
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "useAnimationFrameWithResizeObserver", True)
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
        if value_36:
            value_38 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "requestAnimationFrame", True, True)
            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_40 = local_t2p_l840_306f836722_9
            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40, True)
            value_42 = _Cell(value_41)
            value_43 = _Vector([value_42], 1)
            local_t2p_l841_64d3f155f0_43 = _Cell(value_43)
            value_45 = local_t2p_l841_64d3f155f0_43
            value_46 = value_45
            value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_38, value_39, value_46, "requestAnimationFrame", True, True)
            value_37 = value_47
        else:
            value_48 = local_t2p_l840_306f836722_9
            value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_51 = _Vector([], 0)
            local_t2p_l842_6642327029_51 = _Cell(value_51)
            value_53 = local_t2p_l842_6642327029_51
            value_54 = value_53
            value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_49, value_50, value_54, "run", True, True)
            value_37 = value_55
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_56
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_3340____a745355e70 = False
def fn_chunk_react_virtual_mjs_t2p_call_3340____a745355e70(state, local_t2p_l860_be2c5d7a16_0, local_t2p_l861_4b34706d3a_1, local_t2p_l862_a313879781_2, local_t2p_l863_185c50f04b_3, local_t2p_l864_9b48ecaf9c_4, local_t2p_l865_9958778c42_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_3340____a745355e70"
    if not _by_value:
        local_t2p_l860_be2c5d7a16_0 = local_t2p_l860_be2c5d7a16_0._value if not local_t2p_l860_be2c5d7a16_0._state else local_t2p_l860_be2c5d7a16_0.get()
        local_t2p_l861_4b34706d3a_1 = local_t2p_l861_4b34706d3a_1._value if not local_t2p_l861_4b34706d3a_1._state else local_t2p_l861_4b34706d3a_1.get()
        local_t2p_l862_a313879781_2 = local_t2p_l862_a313879781_2._value if not local_t2p_l862_a313879781_2._state else local_t2p_l862_a313879781_2.get()
        local_t2p_l863_185c50f04b_3 = local_t2p_l863_185c50f04b_3._value if not local_t2p_l863_185c50f04b_3._state else local_t2p_l863_185c50f04b_3.get()
        local_t2p_l865_9958778c42_5 = local_t2p_l865_9958778c42_5._value if not local_t2p_l865_9958778c42_5._state else local_t2p_l865_9958778c42_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_3340____a745355e70, unit_e68ed830658d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_3340____a745355e70:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_3340____a745355e70 = True
    try:
        value_7 = local_t2p_l860_be2c5d7a16_0
        value_8 = local_t2p_l861_4b34706d3a_1
        value_9 = local_t2p_l865_9958778c42_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l862_a313879781_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l863_185c50f04b_3
        value_14 = _Cell(value_13)
        value_15 = unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_fn_3340____307783866f(state, value_7, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_7060____daea200cad = False
def fn_chunk_react_virtual_mjs_t2p_fn_7060____daea200cad(state, local_t2p_l1416_b1b9360b0e_0, local_t2p_l1417_99a0287a9e_1, local_t2p_l1418_902e7ed3e9_2, local_t2p_l1419_3bca362783_3, local_t2p_l1420_5cc24457d0_4, local_t2p_l1421_7a7f85c6ff_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_7060____daea200cad"
    if not _by_value:
        local_t2p_l1417_99a0287a9e_1 = local_t2p_l1417_99a0287a9e_1._value if not local_t2p_l1417_99a0287a9e_1._state else local_t2p_l1417_99a0287a9e_1.get()
        local_t2p_l1418_902e7ed3e9_2 = local_t2p_l1418_902e7ed3e9_2._value if not local_t2p_l1418_902e7ed3e9_2._state else local_t2p_l1418_902e7ed3e9_2.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_7060____daea200cad, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_7060____daea200cad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_7060____daea200cad = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "node", False, True)
        local_t2p_l1422_0c1ef68a4a_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "index", False, True)
        local_t2p_l1423_b61c97da51_9 = value_9
        value_11 = local_t2p_l1422_0c1ef68a4a_7
        value_12 = local_t2p_l1418_902e7ed3e9_2
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "target", True)
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_13, True)
        value_15 = local_t2p_l1423_b61c97da51_9
        value_16 = local_t2p_l1417_99a0287a9e_1
        local_t2p_l1424_668479c746_16 = value_16
        value_18 = local_t2p_l1424_668479c746_16
        value_19 = "indexFromElement"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_18, value_20, True)
        local_t2p_l1425_1dcc05f7da_21 = value_21
        value_23 = local_t2p_l1424_668479c746_16
        value_24 = local_t2p_l1425_1dcc05f7da_21
        value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_23, value_24, True)
        local_t2p_l1426_ff7fc8d328_25 = value_25
        value_27 = local_t2p_l1426_ff7fc8d328_25
        value_28 = local_t2p_l1424_668479c746_16
        value_29 = local_t2p_l1425_1dcc05f7da_21
        value_30 = local_t2p_l1422_0c1ef68a4a_7
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30, True)
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l1427_6d872f23b1_33 = _Cell(value_33)
        value_35 = local_t2p_l1427_6d872f23b1_33
        value_36 = value_35
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_28, value_29, value_36, True)
        value_38 = value_37
        value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_38, True)
        value_40 = local_t2p_l1422_0c1ef68a4a_7
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40, True)
        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "isConnected", True)
        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_42, True)
        value_44 = not (value_43)
        value_45 = value_44
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46, True)
        if value_47:
            value_48 = local_t2p_l1417_99a0287a9e_1
            value_49 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_48, "observer", True)
            local_t2p_l1428_22cf8ad1d7_49 = value_49
            value_51 = local_t2p_l1428_22cf8ad1d7_49
            value_52 = "unobserve"
            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
            value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_51, value_53, True)
            local_t2p_l1429_2adeb15a29_54 = value_54
            value_56 = local_t2p_l1428_22cf8ad1d7_49
            value_57 = local_t2p_l1429_2adeb15a29_54
            value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_56, value_57, True)
            local_t2p_l1430_1111e09a5c_58 = value_58
            value_60 = local_t2p_l1430_1111e09a5c_58
            value_61 = local_t2p_l1428_22cf8ad1d7_49
            value_62 = local_t2p_l1429_2adeb15a29_54
            value_63 = local_t2p_l1422_0c1ef68a4a_7
            value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
            value_65 = _Cell(value_64)
            value_66 = _Vector([value_65], 1)
            local_t2p_l1431_9c67c33386_66 = _Cell(value_66)
            value_68 = local_t2p_l1431_9c67c33386_66
            value_69 = value_68
            value_70 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_60, value_61, value_62, value_69, True)
            value_71 = value_70
            value_72 = local_t2p_l1417_99a0287a9e_1
            value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_72, "elementsCache", True)
            value_74 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_73, True)
            local_t2p_l1432_f66f0d12da_74 = value_74
            value_76 = local_t2p_l1432_f66f0d12da_74
            value_77 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_76, 0.0, True)
            local_t2p_l1433_0edc1c16a8_77 = value_77
            value_79 = None
            try:
                try:
                    def value_81():
                        nonlocal local_t2p_l1417_99a0287a9e_1, local_t2p_l1418_902e7ed3e9_2, local_t2p_l1433_0edc1c16a8_77
                        while True:
                            value_82 = local_t2p_l1433_0edc1c16a8_77
                            value_83 = value_82 >= 0.0
                            value_84 = value_83
                            if not value_84:
                                break
                            try:
                                value_85 = local_t2p_l1432_f66f0d12da_74
                                value_86 = local_t2p_l1433_0edc1c16a8_77
                                value_87 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_85, value_86, True)
                                value_88 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_87, True)
                                local_t2p_l1434_1598aff987_88 = value_88
                                local_t2p_l1435_bc94475ec9_89 = _Cell(None, False)
                                value_91 = None
                                try:
                                    try:
                                        value_93 = local_t2p_l1434_1598aff987_88
                                        value_94 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_93, 0.0, True)
                                        local_t2p_l1435_bc94475ec9_89._value = value_94
                                        local_t2p_l1435_bc94475ec9_89._state = 0
                                    except _Thrown as value_92:
                                        if value_92.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l1436_130cf73c22_94 = _Cell(value_92.value)
                                            value_96 = None
                                            try:
                                                try:
                                                    def value_98():
                                                        nonlocal local_t2p_l1417_99a0287a9e_1, local_t2p_l1418_902e7ed3e9_2, local_t2p_l1433_0edc1c16a8_77
                                                        value_99 = None
                                                        try:
                                                            try:
                                                                value_101 = local_t2p_l1434_1598aff987_88
                                                                value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_101, True)
                                                            except _Thrown as value_100:
                                                                if value_100.type_key == "_exception_e18b50ad06c684":
                                                                    local_t2p_l1437_9a268fad33_102 = _Cell(value_100.value)
                                                                else:
                                                                    raise
                                                        except BaseException as value_100:
                                                            value_99 = value_100
                                                        if not isinstance(value_99, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_99):
                                                                    pass
                                                            except BaseException as value_100:
                                                                value_99 = value_100
                                                        if value_99 is not None:
                                                            raise value_99
                                                    value_98()
                                                except _Thrown as value_97:
                                                    if value_97.type_key == "_exception_e18b50ad06c684":
                                                        local_t2p_l1438_abc0c0ef06_103 = _Cell(value_97.value)
                                                    else:
                                                        raise
                                            except BaseException as value_97:
                                                value_96 = value_97
                                            if not isinstance(value_96, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_96):
                                                        pass
                                                except BaseException as value_97:
                                                    value_96 = value_97
                                            if value_96 is not None:
                                                raise value_96
                                            value_105 = local_t2p_l1436_130cf73c22_94._value if not local_t2p_l1436_130cf73c22_94._state else local_t2p_l1436_130cf73c22_94.get()
                                            raise _Thrown("_exception_e18b50ad06c684", value_105, True)
                                        else:
                                            raise
                                except BaseException as value_92:
                                    value_91 = value_92
                                if not isinstance(value_91, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_91):
                                            pass
                                    except BaseException as value_92:
                                        value_91 = value_92
                                if value_91 is not None:
                                    raise value_91
                                value_106 = local_t2p_l1435_bc94475ec9_89._value if not local_t2p_l1435_bc94475ec9_89._state else local_t2p_l1435_bc94475ec9_89.get()
                                value_107 = value_106
                                local_t2p_l1439_1cd52adf1f_107 = value_107
                                local_t2p_l1440_c582685831_108 = _Cell(None, False)
                                value_110 = None
                                try:
                                    try:
                                        value_112 = local_t2p_l1434_1598aff987_88
                                        value_113 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_112, 1.0, True)
                                        local_t2p_l1440_c582685831_108._value = value_113
                                        local_t2p_l1440_c582685831_108._state = 0
                                    except _Thrown as value_111:
                                        if value_111.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l1441_1104785d51_113 = _Cell(value_111.value)
                                            value_115 = None
                                            try:
                                                try:
                                                    def value_117():
                                                        nonlocal local_t2p_l1417_99a0287a9e_1, local_t2p_l1418_902e7ed3e9_2, local_t2p_l1433_0edc1c16a8_77
                                                        value_118 = None
                                                        try:
                                                            try:
                                                                value_120 = local_t2p_l1434_1598aff987_88
                                                                value_121 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_120, True)
                                                            except _Thrown as value_119:
                                                                if value_119.type_key == "_exception_e18b50ad06c684":
                                                                    local_t2p_l1442_929abd217e_121 = _Cell(value_119.value)
                                                                else:
                                                                    raise
                                                        except BaseException as value_119:
                                                            value_118 = value_119
                                                        if not isinstance(value_118, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_118):
                                                                    pass
                                                            except BaseException as value_119:
                                                                value_118 = value_119
                                                        if value_118 is not None:
                                                            raise value_118
                                                    value_117()
                                                except _Thrown as value_116:
                                                    if value_116.type_key == "_exception_e18b50ad06c684":
                                                        local_t2p_l1443_15e02f24ea_122 = _Cell(value_116.value)
                                                    else:
                                                        raise
                                            except BaseException as value_116:
                                                value_115 = value_116
                                            if not isinstance(value_115, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_115):
                                                        pass
                                                except BaseException as value_116:
                                                    value_115 = value_116
                                            if value_115 is not None:
                                                raise value_115
                                            value_124 = local_t2p_l1441_1104785d51_113._value if not local_t2p_l1441_1104785d51_113._state else local_t2p_l1441_1104785d51_113.get()
                                            raise _Thrown("_exception_e18b50ad06c684", value_124, True)
                                        else:
                                            raise
                                except BaseException as value_111:
                                    value_110 = value_111
                                if not isinstance(value_110, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_110):
                                            pass
                                    except BaseException as value_111:
                                        value_110 = value_111
                                if value_110 is not None:
                                    raise value_110
                                value_125 = local_t2p_l1440_c582685831_108._value if not local_t2p_l1440_c582685831_108._state else local_t2p_l1440_c582685831_108.get()
                                value_126 = value_125
                                local_t2p_l1444_54e75e0d24_126 = value_126
                                value_128 = local_t2p_l1434_1598aff987_88
                                value_129 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_128, 2.0, True)
                                value_130 = local_t2p_l1444_54e75e0d24_126
                                value_131 = local_t2p_l1422_0c1ef68a4a_7
                                value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_131, True)
                                value_133 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_130, value_132, True)
                                value_134 = value_133
                                value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_134,))
                                value_136 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_135, True)
                                if value_136:
                                    value_137 = local_t2p_l1417_99a0287a9e_1
                                    value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_137, "elementsCache", True)
                                    local_t2p_l1445_e3624a5e63_138 = value_138
                                    value_140 = local_t2p_l1445_e3624a5e63_138
                                    value_141 = "delete"
                                    value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                                    value_143 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_140, value_142, True)
                                    local_t2p_l1446_00fdbe6111_143 = value_143
                                    value_145 = local_t2p_l1445_e3624a5e63_138
                                    value_146 = local_t2p_l1446_00fdbe6111_143
                                    value_147 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_145, value_146, True)
                                    local_t2p_l1447_d40dc0db3a_147 = value_147
                                    value_149 = local_t2p_l1447_d40dc0db3a_147
                                    value_150 = local_t2p_l1445_e3624a5e63_138
                                    value_151 = local_t2p_l1446_00fdbe6111_143
                                    value_152 = local_t2p_l1439_1cd52adf1f_107
                                    value_153 = _Cell(value_152)
                                    value_154 = _Vector([value_153], 1)
                                    local_t2p_l1448_57f6fbc394_154 = _Cell(value_154)
                                    value_156 = local_t2p_l1448_57f6fbc394_154
                                    value_157 = value_156
                                    value_158 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_149, value_150, value_151, value_157, True)
                                    value_159 = value_158
                                    raise _Break()
                                else:
                                    pass
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                value_160 = local_t2p_l1432_f66f0d12da_74
                                value_161 = local_t2p_l1433_0edc1c16a8_77
                                value_162 = value_161 + 1.0
                                value_163 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_160, value_162, True)
                                local_t2p_l1433_0edc1c16a8_77 = value_163
                            except _Continue:
                                continue
                            except _Break:
                                break
                    value_81()
                except _Thrown as value_80:
                    if value_80.type_key == "_exception_e18b50ad06c684":
                        local_t2p_l1449_bccc8241d6_163 = _Cell(value_80.value)
                        value_165 = None
                        try:
                            try:
                                def value_167():
                                    nonlocal local_t2p_l1417_99a0287a9e_1, local_t2p_l1418_902e7ed3e9_2, local_t2p_l1433_0edc1c16a8_77
                                    value_168 = local_t2p_l1432_f66f0d12da_74
                                    value_169 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_168, True)
                                value_167()
                            except _Thrown as value_166:
                                if value_166.type_key == "_exception_e18b50ad06c684":
                                    local_t2p_l1450_b5967a632e_169 = _Cell(value_166.value)
                                else:
                                    raise
                        except BaseException as value_166:
                            value_165 = value_166
                        if not isinstance(value_165, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_165):
                                    pass
                            except BaseException as value_166:
                                value_165 = value_166
                        if value_165 is not None:
                            raise value_165
                        value_171 = local_t2p_l1449_bccc8241d6_163._value if not local_t2p_l1449_bccc8241d6_163._state else local_t2p_l1449_bccc8241d6_163.get()
                        raise _Thrown("_exception_e18b50ad06c684", value_171, True)
                    else:
                        raise
            except BaseException as value_80:
                value_79 = value_80
            if not isinstance(value_79, (_Exit, _Abort)):
                try:
                    with _Unwinding(state, value_79):
                        def value_172():
                            nonlocal local_t2p_l1417_99a0287a9e_1, local_t2p_l1418_902e7ed3e9_2, local_t2p_l1433_0edc1c16a8_77
                            value_173 = local_t2p_l1432_f66f0d12da_74
                            value_174 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_173, True)
                        value_172()
                except BaseException as value_80:
                    value_79 = value_80
            if value_79 is not None:
                raise value_79
            value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_175)
        else:
            pass
        value_176 = local_t2p_l1417_99a0287a9e_1
        local_t2p_l1451_1d76c18c75_176 = value_176
        value_178 = local_t2p_l1451_1d76c18c75_176
        value_179 = "isIndexInRange"
        value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_179,))
        value_181 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_178, value_180, True)
        local_t2p_l1452_e5cf3b933a_181 = value_181
        value_183 = local_t2p_l1451_1d76c18c75_176
        value_184 = local_t2p_l1452_e5cf3b933a_181
        value_185 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_183, value_184, True)
        local_t2p_l1453_f235627b99_185 = value_185
        value_187 = local_t2p_l1453_f235627b99_185
        value_188 = local_t2p_l1451_1d76c18c75_176
        value_189 = local_t2p_l1452_e5cf3b933a_181
        value_190 = local_t2p_l1423_b61c97da51_9
        value_191 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_190, True)
        value_192 = _Cell(value_191)
        value_193 = _Vector([value_192], 1)
        local_t2p_l1454_ea662182fb_193 = _Cell(value_193)
        value_195 = local_t2p_l1454_ea662182fb_193
        value_196 = value_195
        value_197 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_187, value_188, value_189, value_196, True)
        value_198 = value_197
        value_199 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_198, True)
        value_200 = not (value_199)
        value_201 = value_200
        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_201,))
        value_203 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_202, True)
        if value_203:
            value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_204)
        else:
            pass
        value_205 = local_t2p_l1417_99a0287a9e_1
        local_t2p_l1455_12aa55b642_205 = value_205
        value_207 = local_t2p_l1455_12aa55b642_205
        value_208 = "shouldMeasureDuringScroll"
        value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_208,))
        value_210 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_207, value_209, True)
        local_t2p_l1456_c9ca9afa10_210 = value_210
        value_212 = local_t2p_l1455_12aa55b642_205
        value_213 = local_t2p_l1456_c9ca9afa10_210
        value_214 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_212, value_213, True)
        local_t2p_l1457_fed9838c88_214 = value_214
        value_216 = local_t2p_l1457_fed9838c88_214
        value_217 = local_t2p_l1455_12aa55b642_205
        value_218 = local_t2p_l1456_c9ca9afa10_210
        value_219 = local_t2p_l1423_b61c97da51_9
        value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219, True)
        value_221 = _Cell(value_220)
        value_222 = _Vector([value_221], 1)
        local_t2p_l1458_85e10000f8_222 = _Cell(value_222)
        value_224 = local_t2p_l1458_85e10000f8_222
        value_225 = value_224
        value_226 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_216, value_217, value_218, value_225, True)
        value_227 = value_226
        value_228 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_227, True)
        if value_228:
            value_229 = local_t2p_l1417_99a0287a9e_1
            local_t2p_l1459_5bea5bb229_229 = value_229
            value_231 = local_t2p_l1459_5bea5bb229_229
            value_232 = "resizeItem"
            value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_232,))
            value_234 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_231, value_233, True)
            local_t2p_l1460_7bb92ece33_234 = value_234
            value_236 = local_t2p_l1459_5bea5bb229_229
            value_237 = local_t2p_l1460_7bb92ece33_234
            value_238 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_236, value_237, True)
            local_t2p_l1461_aebc4dd60f_238 = value_238
            value_240 = local_t2p_l1461_aebc4dd60f_238
            value_241 = local_t2p_l1459_5bea5bb229_229
            value_242 = local_t2p_l1460_7bb92ece33_234
            value_243 = local_t2p_l1423_b61c97da51_9
            value_244 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_243, True)
            value_245 = _Cell(value_244)
            value_246 = local_t2p_l1417_99a0287a9e_1
            value_247 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_246, "options", True)
            local_t2p_l1462_2b7c72c32e_247 = value_247
            value_249 = local_t2p_l1462_2b7c72c32e_247
            value_250 = "measureElement"
            value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_250,))
            value_252 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_249, value_251, True)
            local_t2p_l1463_1d138152f1_252 = value_252
            value_254 = local_t2p_l1462_2b7c72c32e_247
            value_255 = local_t2p_l1463_1d138152f1_252
            value_256 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_254, value_255, True)
            local_t2p_l1464_3128207296_256 = value_256
            value_258 = local_t2p_l1464_3128207296_256
            value_259 = local_t2p_l1462_2b7c72c32e_247
            value_260 = local_t2p_l1463_1d138152f1_252
            def value_261():
                nonlocal local_t2p_l1417_99a0287a9e_1, local_t2p_l1418_902e7ed3e9_2
                value_262 = local_t2p_l1422_0c1ef68a4a_7
                value_263 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_262, True)
                value_264 = _Cell(value_263)
                value_265 = local_t2p_l1418_902e7ed3e9_2
                value_266 = _Cell(value_265)
                value_267 = local_t2p_l1417_99a0287a9e_1
                value_268 = _Cell(value_267)
                value_269 = _Vector([value_264, value_266, value_268], 3)
                local_t2p_l1465_f4a0fcda21_269 = _Cell(value_269)
                value_271 = local_t2p_l1465_f4a0fcda21_269
                value_272 = value_271
                return value_272
            value_273 = value_261()
            value_274 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_258, value_259, value_260, value_273, True)
            value_275 = value_274
            value_276 = _Cell(value_275)
            value_277 = _Vector([value_245, value_276], 2)
            local_t2p_l1466_d158c475a8_277 = _Cell(value_277)
            value_279 = local_t2p_l1466_d158c475a8_277
            value_280 = value_279
            value_281 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_240, value_241, value_242, value_280, True)
            value_282 = value_281
        else:
            pass
        value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_283)
        return None
    except _Return as returned:
        return returned.value

def fn_chunk_react_virtual_mjs_t2p_call_7060____fa99d41909(state, local_t2p_l1467_43e691ddd3_0, local_t2p_l1468_99361554e0_1, local_t2p_l1469_c888454b4f_2, local_t2p_l1470_f9526dd42e_3, local_t2p_l1471_c1b24d0379_4, local_t2p_l1472_3e9a4efca9_5, local_t2p_l1473_33b15d7068_6, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_7060____fa99d41909"
    if not _by_value:
        local_t2p_l1467_43e691ddd3_0 = local_t2p_l1467_43e691ddd3_0._value if not local_t2p_l1467_43e691ddd3_0._state else local_t2p_l1467_43e691ddd3_0.get()
        local_t2p_l1468_99361554e0_1 = local_t2p_l1468_99361554e0_1._value if not local_t2p_l1468_99361554e0_1._state else local_t2p_l1468_99361554e0_1.get()
        local_t2p_l1469_c888454b4f_2 = local_t2p_l1469_c888454b4f_2._value if not local_t2p_l1469_c888454b4f_2._state else local_t2p_l1469_c888454b4f_2.get()
        local_t2p_l1470_f9526dd42e_3 = local_t2p_l1470_f9526dd42e_3._value if not local_t2p_l1470_f9526dd42e_3._state else local_t2p_l1470_f9526dd42e_3.get()
        local_t2p_l1471_c1b24d0379_4 = local_t2p_l1471_c1b24d0379_4._value if not local_t2p_l1471_c1b24d0379_4._state else local_t2p_l1471_c1b24d0379_4.get()
        local_t2p_l1473_33b15d7068_6 = local_t2p_l1473_33b15d7068_6._value if not local_t2p_l1473_33b15d7068_6._state else local_t2p_l1473_33b15d7068_6.get()
    try:
        value_8 = local_t2p_l1467_43e691ddd3_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l1468_99361554e0_1
        value_11 = local_t2p_l1469_c888454b4f_2
        value_12 = local_t2p_l1473_33b15d7068_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1470_f9526dd42e_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1471_c1b24d0379_4
        value_17 = _Cell(value_16)
        value_18 = fn_chunk_react_virtual_mjs_t2p_fn_7060____daea200cad(state, value_9, value_10, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_7716____d9e7d3294b = False
def fn_chunk_react_virtual_mjs_t2p_call_7716____d9e7d3294b(state, local_t2p_l1576_0335a5efcf_0, local_t2p_l1577_59efa7a20f_1, local_t2p_l1578_7ac6d9586f_2, local_t2p_l1579_8206e46504_3, local_t2p_l1580_1909955480_4, local_t2p_l1581_2d87df055c_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_7716____d9e7d3294b"
    if not _by_value:
        local_t2p_l1576_0335a5efcf_0 = local_t2p_l1576_0335a5efcf_0._value if not local_t2p_l1576_0335a5efcf_0._state else local_t2p_l1576_0335a5efcf_0.get()
        local_t2p_l1577_59efa7a20f_1 = local_t2p_l1577_59efa7a20f_1._value if not local_t2p_l1577_59efa7a20f_1._state else local_t2p_l1577_59efa7a20f_1.get()
        local_t2p_l1578_7ac6d9586f_2 = local_t2p_l1578_7ac6d9586f_2._value if not local_t2p_l1578_7ac6d9586f_2._state else local_t2p_l1578_7ac6d9586f_2.get()
        local_t2p_l1579_8206e46504_3 = local_t2p_l1579_8206e46504_3._value if not local_t2p_l1579_8206e46504_3._state else local_t2p_l1579_8206e46504_3.get()
        local_t2p_l1581_2d87df055c_5 = local_t2p_l1581_2d87df055c_5._value if not local_t2p_l1581_2d87df055c_5._state else local_t2p_l1581_2d87df055c_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_7716____d9e7d3294b, unit_51fda80c043a, unit_b7330de0a65b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_7716____d9e7d3294b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_7716____d9e7d3294b = True
    try:
        value_7 = local_t2p_l1576_0335a5efcf_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1577_59efa7a20f_1
        value_10 = local_t2p_l1581_2d87df055c_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1578_7ac6d9586f_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1579_8206e46504_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1581_2d87df055c_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_fn_7716____eb3bad33db(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_10589___0d3f4a9304 = False
def fn_chunk_react_virtual_mjs_t2p_call_10589___0d3f4a9304(state, local_t2p_l1803_f4c2f3757b_0, local_t2p_l1804_e97a3c71a2_1, local_t2p_l1805_e6b1443515_2, local_t2p_l1806_b3808705ac_3, local_t2p_l1807_3763327257_4, local_t2p_l1808_8d3b704df6_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_10589___0d3f4a9304"
    if not _by_value:
        local_t2p_l1803_f4c2f3757b_0 = local_t2p_l1803_f4c2f3757b_0._value if not local_t2p_l1803_f4c2f3757b_0._state else local_t2p_l1803_f4c2f3757b_0.get()
        local_t2p_l1804_e97a3c71a2_1 = local_t2p_l1804_e97a3c71a2_1._value if not local_t2p_l1804_e97a3c71a2_1._state else local_t2p_l1804_e97a3c71a2_1.get()
        local_t2p_l1805_e6b1443515_2 = local_t2p_l1805_e6b1443515_2._value if not local_t2p_l1805_e6b1443515_2._state else local_t2p_l1805_e6b1443515_2.get()
        local_t2p_l1806_b3808705ac_3 = local_t2p_l1806_b3808705ac_3._value if not local_t2p_l1806_b3808705ac_3._state else local_t2p_l1806_b3808705ac_3.get()
        local_t2p_l1808_8d3b704df6_5 = local_t2p_l1808_8d3b704df6_5._value if not local_t2p_l1808_8d3b704df6_5._state else local_t2p_l1808_8d3b704df6_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_10589___0d3f4a9304, unit_4b904c3060f4, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_10589___0d3f4a9304:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_0 as unit_4b904c3060f4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_10589___0d3f4a9304 = True
    try:
        value_7 = local_t2p_l1803_f4c2f3757b_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1804_e97a3c71a2_1
        value_10 = local_t2p_l1808_8d3b704df6_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1805_e6b1443515_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1806_b3808705ac_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1808_8d3b704df6_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_fn_10589____ad0231573a(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_11705___9f53b7b3e2 = False
def fn_chunk_react_virtual_mjs_t2p_call_11705___9f53b7b3e2(state, local_t2p_l1926_14e96e0839_0, local_t2p_l1927_99582d3672_1, local_t2p_l1928_f233828936_2, local_t2p_l1929_4085aa7148_3, local_t2p_l1930_d101fcf8e2_4, local_t2p_l1931_a8be34675c_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_11705___9f53b7b3e2"
    if not _by_value:
        local_t2p_l1926_14e96e0839_0 = local_t2p_l1926_14e96e0839_0._value if not local_t2p_l1926_14e96e0839_0._state else local_t2p_l1926_14e96e0839_0.get()
        local_t2p_l1927_99582d3672_1 = local_t2p_l1927_99582d3672_1._value if not local_t2p_l1927_99582d3672_1._state else local_t2p_l1927_99582d3672_1.get()
        local_t2p_l1928_f233828936_2 = local_t2p_l1928_f233828936_2._value if not local_t2p_l1928_f233828936_2._state else local_t2p_l1928_f233828936_2.get()
        local_t2p_l1929_4085aa7148_3 = local_t2p_l1929_4085aa7148_3._value if not local_t2p_l1929_4085aa7148_3._state else local_t2p_l1929_4085aa7148_3.get()
        local_t2p_l1931_a8be34675c_5 = local_t2p_l1931_a8be34675c_5._value if not local_t2p_l1931_a8be34675c_5._state else local_t2p_l1931_a8be34675c_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_11705___9f53b7b3e2, unit_408a44ecdc23, unit_51fda80c043a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_11705___9f53b7b3e2:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_11705___9f53b7b3e2 = True
    try:
        value_7 = local_t2p_l1926_14e96e0839_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1927_99582d3672_1
        value_10 = local_t2p_l1931_a8be34675c_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1928_f233828936_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1929_4085aa7148_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l1931_a8be34675c_5
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 0.0, True)
        value_18 = unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_fn_11705____2a2d956b65(state, value_8, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_12830___56aa17f215 = False
def fn_chunk_react_virtual_mjs_t2p_call_12830___56aa17f215(state, local_t2p_l2070_dfad6d69bb_0, local_t2p_l2071_b6da5a1728_1, local_t2p_l2072_1a51a01082_2, local_t2p_l2073_d9ae32f1cd_3, local_t2p_l2074_aa09c032c7_4, local_t2p_l2075_a1551d4a7a_5, local_t2p_l2076_9111a9729a_6, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_12830___56aa17f215"
    if not _by_value:
        local_t2p_l2070_dfad6d69bb_0 = local_t2p_l2070_dfad6d69bb_0._value if not local_t2p_l2070_dfad6d69bb_0._state else local_t2p_l2070_dfad6d69bb_0.get()
        local_t2p_l2071_b6da5a1728_1 = local_t2p_l2071_b6da5a1728_1._value if not local_t2p_l2071_b6da5a1728_1._state else local_t2p_l2071_b6da5a1728_1.get()
        local_t2p_l2072_1a51a01082_2 = local_t2p_l2072_1a51a01082_2._value if not local_t2p_l2072_1a51a01082_2._state else local_t2p_l2072_1a51a01082_2.get()
        local_t2p_l2073_d9ae32f1cd_3 = local_t2p_l2073_d9ae32f1cd_3._value if not local_t2p_l2073_d9ae32f1cd_3._state else local_t2p_l2073_d9ae32f1cd_3.get()
        local_t2p_l2074_aa09c032c7_4 = local_t2p_l2074_aa09c032c7_4._value if not local_t2p_l2074_aa09c032c7_4._state else local_t2p_l2074_aa09c032c7_4.get()
        local_t2p_l2076_9111a9729a_6 = local_t2p_l2076_9111a9729a_6._value if not local_t2p_l2076_9111a9729a_6._state else local_t2p_l2076_9111a9729a_6.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_12830___56aa17f215, unit_4b904c3060f4
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_12830___56aa17f215:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_0 as unit_4b904c3060f4
        _linked_fn_chunk_react_virtual_mjs_t2p_call_12830___56aa17f215 = True
    try:
        value_8 = local_t2p_l2070_dfad6d69bb_0
        value_9 = local_t2p_l2071_b6da5a1728_1
        value_10 = local_t2p_l2072_1a51a01082_2
        value_11 = local_t2p_l2076_9111a9729a_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2073_d9ae32f1cd_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2074_aa09c032c7_4
        value_16 = _Cell(value_15)
        value_17 = unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_fn_12830____7830b16236(state, value_8, value_9, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_19709____e4eab5006f = False
def fn_chunk_react_virtual_mjs_t2p_fn_19709____e4eab5006f(state, local_t2p_l2745_c3a590ed24_0, local_t2p_l2746_7441c9b066_1, local_t2p_l2747_90802e0a88_2, local_t2p_l2748_e8f13c4662_3, local_t2p_l2749_60afa86d19_4, local_t2p_l2750_14e7bdb24f_5, local_t2p_l2751_aff6bbbb2e_6, local_t2p_l2752_685f9fc9f1_7, local_t2p_l2753_88e58148f8_8, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_19709____e4eab5006f"
    if not _by_value:
        local_t2p_l2749_60afa86d19_4 = local_t2p_l2749_60afa86d19_4._value if not local_t2p_l2749_60afa86d19_4._state else local_t2p_l2749_60afa86d19_4.get()
        local_t2p_l2750_14e7bdb24f_5 = local_t2p_l2750_14e7bdb24f_5._value if not local_t2p_l2750_14e7bdb24f_5._state else local_t2p_l2750_14e7bdb24f_5.get()
        local_t2p_l2751_aff6bbbb2e_6 = local_t2p_l2751_aff6bbbb2e_6._value if not local_t2p_l2751_aff6bbbb2e_6._state else local_t2p_l2751_aff6bbbb2e_6.get()
        local_t2p_l2752_685f9fc9f1_7 = local_t2p_l2752_685f9fc9f1_7._value if not local_t2p_l2752_685f9fc9f1_7._state else local_t2p_l2752_685f9fc9f1_7.get()
        local_t2p_l2753_88e58148f8_8 = local_t2p_l2753_88e58148f8_8._value if not local_t2p_l2753_88e58148f8_8._state else local_t2p_l2753_88e58148f8_8.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_19709____e4eab5006f, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_19709____e4eab5006f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_19709____e4eab5006f = True
    try:
        value_10 = local_t2p_l2752_685f9fc9f1_7
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_10, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        local_t2p_l2754_1df047e3be_14 = value_14
        value_16 = local_t2p_l2754_1df047e3be_14
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_19 = local_t2p_l2754_1df047e3be_14
            value_18 = value_19
        else:
            value_20 = local_t2p_l2753_88e58148f8_8
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_20, value_21, True)
            value_23 = value_22
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
            value_18 = value_24
        value_25 = value_18
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_25, True)
        if value_26:
            value_28 = _Vector([], 0)
            local_t2p_l2755_79742ea864_28 = _Cell(value_28)
            value_30 = local_t2p_l2755_79742ea864_28
            value_31 = value_30
            value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_31, True)
            value_27 = value_32
        else:
            value_33 = local_t2p_l2749_60afa86d19_4
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l2756_a687941855_35 = value_35
            value_37 = local_t2p_l2756_a687941855_35
            value_38 = local_t2p_l2752_685f9fc9f1_7
            value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_37, "startIndex", value_38, True)
            value_40 = local_t2p_l2756_a687941855_35
            value_41 = local_t2p_l2753_88e58148f8_8
            value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_40, "endIndex", value_41, True)
            value_43 = local_t2p_l2756_a687941855_35
            value_44 = local_t2p_l2750_14e7bdb24f_5
            value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_43, "overscan", value_44, True)
            value_46 = local_t2p_l2756_a687941855_35
            value_47 = local_t2p_l2751_aff6bbbb2e_6
            value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_46, "count", value_47, True)
            value_49 = local_t2p_l2756_a687941855_35
            value_50 = value_49
            value_51 = _Cell(value_50)
            value_52 = _Vector([value_51], 1)
            local_t2p_l2757_7ba9223c18_52 = _Cell(value_52)
            value_54 = local_t2p_l2757_7ba9223c18_52
            value_55 = value_54
            value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_33, value_34, value_55, "rangeExtractor", True, True)
            value_27 = value_56
        return value_27
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_57
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_23565____8211afb491 = False
def fn_chunk_react_virtual_mjs_t2p_fn_23565____8211afb491(state, local_t2p_l3079_26785843ae_0, local_t2p_l3080_6973538dc5_1, local_t2p_l3081_1a27c7a923_2, local_t2p_l3082_3eefb7a175_3, local_t2p_l3083_336ea40e31_4, local_t2p_l3084_f685f97cf2_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_23565____8211afb491"
    if not _by_value:
        local_t2p_l3080_6973538dc5_1 = local_t2p_l3080_6973538dc5_1._value if not local_t2p_l3080_6973538dc5_1._state else local_t2p_l3080_6973538dc5_1.get()
        local_t2p_l3084_f685f97cf2_5 = local_t2p_l3084_f685f97cf2_5._value if not local_t2p_l3084_f685f97cf2_5._state else local_t2p_l3084_f685f97cf2_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_23565____8211afb491, unit_3d0c4d3b503e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_23565____8211afb491:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_23565____8211afb491 = True
    try:
        value_7 = local_t2p_l3080_6973538dc5_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = local_t2p_l3084_f685f97cf2_5
        value_10 = 2.0
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_10,))
        value_12 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_9, value_11, True)
        value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_8, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_28059___643e6567d1 = False
def fn_chunk_react_virtual_mjs_t2p_call_28059___643e6567d1(state, local_t2p_l3656_2b9d6fabb8_0, local_t2p_l3657_ea21d5970f_1, local_t2p_l3658_b1abc3f158_2, local_t2p_l3659_0fe7a21bfe_3, local_t2p_l3660_1d5d4ce995_4, local_t2p_l3661_4dc90b18b4_5, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_28059___643e6567d1"
    if not _by_value:
        local_t2p_l3656_2b9d6fabb8_0 = local_t2p_l3656_2b9d6fabb8_0._value if not local_t2p_l3656_2b9d6fabb8_0._state else local_t2p_l3656_2b9d6fabb8_0.get()
        local_t2p_l3657_ea21d5970f_1 = local_t2p_l3657_ea21d5970f_1._value if not local_t2p_l3657_ea21d5970f_1._state else local_t2p_l3657_ea21d5970f_1.get()
        local_t2p_l3658_b1abc3f158_2 = local_t2p_l3658_b1abc3f158_2._value if not local_t2p_l3658_b1abc3f158_2._state else local_t2p_l3658_b1abc3f158_2.get()
        local_t2p_l3659_0fe7a21bfe_3 = local_t2p_l3659_0fe7a21bfe_3._value if not local_t2p_l3659_0fe7a21bfe_3._state else local_t2p_l3659_0fe7a21bfe_3.get()
        local_t2p_l3661_4dc90b18b4_5 = local_t2p_l3661_4dc90b18b4_5._value if not local_t2p_l3661_4dc90b18b4_5._state else local_t2p_l3661_4dc90b18b4_5.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_28059___643e6567d1, unit_b7330de0a65b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_28059___643e6567d1:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_28059___643e6567d1 = True
    try:
        value_7 = local_t2p_l3656_2b9d6fabb8_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3657_ea21d5970f_1
        value_10 = local_t2p_l3661_4dc90b18b4_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l3658_b1abc3f158_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l3659_0fe7a21bfe_3
        value_15 = _Cell(value_14)
        value_16 = unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_fn_28059____96234f5ad0(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32157____c07c05de5e = False
def fn_chunk_react_virtual_mjs_t2p_fn_32157____c07c05de5e(state, local_t2p_l3989_04040d5027_0, local_t2p_l3990_3d98eaecdf_1, local_t2p_l3991_efba53eae9_2, local_t2p_l3992_857a8a6be4_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32157____c07c05de5e"
    if not _by_value:
        local_t2p_l3989_04040d5027_0 = local_t2p_l3989_04040d5027_0._value if not local_t2p_l3989_04040d5027_0._state else local_t2p_l3989_04040d5027_0.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32157____c07c05de5e, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32157____c07c05de5e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32157____c07c05de5e = True
    try:
        value_5 = local_t2p_l3989_04040d5027_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn_chunk_react_virtual_mjs_t2p_call_32157___132c237223(state, local_t2p_l3993_6f50e87a91_0, local_t2p_l3994_9c532acf9c_1, local_t2p_l3995_07528b0b93_2, local_t2p_l3996_fa46208a0f_3, local_t2p_l3997_04cf8d28bd_4, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32157___132c237223"
    if not _by_value:
        local_t2p_l3993_6f50e87a91_0 = local_t2p_l3993_6f50e87a91_0._value if not local_t2p_l3993_6f50e87a91_0._state else local_t2p_l3993_6f50e87a91_0.get()
        local_t2p_l3994_9c532acf9c_1 = local_t2p_l3994_9c532acf9c_1._value if not local_t2p_l3994_9c532acf9c_1._state else local_t2p_l3994_9c532acf9c_1.get()
        local_t2p_l3995_07528b0b93_2 = local_t2p_l3995_07528b0b93_2._value if not local_t2p_l3995_07528b0b93_2._state else local_t2p_l3995_07528b0b93_2.get()
        local_t2p_l3997_04cf8d28bd_4 = local_t2p_l3997_04cf8d28bd_4._value if not local_t2p_l3997_04cf8d28bd_4._state else local_t2p_l3997_04cf8d28bd_4.get()
    try:
        value_6 = local_t2p_l3993_6f50e87a91_0
        value_7 = local_t2p_l3997_04cf8d28bd_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l3994_9c532acf9c_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l3995_07528b0b93_2
        value_12 = _Cell(value_11)
        value_13 = fn_chunk_react_virtual_mjs_t2p_fn_32157____c07c05de5e(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32190____254d3ec0bd = False
def fn_chunk_react_virtual_mjs_t2p_fn_32190____254d3ec0bd(state, local_t2p_l3998_9b8deb3704_0, local_t2p_l3999_ec311db76f_1, local_t2p_l4000_3044614cec_2, local_t2p_l4001_1b599e42f1_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32190____254d3ec0bd"
    if not _by_value:
        local_t2p_l3998_9b8deb3704_0 = local_t2p_l3998_9b8deb3704_0._value if not local_t2p_l3998_9b8deb3704_0._state else local_t2p_l3998_9b8deb3704_0.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32190____254d3ec0bd, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32190____254d3ec0bd:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32190____254d3ec0bd = True
    try:
        value_5 = local_t2p_l3998_9b8deb3704_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32318____197227225c = False
def fn_chunk_react_virtual_mjs_t2p_fn_32318____197227225c(state, local_t2p_l4034_243144205d_0, local_t2p_l4035_c0d797d6c3_1, local_t2p_l4036_88f0d5de92_2, local_t2p_l4037_228cf01aed_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32318____197227225c"
    if not _by_value:
        local_t2p_l4034_243144205d_0 = local_t2p_l4034_243144205d_0._value if not local_t2p_l4034_243144205d_0._state else local_t2p_l4034_243144205d_0.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32318____197227225c, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32318____197227225c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32318____197227225c = True
    try:
        value_5 = local_t2p_l4034_243144205d_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_191____5272a9956a = False
def fn_chunk_react_virtual_mjs_t2p_fn_191____5272a9956a(state, local_t2p_l4088_a4545e8072_0, local_t2p_l4089_ebfc9f3eb3_1, local_t2p_l4090_9e939c7170_2, local_t2p_l4091_d1dda45a9c_3, _by_value=False):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_191____5272a9956a"
    if not _by_value:
        local_t2p_l4091_d1dda45a9c_3 = local_t2p_l4091_d1dda45a9c_3._value if not local_t2p_l4091_d1dda45a9c_3._state else local_t2p_l4091_d1dda45a9c_3.get()
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_191____5272a9956a, unit_010ddc700f9b, unit_232313f05355, unit_30ef3e2726d9, unit_4029e073410b, unit_408a44ecdc23, unit_4b904c3060f4, unit_4d89f1d7a209, unit_4e31027b0653, unit_51fda80c043a, unit_7b3fe7ddb961, unit_7ec2e00a4d29, unit_8ce6fe68a7a5, unit_8e3a9c397fa9, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_9e9201baafa1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_aeda36f2ade4, unit_b7330de0a65b, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e4a160effbf3, unit_e68ed830658d, unit_f5afe0c4ff8d, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_191____5272a9956a:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_9 as unit_30ef3e2726d9
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_f as unit_4029e073410b
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_0 as unit_4b904c3060f4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_2 as unit_7ec2e00a4d29
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_8 as unit_8ce6fe68a7a5
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_7 as unit_9e9201baafa1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_3 as unit_aeda36f2ade4
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_5 as unit_f5afe0c4ff8d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_191____5272a9956a = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "createLazyMeasurementsView", True, True)
        local_t2p_l4092_187b056738_5 = value_5
        value_7 = local_t2p_l4092_187b056738_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_8, True)
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "memo", True, True)
        local_t2p_l4093_716d0c82fd_10 = value_10
        value_12 = local_t2p_l4093_716d0c82fd_10
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_13, True)
        value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "notUndefined", True, True)
        local_t2p_l4094_fe32f84f97_15 = value_15
        value_17 = local_t2p_l4094_fe32f84f97_15
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_18, True)
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "findNearestBinarySearchFlat", True, True)
        local_t2p_l4095_5bb7b32a6f_20 = value_20
        value_22 = local_t2p_l4095_5bb7b32a6f_20
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_23, True)
        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "calculateRangeImpl", True, True)
        local_t2p_l4096_d157624db5_25 = value_25
        value_27 = local_t2p_l4096_d157624db5_25
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_28, True)
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "useVirtualizerBase", True, True)
        local_t2p_l4097_4d134b9bbe_30 = value_30
        value_32 = local_t2p_l4097_4d134b9bbe_30
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_33, True)
        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "useVirtualizer", True, True)
        local_t2p_l4098_dcc7a6d101_35 = value_35
        value_37 = local_t2p_l4098_dcc7a6d101_35
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_37, value_38, True)
        value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "useWindowVirtualizer", True, True)
        local_t2p_l4099_55d2254279_40 = value_40
        value_42 = local_t2p_l4099_55d2254279_40
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_42, value_43, True)
        value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "module", True, True)
        local_t2p_l4100_d643e3f5d9_45 = value_45
        value_47 = local_t2p_l4100_d643e3f5d9_45
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_48, True)
        value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "exports", True, True)
        local_t2p_l4101_1755b4e6e0_50 = value_50
        value_52 = local_t2p_l4101_1755b4e6e0_50
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_52, value_53, True)
        value_55 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "require_rolldown_runtime", False, True)
        local_t2p_l4102_783f73f994_55 = value_55
        value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "react", True, True)
        local_t2p_l4103_34a4e98ec9_57 = value_57
        value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "react_dom", True, True)
        local_t2p_l4104_e76c5591b1_59 = value_59
        value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "approxEqual", False, True)
        local_t2p_l4105_1cdad312a3_61 = value_61
        value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "debounce", False, True)
        local_t2p_l4106_b6111ee578_63 = value_63
        value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_isIOSResult", True, True)
        local_t2p_l4107_f3efcf7733_65 = value_65
        value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "isIOSWebKit", False, True)
        local_t2p_l4108_5a8e364a50_67 = value_67
        value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_resetIOSDetectionForTests", False, True)
        local_t2p_l4109_22995f6435_69 = value_69
        value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "getRect", False, True)
        local_t2p_l4110_f551861b4f_71 = value_71
        value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "defaultKeyExtractor", False, True)
        local_t2p_l4111_7483a19298_73 = value_73
        value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "defaultRangeExtractor", False, True)
        local_t2p_l4112_7305eacbac_75 = value_75
        value_77 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "observeElementRect", False, True)
        local_t2p_l4113_f7281a916c_77 = value_77
        value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "addEventListenerOptions", False, True)
        local_t2p_l4114_4c8fe9d139_79 = value_79
        value_81 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "observeWindowRect", False, True)
        local_t2p_l4115_3b35d9eb44_81 = value_81
        value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "supportsScrollend", False, True)
        local_t2p_l4116_074f872b18_83 = value_83
        value_85 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "observeOffset", False, True)
        local_t2p_l4117_3188006b9f_85 = value_85
        value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "observeElementOffset", False, True)
        local_t2p_l4118_82e8a6ae5a_87 = value_87
        value_89 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "observeWindowOffset", False, True)
        local_t2p_l4119_433d2e3278_89 = value_89
        value_91 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "measureElement", False, True)
        local_t2p_l4120_7a046de6a2_91 = value_91
        value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "scrollWithAdjustments", False, True)
        local_t2p_l4121_d223039a50_93 = value_93
        value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "windowScroll", False, True)
        local_t2p_l4122_5101f5d3d0_95 = value_95
        value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "elementScroll", False, True)
        local_t2p_l4123_e08087cbf6_97 = value_97
        value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "Virtualizer", True, True)
        local_t2p_l4124_75a8497273_99 = value_99
        value_101 = local_t2p_l4124_75a8497273_99
        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_103 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_101, value_102, True)
        value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "findNearestBinarySearch", False, True)
        local_t2p_l4125_91372ee6be_104 = value_104
        value_106 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "esm_exports", True, True)
        local_t2p_l4126_930318b9f3_106 = value_106
        value_108 = local_t2p_l4126_930318b9f3_106
        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_110 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_108, value_109, True)
        value_111 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "useIsomorphicLayoutEffect", False, True)
        local_t2p_l4127_6c655f8061_111 = value_111
        value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "react_virtual_default", True, True)
        local_t2p_l4128_8377bd7df0_113 = value_113
        value_115 = local_t2p_l4128_8377bd7df0_113
        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_117 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_115, value_116, True)
        value_118 = local_t2p_l4092_187b056738_5
        def value_119():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_451____88302c32b7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_119()
            return _Function(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_451____88302c32b7, invoke, clone, state._function_code(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_451____88302c32b7), (state, ))
        value_120 = value_119()
        value_121 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "createLazyMeasurementsView", 3.0, "function createLazyMeasurementsView(count,flat,getItemKey){const cache=new Array(count);return new Proxy(cache,{get(target,prop,receiver){if(typeof prop===`string`){const c=prop.charCodeAt(0);if(c>=48&&c<=57){const i=+prop;if(Number.isInteger(i)&&i>=0&&i<count){let v=target[i];if(!v){const s=flat[i*2];v=target[i]={index:i,key:getItemKey(i),start:s,size:flat[i*2+1],end:s+flat[i*2+1],lane:0}}return v}}if(prop===`length`)return count}return Reflect.get(target,prop,receiver)}})}", True, True, value_120, True)
        value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_118, value_121, True)
        value_123 = local_t2p_l4093_716d0c82fd_10
        def value_124():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_930____caaaa3c635(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_124()
            return _Function(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_930____caaaa3c635, invoke, clone, state._function_code(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_930____caaaa3c635), (state, ))
        value_125 = value_124()
        value_126 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "memo", 3.0, "function memo(getDeps,fn,opts){let deps=opts.initialDeps??[];let result;let isInitial=true;function memoizedFunction(){const newDeps=getDeps();if(!(newDeps.length!==deps.length||newDeps.some((dep,index)=>deps[index]!==dep)))return result;deps=newDeps;result=fn(...newDeps);if((opts==null?void 0:opts.onChange)&&!(isInitial&&opts.skipInitialOnChange))opts.onChange(result);isInitial=false;return result}memoizedFunction.updateDeps=newDeps=>{deps=newDeps};return memoizedFunction}", True, True, value_125, True)
        value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_123, value_126, True)
        value_128 = local_t2p_l4094_fe32f84f97_15
        def value_129():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_chunk_react_virtual_mjs_t2p_call_1408____4768b4c91a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_129()
            return _Function(fn_chunk_react_virtual_mjs_t2p_call_1408____4768b4c91a, invoke, clone, state._function_code(fn_chunk_react_virtual_mjs_t2p_call_1408____4768b4c91a), (state, ))
        value_130 = value_129()
        value_131 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "notUndefined", 2.0, "function notUndefined(value,msg){if(value===void 0)throw new Error(`Unexpected undefined${msg?`: ${msg}`:``}`);else return value}", True, True, value_130, True)
        value_132 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_128, value_131, True)
        value_133 = local_t2p_l4095_5bb7b32a6f_20
        def value_134():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_30328___845b03f2df(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_134()
            return _Function(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_30328___845b03f2df, invoke, clone, state._function_code(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_30328___845b03f2df), (state, ))
        value_135 = value_134()
        value_136 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "findNearestBinarySearchFlat", 3.0, "function findNearestBinarySearchFlat(flat,high,value){let low=0;while(low<=high){const middle=(low+high)/2|0;const currentValue=flat[middle*2];if(currentValue<value)low=middle+1;else if(currentValue>value)high=middle-1;else return middle}return low>0?low-1:0}", True, True, value_135, True)
        value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_133, value_136, True)
        value_138 = local_t2p_l4096_d157624db5_25
        value_139 = local_t2p_l4125_91372ee6be_104
        value_140 = _Cell(value_139)
        value_141 = local_t2p_l4095_5bb7b32a6f_20
        value_142 = _Cell(value_141)
        def value_143(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_30587___c7c952701d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_144 = capture0._value if not capture0._state else capture0.get()
                value_145 = _Cell(value_144)
                value_146 = capture1._value if not capture1._state else capture1.get()
                value_147 = _Cell(value_146)
                return value_143(value_145, value_147)
            return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_30587___c7c952701d, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_30587___c7c952701d), (state, capture0, capture1,))
        value_148 = value_143(value_140, value_142)
        value_149 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "calculateRangeImpl", 5.0, "function calculateRangeImpl(measurements,outerSize,scrollOffset,lanes,flat){const lastIndex=measurements.length-1;if(measurements.length<=lanes)return{startIndex:0,endIndex:lastIndex};if(lanes===1&&flat!==null){const startIndex2=findNearestBinarySearchFlat(flat,lastIndex,scrollOffset);let endIndex2=startIndex2;const limit=scrollOffset+outerSize;while(endIndex2<lastIndex&&flat[endIndex2*2]+flat[endIndex2*2+1]<limit)endIndex2++;return{startIndex:startIndex2,endIndex:endIndex2}}const getStart=index=>measurements[index].start;let startIndex=findNearestBinarySearch(0,lastIndex,getStart,scrollOffset);let endIndex=startIndex;if(lanes===1)while(endIndex<lastIndex&&measurements[endIndex].end<scrollOffset+outerSize)endIndex++;else if(lanes>1){const endPerLane=Array(lanes).fill(0);while(endIndex<lastIndex&&endPerLane.some(pos=>pos<scrollOffset+outerSize)){const item=measurements[endIndex];endPerLane[item.lane]=item.end;endIndex++}const startPerLane=Array(lanes).fill(scrollOffset+outerSize);while(startIndex>=0&&startPerLane.some(pos=>pos>=scrollOffset)){const item=measurements[startIndex];startPerLane[item.lane]=item.start;startIndex--}startIndex=Math.max(0,startIndex-startIndex%lanes);endIndex=Math.min(lastIndex,endIndex+(lanes-1-endIndex%lanes))}return{startIndex,endIndex}}", True, True, value_148, True)
        value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_138, value_149, True)
        value_151 = local_t2p_l4097_4d134b9bbe_30
        value_152 = local_t2p_l4103_34a4e98ec9_57
        value_153 = _Cell(value_152)
        value_154 = local_t2p_l4104_e76c5591b1_59
        value_155 = _Cell(value_154)
        value_156 = local_t2p_l4124_75a8497273_99
        value_157 = _Cell(value_156)
        value_158 = local_t2p_l4127_6c655f8061_111
        value_159 = _Cell(value_158)
        def value_160(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_32637___7a6de87ead(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_161 = capture0._value if not capture0._state else capture0.get()
                value_162 = _Cell(value_161)
                value_163 = capture1._value if not capture1._state else capture1.get()
                value_164 = _Cell(value_163)
                value_165 = capture2._value if not capture2._state else capture2.get()
                value_166 = _Cell(value_165)
                value_167 = capture3._value if not capture3._state else capture3.get()
                value_168 = _Cell(value_167)
                return value_160(value_162, value_164, value_166, value_168)
            return _Function(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_32637___7a6de87ead, invoke, clone, state._function_code(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_32637___7a6de87ead), (state, capture0, capture1, capture2, capture3,))
        value_169 = value_160(value_153, value_155, value_157, value_159)
        value_170 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "useVirtualizerBase", 1.0, "function useVirtualizerBase({useFlushSync=true,directDomUpdates=false,directDomUpdatesMode=`transform`,...options}){const rerender=react.useReducer(x=>x+1,0)[1];const directRef=react.useRef({enabled:directDomUpdates,mode:directDomUpdatesMode,container:null,lastSize:null,lastPositions:new WeakMap,prevRange:null});directRef.current.enabled=directDomUpdates;directRef.current.mode=directDomUpdatesMode;const applyContainerSize=instance2=>{const state=directRef.current;if(!state.enabled||!state.container)return;const totalSize=instance2.getTotalSize();if(totalSize!==state.lastSize){state.lastSize=totalSize;const sizeAxis=instance2.options.horizontal?`width`:`height`;state.container.style[sizeAxis]=`${totalSize}px`}};const applyDirectStyles=instance2=>{const state=directRef.current;if(!state.enabled||!state.container)return;applyContainerSize(instance2);const horizontal=!!instance2.options.horizontal;const useTransform=state.mode===`transform`;const posAxis=horizontal?`left`:`top`;const scrollMargin=instance2.options.scrollMargin;const items=instance2.getVirtualItems();for(const item of items){const next=item.start-scrollMargin;const el=instance2.elementsCache.get(item.key);if(!el)continue;if(state.lastPositions.get(el)===next)continue;state.lastPositions.set(el,next);if(useTransform)el.style.transform=horizontal?`translate3d(${next}px, 0, 0)`:`translate3d(0, ${next}px, 0)`;else el.style[posAxis]=`${next}px`}};const resolvedOptions={...options,onChange:(instance2,sync)=>{var _a;const state=directRef.current;let shouldRerender=true;if(state.enabled){applyDirectStyles(instance2);const range=instance2.range;const prev=state.prevRange;shouldRerender=!prev||prev.isScrolling!==instance2.isScrolling||prev.startIndex!==(range==null?void 0:range.startIndex)||prev.endIndex!==(range==null?void 0:range.endIndex);if(shouldRerender)state.prevRange=range?{startIndex:range.startIndex,endIndex:range.endIndex,isScrolling:instance2.isScrolling}:null}if(shouldRerender)if(useFlushSync&&sync)(0,react_dom.flushSync)(rerender);else rerender();(_a=options.onChange)==null||_a.call(options,instance2,sync)}};const[instance]=react.useState(()=>{const v=new Virtualizer(resolvedOptions);return Object.assign(v,{containerRef:node=>{const state=directRef.current;state.container=node;state.lastSize=null;if(node&&state.enabled){const total=v.getTotalSize();state.lastSize=total;const axis=v.options.horizontal?`width`:`height`;node.style[axis]=`${total}px`}}})});instance.setOptions(resolvedOptions);useIsomorphicLayoutEffect(()=>{return instance._didMount()},[]);useIsomorphicLayoutEffect(()=>{applyContainerSize(instance);return instance._willUpdate()});useIsomorphicLayoutEffect(()=>{applyDirectStyles(instance)});return instance}", True, True, value_169, True)
        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_151, value_170, True)
        value_172 = local_t2p_l4098_dcc7a6d101_35
        value_173 = local_t2p_l4113_f7281a916c_77
        value_174 = _Cell(value_173)
        value_175 = local_t2p_l4118_82e8a6ae5a_87
        value_176 = _Cell(value_175)
        value_177 = local_t2p_l4123_e08087cbf6_97
        value_178 = _Cell(value_177)
        value_179 = local_t2p_l4097_4d134b9bbe_30
        value_180 = _Cell(value_179)
        def value_181(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_35369___6ec5464b1f(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_182 = capture0._value if not capture0._state else capture0.get()
                value_183 = _Cell(value_182)
                value_184 = capture1._value if not capture1._state else capture1.get()
                value_185 = _Cell(value_184)
                value_186 = capture2._value if not capture2._state else capture2.get()
                value_187 = _Cell(value_186)
                value_188 = capture3._value if not capture3._state else capture3.get()
                value_189 = _Cell(value_188)
                return value_181(value_183, value_185, value_187, value_189)
            return _Function(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_35369___6ec5464b1f, invoke, clone, state._function_code(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_35369___6ec5464b1f), (state, capture0, capture1, capture2, capture3,))
        value_190 = value_181(value_174, value_176, value_178, value_180)
        value_191 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "useVirtualizer", 1.0, "function useVirtualizer(options){return useVirtualizerBase({observeElementRect,observeElementOffset,scrollToFn:elementScroll,...options})}", True, True, value_190, True)
        value_192 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_172, value_191, True)
        value_193 = local_t2p_l4099_55d2254279_40
        value_194 = local_t2p_l4115_3b35d9eb44_81
        value_195 = _Cell(value_194)
        value_196 = local_t2p_l4119_433d2e3278_89
        value_197 = _Cell(value_196)
        value_198 = local_t2p_l4122_5101f5d3d0_95
        value_199 = _Cell(value_198)
        value_200 = local_t2p_l4097_4d134b9bbe_30
        value_201 = _Cell(value_200)
        def value_202(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_35507___7f79f2bcbd(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_203 = capture0._value if not capture0._state else capture0.get()
                value_204 = _Cell(value_203)
                value_205 = capture1._value if not capture1._state else capture1.get()
                value_206 = _Cell(value_205)
                value_207 = capture2._value if not capture2._state else capture2.get()
                value_208 = _Cell(value_207)
                value_209 = capture3._value if not capture3._state else capture3.get()
                value_210 = _Cell(value_209)
                return value_202(value_204, value_206, value_208, value_210)
            return _Function(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_35507___7f79f2bcbd, invoke, clone, state._function_code(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_35507___7f79f2bcbd), (state, capture0, capture1, capture2, capture3,))
        value_211 = value_202(value_195, value_197, value_199, value_201)
        value_212 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "useWindowVirtualizer", 1.0, "function useWindowVirtualizer(options){return useVirtualizerBase({getScrollElement:()=>typeof document!==`undefined`?window:null,observeElementRect:observeWindowRect,observeElementOffset:observeWindowOffset,scrollToFn:windowScroll,initialOffset:()=>typeof document!==`undefined`?window.scrollY:0,...options})}", True, True, value_211, True)
        value_213 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_193, value_212, True)
        value_214 = local_t2p_l4100_d643e3f5d9_45
        value_215 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l4129_b6e6d2a2b4_215 = value_215
        value_217 = local_t2p_l4129_b6e6d2a2b4_215
        value_218 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l4130_e1626dc40e_218 = value_218
        value_220 = local_t2p_l4130_e1626dc40e_218
        value_221 = value_220
        value_222 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_217, "exports", value_221, True)
        value_223 = local_t2p_l4129_b6e6d2a2b4_215
        value_224 = value_223
        value_225 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_214, value_224, True)
        value_226 = local_t2p_l4101_1755b4e6e0_50
        value_227 = local_t2p_l4100_d643e3f5d9_45
        value_228 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_227, True)
        value_229 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_228, "exports", True)
        value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_226, value_229, True)
        value_231 = local_t2p_l4102_783f73f994_55
        value_232 = local_t2p_l4091_d1dda45a9c_3
        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_234 = "./client.rolldown-runtime.js"
        value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_234,))
        value_236 = _Cell(value_235)
        value_237 = _Vector([value_236], 1)
        local_t2p_l4131_f8055f8a50_237 = _Cell(value_237)
        value_239 = local_t2p_l4131_f8055f8a50_237
        value_240 = value_239
        value_241 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_232, value_233, value_240, "require", True, True)
        value_242 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_231, value_241, True)
        value_243 = local_t2p_l4103_34a4e98ec9_57
        value_244 = local_t2p_l4091_d1dda45a9c_3
        value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_246 = "./client.react.js"
        value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_246,))
        value_248 = _Cell(value_247)
        value_249 = _Vector([value_248], 1)
        local_t2p_l4132_b949fb7162_249 = _Cell(value_249)
        value_251 = local_t2p_l4132_b949fb7162_249
        value_252 = value_251
        value_253 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_244, value_245, value_252, "require", True, True)
        value_254 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_243, value_253, True)
        value_255 = local_t2p_l4102_783f73f994_55
        value_256 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_255, True)
        local_t2p_l4133_36500eb007_256 = value_256
        value_258 = local_t2p_l4133_36500eb007_256
        value_259 = "r"
        value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_259,))
        value_261 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_258, value_260, True)
        local_t2p_l4134_2cc0873372_261 = value_261
        value_263 = local_t2p_l4133_36500eb007_256
        value_264 = local_t2p_l4134_2cc0873372_261
        value_265 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_263, value_264, True)
        local_t2p_l4135_7e50de63f2_265 = value_265
        value_267 = local_t2p_l4135_7e50de63f2_265
        value_268 = local_t2p_l4133_36500eb007_256
        value_269 = local_t2p_l4134_2cc0873372_261
        value_270 = local_t2p_l4103_34a4e98ec9_57
        value_271 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_270, True)
        value_272 = _Cell(value_271)
        value_273 = 1.0
        value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_273,))
        value_275 = _Cell(value_274)
        value_276 = _Vector([value_272, value_275], 2)
        local_t2p_l4136_2bf4e64c3c_276 = _Cell(value_276)
        value_278 = local_t2p_l4136_2bf4e64c3c_276
        value_279 = value_278
        value_280 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_267, value_268, value_269, value_279, True)
        value_281 = value_280
        local_t2p_l4137_ad8cb80933_281 = value_281
        value_283 = local_t2p_l4103_34a4e98ec9_57
        value_284 = local_t2p_l4137_ad8cb80933_281
        value_285 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_283, value_284, True)
        value_286 = local_t2p_l4137_ad8cb80933_281
        value_287 = value_286
        value_288 = value_287
        value_289 = local_t2p_l4104_e76c5591b1_59
        value_290 = local_t2p_l4091_d1dda45a9c_3
        value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_292 = "./client.react-dom.js"
        value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_292,))
        value_294 = _Cell(value_293)
        value_295 = _Vector([value_294], 1)
        local_t2p_l4138_803ad005a5_295 = _Cell(value_295)
        value_297 = local_t2p_l4138_803ad005a5_295
        value_298 = value_297
        value_299 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_290, value_291, value_298, "require", True, True)
        value_300 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_289, value_299, True)
        value_301 = local_t2p_l4105_1cdad312a3_61
        def value_302():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_1555____6a9563955f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_302()
            return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_1555____6a9563955f, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_1555____6a9563955f), (state, ))
        value_303 = value_302()
        value_304 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "approxEqual", 2.0, "(a,b)=>Math.abs(a-b)<1.01", False, True, value_303, True)
        value_305 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_301, value_304, True)
        value_306 = local_t2p_l4106_b6111ee578_63
        def value_307():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_1596____2346ca5bf6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_307()
            return _Function(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_1596____2346ca5bf6, invoke, clone, state._function_code(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_1596____2346ca5bf6), (state, ))
        value_308 = value_307()
        value_309 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "debounce", 3.0, "(targetWindow,fn,ms)=>{let timeoutId;return Object.assign(function(...args){targetWindow.clearTimeout(timeoutId);timeoutId=targetWindow.setTimeout(()=>fn.apply(this,args),ms)},{cancel:()=>{targetWindow.clearTimeout(timeoutId)}})}", False, True, value_308, True)
        value_310 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_306, value_309, True)
        value_311 = local_t2p_l4107_f3efcf7733_65
        value_312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_313 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_311, value_312, True)
        value_314 = local_t2p_l4108_5a8e364a50_67
        value_315 = local_t2p_l4107_f3efcf7733_65
        value_316 = _Cell(value_315)
        def value_317(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_1861____ee108e5890(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_318 = capture0._value if not capture0._state else capture0.get()
                value_319 = _Cell(value_318)
                return value_317(value_319)
            return _Function(unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_1861____ee108e5890, invoke, clone, state._function_code(unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_1861____ee108e5890), (state, capture0,))
        value_320 = value_317(value_316)
        value_321 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "isIOSWebKit", 0.0, "()=>{if(_isIOSResult!==void 0)return _isIOSResult;if(typeof navigator===`undefined`)return _isIOSResult=false;if(/iP(hone|od|ad)/.test(navigator.userAgent))return _isIOSResult=true;const mtp=navigator.maxTouchPoints;return _isIOSResult=navigator.platform===`MacIntel`&&mtp!==void 0&&mtp>0}", False, True, value_320, True)
        value_322 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_314, value_321, True)
        value_323 = local_t2p_l4109_22995f6435_69
        value_324 = local_t2p_l4107_f3efcf7733_65
        value_325 = _Cell(value_324)
        def value_326(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_2184____74327b5010(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_327 = capture0._value if not capture0._state else capture0.get()
                value_328 = _Cell(value_327)
                return value_326(value_328)
            return _Function(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_2184____74327b5010, invoke, clone, state._function_code(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_2184____74327b5010), (state, capture0,))
        value_329 = value_326(value_325)
        value_330 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "_resetIOSDetectionForTests", 0.0, "()=>{_isIOSResult=void 0}", False, True, value_329, True)
        value_331 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_323, value_330, True)
        value_332 = local_t2p_l4110_f551861b4f_71
        def value_333():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_2224____6d2f2c6637(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_333()
            return _Function(unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_2224____6d2f2c6637, invoke, clone, state._function_code(unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_2224____6d2f2c6637), (state, ))
        value_334 = value_333()
        value_335 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "getRect", 1.0, "element=>{const{offsetWidth,offsetHeight}=element;return{width:offsetWidth,height:offsetHeight}}", False, True, value_334, True)
        value_336 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_332, value_335, True)
        value_337 = local_t2p_l4111_7483a19298_73
        def value_338():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_2347____3e8e596c0d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_338()
            return _Function(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_2347____3e8e596c0d, invoke, clone, state._function_code(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_2347____3e8e596c0d), (state, ))
        value_339 = value_338()
        value_340 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "defaultKeyExtractor", 1.0, "index=>index", False, True, value_339, True)
        value_341 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_337, value_340, True)
        value_342 = local_t2p_l4112_7305eacbac_75
        def value_343():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_2388____3f003de0b9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_343()
            return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_2388____3f003de0b9, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_2388____3f003de0b9), (state, ))
        value_344 = value_343()
        value_345 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "defaultRangeExtractor", 1.0, "range=>{const start=Math.max(range.startIndex-range.overscan,0);const len=Math.min(range.endIndex+range.overscan,range.count-1)-start+1;const arr=new Array(len);for(let i=0;i<len;i++)arr[i]=start+i;return arr}", False, True, value_344, True)
        value_346 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_342, value_345, True)
        value_347 = local_t2p_l4113_f7281a916c_77
        value_348 = local_t2p_l4110_f551861b4f_71
        value_349 = _Cell(value_348)
        def value_350(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_2623____e7d53b5a01(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_351 = capture0._value if not capture0._state else capture0.get()
                value_352 = _Cell(value_351)
                return value_350(value_352)
            return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_2623____e7d53b5a01, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_2623____e7d53b5a01), (state, capture0,))
        value_353 = value_350(value_349)
        value_354 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "observeElementRect", 2.0, "(instance,cb)=>{const element=instance.scrollElement;if(!element)return;const targetWindow=instance.targetWindow;if(!targetWindow)return;const handler=rect=>{const{width,height}=rect;cb({width:Math.round(width),height:Math.round(height)})};handler(getRect(element));if(!targetWindow.ResizeObserver)return()=>{};const observer=new targetWindow.ResizeObserver(entries=>{const run=()=>{const entry=entries[0];if(entry==null?void 0:entry.borderBoxSize){const box=entry.borderBoxSize[0];if(box){handler({width:box.inlineSize,height:box.blockSize});return}}handler(getRect(element))};instance.options.useAnimationFrameWithResizeObserver?requestAnimationFrame(run):run()});observer.observe(element,{box:`border-box`});return()=>{observer.unobserve(element)}}", False, True, value_353, True)
        value_355 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_347, value_354, True)
        value_356 = local_t2p_l4114_4c8fe9d139_79
        value_357 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l4139_2f7d79d12c_357 = value_357
        value_359 = local_t2p_l4139_2f7d79d12c_357
        value_360 = True
        value_361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_360,))
        value_362 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_359, "passive", value_361, True)
        value_363 = local_t2p_l4139_2f7d79d12c_357
        value_364 = value_363
        value_365 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_356, value_364, True)
        value_366 = local_t2p_l4115_3b35d9eb44_81
        value_367 = local_t2p_l4114_4c8fe9d139_79
        value_368 = _Cell(value_367)
        def value_369(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_3444____5e19137510(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_370 = capture0._value if not capture0._state else capture0.get()
                value_371 = _Cell(value_370)
                return value_369(value_371)
            return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_3444____5e19137510, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_3444____5e19137510), (state, capture0,))
        value_372 = value_369(value_368)
        value_373 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "observeWindowRect", 2.0, "(instance,cb)=>{const element=instance.scrollElement;if(!element)return;const handler=()=>{cb({width:element.innerWidth,height:element.innerHeight})};handler();element.addEventListener(`resize`,handler,addEventListenerOptions);return()=>{element.removeEventListener(`resize`,handler)}}", False, True, value_372, True)
        value_374 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_366, value_373, True)
        value_375 = local_t2p_l4116_074f872b18_83
        value_376 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, "window", True, True)
        value_377 = value_376
        value_378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_377,))
        value_379 = _Cell(value_378)
        value_380 = "undefined"
        value_381 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_380,))
        value_382 = _Cell(value_381)
        value_383 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_379, value_382)
        value_384 = value_383
        value_385 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_384,))
        value_386 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_385, True)
        if value_386:
            value_388 = True
            value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_388,))
            value_387 = value_389
        else:
            value_390 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "window", True, True)
            value_391 = "onscrollend"
            value_392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_391,))
            value_393 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_390, value_392, True)
            value_394 = value_393
            value_395 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_394,))
            value_387 = value_395
        value_396 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_375, value_387, True)
        value_397 = local_t2p_l4117_3188006b9f_85
        value_398 = local_t2p_l4106_b6111ee578_63
        value_399 = _Cell(value_398)
        value_400 = local_t2p_l4114_4c8fe9d139_79
        value_401 = _Cell(value_400)
        value_402 = local_t2p_l4116_074f872b18_83
        value_403 = _Cell(value_402)
        def value_404(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_3829____68e16d9893(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_405 = capture0._value if not capture0._state else capture0.get()
                value_406 = _Cell(value_405)
                value_407 = capture1._value if not capture1._state else capture1.get()
                value_408 = _Cell(value_407)
                value_409 = capture2._value if not capture2._state else capture2.get()
                value_410 = _Cell(value_409)
                return value_404(value_406, value_408, value_410)
            return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_3829____68e16d9893, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_3829____68e16d9893), (state, capture0, capture1, capture2,))
        value_411 = value_404(value_399, value_401, value_403)
        value_412 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "observeOffset", 3.0, "(instance,cb,readOffset)=>{const element=instance.scrollElement;if(!element)return;const targetWindow=instance.targetWindow;if(!targetWindow)return;const registerScrollendEvent=instance.options.useScrollendEvent&&supportsScrollend;let offset=0;const fallback=registerScrollendEvent?null:debounce(targetWindow,()=>cb(offset,false),instance.options.isScrollingResetDelay);const createHandler=isScrolling=>()=>{offset=readOffset(element);fallback?.();cb(offset,isScrolling)};const handler=createHandler(true);const endHandler=createHandler(false);element.addEventListener(`scroll`,handler,addEventListenerOptions);if(registerScrollendEvent)element.addEventListener(`scrollend`,endHandler,addEventListenerOptions);return()=>{element.removeEventListener(`scroll`,handler);if(registerScrollendEvent)element.removeEventListener(`scrollend`,endHandler);fallback?.cancel()}}", False, True, value_411, True)
        value_413 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_397, value_412, True)
        value_414 = local_t2p_l4118_82e8a6ae5a_87
        value_415 = local_t2p_l4117_3188006b9f_85
        value_416 = _Cell(value_415)
        def value_417(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_4722____2465485266(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_418 = capture0._value if not capture0._state else capture0.get()
                value_419 = _Cell(value_418)
                return value_417(value_419)
            return _Function(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_4722____2465485266, invoke, clone, state._function_code(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_4722____2465485266), (state, capture0,))
        value_420 = value_417(value_416)
        value_421 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "observeElementOffset", 2.0, "(instance,cb)=>observeOffset(instance,cb,el=>{const{horizontal,isRtl}=instance.options;return horizontal?el.scrollLeft*(isRtl&&-1||1):el.scrollTop})", False, True, value_420, True)
        value_422 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_414, value_421, True)
        value_423 = local_t2p_l4119_433d2e3278_89
        value_424 = local_t2p_l4117_3188006b9f_85
        value_425 = _Cell(value_424)
        def value_426(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_4897____f1d4c0624f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_427 = capture0._value if not capture0._state else capture0.get()
                value_428 = _Cell(value_427)
                return value_426(value_428)
            return _Function(unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_4897____f1d4c0624f, invoke, clone, state._function_code(unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_call_4897____f1d4c0624f), (state, capture0,))
        value_429 = value_426(value_425)
        value_430 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "observeWindowOffset", 2.0, "(instance,cb)=>observeOffset(instance,cb,win=>instance.options.horizontal?win.scrollX:win.scrollY)", False, True, value_429, True)
        value_431 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_423, value_430, True)
        value_432 = local_t2p_l4120_7a046de6a2_91
        def value_433():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_5017____6dec66f5c3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_433()
            return _Function(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_5017____6dec66f5c3, invoke, clone, state._function_code(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_5017____6dec66f5c3), (state, ))
        value_434 = value_433()
        value_435 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "measureElement", 3.0, "(element,entry,instance)=>{if(instance.options.useCachedMeasurements){const index=instance.indexFromElement(element);const key=instance.options.getItemKey(index);return instance.itemSizeCache.get(key)??instance.options.estimateSize(index)}if(entry==null?void 0:entry.borderBoxSize){const box=entry.borderBoxSize[0];if(box)return Math.round(box[instance.options.horizontal?`inlineSize`:`blockSize`])}if(!entry){const index=instance.indexFromElement(element);const key=instance.options.getItemKey(index);const cachedSize=instance.itemSizeCache.get(key);if(cachedSize!==void 0)return cachedSize}return element[instance.options.horizontal?`offsetWidth`:`offsetHeight`]}", False, True, value_434, True)
        value_436 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_432, value_435, True)
        value_437 = local_t2p_l4121_d223039a50_93
        def value_438():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_5711____5f5fb33eca(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_438()
            return _Function(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_5711____5f5fb33eca, invoke, clone, state._function_code(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_5711____5f5fb33eca), (state, ))
        value_439 = value_438()
        value_440 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "scrollWithAdjustments", 3.0, "(offset,{adjustments=0,behavior},instance)=>{var _a,_b;(_b=(_a=instance.scrollElement)==null?void 0:_a.scrollTo)==null||_b.call(_a,{[instance.options.horizontal?`left`:`top`]:offset+adjustments,behavior})}", False, True, value_439, True)
        value_441 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_437, value_440, True)
        value_442 = local_t2p_l4122_5101f5d3d0_95
        value_443 = local_t2p_l4121_d223039a50_93
        value_444 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_443, True)
        value_445 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_442, value_444, True)
        value_446 = local_t2p_l4123_e08087cbf6_97
        value_447 = local_t2p_l4121_d223039a50_93
        value_448 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_447, True)
        value_449 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_446, value_448, True)
        value_450 = local_t2p_l4124_75a8497273_99
        value_451 = local_t2p_l4092_187b056738_5
        value_452 = local_t2p_l4093_716d0c82fd_10
        value_453 = local_t2p_l4094_fe32f84f97_15
        value_454 = local_t2p_l4105_1cdad312a3_61
        value_455 = local_t2p_l4108_5a8e364a50_67
        value_456 = local_t2p_l4111_7483a19298_73
        value_457 = local_t2p_l4112_7305eacbac_75
        value_458 = local_t2p_l4114_4c8fe9d139_79
        value_459 = local_t2p_l4120_7a046de6a2_91
        value_460 = local_t2p_l4125_91372ee6be_104
        value_461 = local_t2p_l4096_d157624db5_25
        value_462 = unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_class_expres_7239f5bcef(state, value_451, value_452, value_453, value_454, value_455, value_456, value_457, value_458, value_459, value_460, value_461, True)
        value_463 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_450, value_462, True)
        value_464 = local_t2p_l4125_91372ee6be_104
        def value_465():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_30073___905e36d4d5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_465()
            return _Function(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_30073___905e36d4d5, invoke, clone, state._function_code(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_30073___905e36d4d5), (state, ))
        value_466 = value_465()
        value_467 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "findNearestBinarySearch", 4.0, "(low,high,getCurrentValue,value)=>{while(low<=high){const middle=(low+high)/2|0;const currentValue=getCurrentValue(middle);if(currentValue<value)low=middle+1;else if(currentValue>value)high=middle-1;else return middle}if(low>0)return low-1;else return 0}", False, True, value_466, True)
        value_468 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_464, value_467, True)
        value_469 = local_t2p_l4126_930318b9f3_106
        value_470 = local_t2p_l4102_783f73f994_55
        value_471 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_470, True)
        local_t2p_l4140_381be2339f_471 = value_471
        value_473 = local_t2p_l4140_381be2339f_471
        value_474 = "n"
        value_475 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_474,))
        value_476 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_473, value_475, True)
        local_t2p_l4141_0e4760964c_476 = value_476
        value_478 = local_t2p_l4140_381be2339f_471
        value_479 = local_t2p_l4141_0e4760964c_476
        value_480 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_478, value_479, True)
        local_t2p_l4142_3cbdb2ed28_480 = value_480
        value_482 = local_t2p_l4142_3cbdb2ed28_480
        value_483 = local_t2p_l4140_381be2339f_471
        value_484 = local_t2p_l4141_0e4760964c_476
        value_485 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l4143_43b65b1995_485 = value_485
        value_487 = local_t2p_l4143_43b65b1995_485
        value_488 = local_t2p_l4124_75a8497273_99
        value_489 = _Cell(value_488)
        def value_490(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_31927___fd4cd687da(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_491 = capture0._value if not capture0._state else capture0.get()
                value_492 = _Cell(value_491)
                return value_490(value_492)
            return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_31927___fd4cd687da, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_31927___fd4cd687da), (state, capture0,))
        value_493 = value_490(value_489)
        value_494 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "Virtualizer", 0.0, "()=>Virtualizer", False, True, value_493, True)
        value_495 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_487, "Virtualizer", value_494, True)
        value_496 = local_t2p_l4143_43b65b1995_485
        value_497 = local_t2p_l4109_22995f6435_69
        value_498 = _Cell(value_497)
        def value_499(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_31970___301b9745c0(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_500 = capture0._value if not capture0._state else capture0.get()
                value_501 = _Cell(value_500)
                return value_499(value_501)
            return _Function(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_31970___301b9745c0, invoke, clone, state._function_code(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_31970___301b9745c0), (state, capture0,))
        value_502 = value_499(value_498)
        value_503 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "_resetIOSDetectionForTests", 0.0, "()=>_resetIOSDetectionForTests", False, True, value_502, True)
        value_504 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_496, "_resetIOSDetectionForTests", value_503, True)
        value_505 = local_t2p_l4143_43b65b1995_485
        value_506 = local_t2p_l4105_1cdad312a3_61
        value_507 = _Cell(value_506)
        def value_508(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_32013___3106cfa222(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_509 = capture0._value if not capture0._state else capture0.get()
                value_510 = _Cell(value_509)
                return value_508(value_510)
            return _Function(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_32013___3106cfa222, invoke, clone, state._function_code(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_32013___3106cfa222), (state, capture0,))
        value_511 = value_508(value_507)
        value_512 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "approxEqual", 0.0, "()=>approxEqual", False, True, value_511, True)
        value_513 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_505, "approxEqual", value_512, True)
        value_514 = local_t2p_l4143_43b65b1995_485
        value_515 = local_t2p_l4106_b6111ee578_63
        value_516 = _Cell(value_515)
        def value_517(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_32038___2c770f6181(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_518 = capture0._value if not capture0._state else capture0.get()
                value_519 = _Cell(value_518)
                return value_517(value_519)
            return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_32038___2c770f6181, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_32038___2c770f6181), (state, capture0,))
        value_520 = value_517(value_516)
        value_521 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "debounce", 0.0, "()=>debounce", False, True, value_520, True)
        value_522 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_514, "debounce", value_521, True)
        value_523 = local_t2p_l4143_43b65b1995_485
        value_524 = local_t2p_l4111_7483a19298_73
        value_525 = _Cell(value_524)
        def value_526(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_32071___60f5ac9e7e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_527 = capture0._value if not capture0._state else capture0.get()
                value_528 = _Cell(value_527)
                return value_526(value_528)
            return _Function(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_32071___60f5ac9e7e, invoke, clone, state._function_code(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_32071___60f5ac9e7e), (state, capture0,))
        value_529 = value_526(value_525)
        value_530 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "defaultKeyExtractor", 0.0, "()=>defaultKeyExtractor", False, True, value_529, True)
        value_531 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_523, "defaultKeyExtractor", value_530, True)
        value_532 = local_t2p_l4143_43b65b1995_485
        value_533 = local_t2p_l4112_7305eacbac_75
        value_534 = _Cell(value_533)
        def value_535(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_32117___b604c8ae99(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_536 = capture0._value if not capture0._state else capture0.get()
                value_537 = _Cell(value_536)
                return value_535(value_537)
            return _Function(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_32117___b604c8ae99, invoke, clone, state._function_code(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_32117___b604c8ae99), (state, capture0,))
        value_538 = value_535(value_534)
        value_539 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "defaultRangeExtractor", 0.0, "()=>defaultRangeExtractor", False, True, value_538, True)
        value_540 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_532, "defaultRangeExtractor", value_539, True)
        value_541 = local_t2p_l4143_43b65b1995_485
        value_542 = local_t2p_l4123_e08087cbf6_97
        value_543 = _Cell(value_542)
        def value_544(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_chunk_react_virtual_mjs_t2p_call_32157___132c237223(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_545 = capture0._value if not capture0._state else capture0.get()
                value_546 = _Cell(value_545)
                return value_544(value_546)
            return _Function(fn_chunk_react_virtual_mjs_t2p_call_32157___132c237223, invoke, clone, state._function_code(fn_chunk_react_virtual_mjs_t2p_call_32157___132c237223), (state, capture0,))
        value_547 = value_544(value_543)
        value_548 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "elementScroll", 0.0, "()=>elementScroll", False, True, value_547, True)
        value_549 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_541, "elementScroll", value_548, True)
        value_550 = local_t2p_l4143_43b65b1995_485
        value_551 = local_t2p_l4120_7a046de6a2_91
        value_552 = _Cell(value_551)
        def value_553(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_32190___207950cb95(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_554 = capture0._value if not capture0._state else capture0.get()
                value_555 = _Cell(value_554)
                return value_553(value_555)
            return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_32190___207950cb95, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_32190___207950cb95), (state, capture0,))
        value_556 = value_553(value_552)
        value_557 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "measureElement", 0.0, "()=>measureElement", False, True, value_556, True)
        value_558 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_550, "measureElement", value_557, True)
        value_559 = local_t2p_l4143_43b65b1995_485
        value_560 = local_t2p_l4093_716d0c82fd_10
        value_561 = _Cell(value_560)
        def value_562(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_32214___0f62c80b59(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_563 = capture0._value if not capture0._state else capture0.get()
                value_564 = _Cell(value_563)
                return value_562(value_564)
            return _Function(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_32214___0f62c80b59, invoke, clone, state._function_code(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_32214___0f62c80b59), (state, capture0,))
        value_565 = value_562(value_561)
        value_566 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "memo", 0.0, "()=>memo", False, True, value_565, True)
        value_567 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_559, "memo", value_566, True)
        value_568 = local_t2p_l4143_43b65b1995_485
        value_569 = local_t2p_l4094_fe32f84f97_15
        value_570 = _Cell(value_569)
        def value_571(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_32236___2eb8a65bef(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_572 = capture0._value if not capture0._state else capture0.get()
                value_573 = _Cell(value_572)
                return value_571(value_573)
            return _Function(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_32236___2eb8a65bef, invoke, clone, state._function_code(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_32236___2eb8a65bef), (state, capture0,))
        value_574 = value_571(value_570)
        value_575 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "notUndefined", 0.0, "()=>notUndefined", False, True, value_574, True)
        value_576 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_568, "notUndefined", value_575, True)
        value_577 = local_t2p_l4143_43b65b1995_485
        value_578 = local_t2p_l4118_82e8a6ae5a_87
        value_579 = _Cell(value_578)
        def value_580(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_32274___ae458778f0(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_581 = capture0._value if not capture0._state else capture0.get()
                value_582 = _Cell(value_581)
                return value_580(value_582)
            return _Function(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_32274___ae458778f0, invoke, clone, state._function_code(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_32274___ae458778f0), (state, capture0,))
        value_583 = value_580(value_579)
        value_584 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "observeElementOffset", 0.0, "()=>observeElementOffset", False, True, value_583, True)
        value_585 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_577, "observeElementOffset", value_584, True)
        value_586 = local_t2p_l4143_43b65b1995_485
        value_587 = local_t2p_l4113_f7281a916c_77
        value_588 = _Cell(value_587)
        def value_589(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_32318___3155d40d2f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_590 = capture0._value if not capture0._state else capture0.get()
                value_591 = _Cell(value_590)
                return value_589(value_591)
            return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_32318___3155d40d2f, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_32318___3155d40d2f), (state, capture0,))
        value_592 = value_589(value_588)
        value_593 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "observeElementRect", 0.0, "()=>observeElementRect", False, True, value_592, True)
        value_594 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_586, "observeElementRect", value_593, True)
        value_595 = local_t2p_l4143_43b65b1995_485
        value_596 = local_t2p_l4119_433d2e3278_89
        value_597 = _Cell(value_596)
        def value_598(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_32361___8ba47185ab(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_599 = capture0._value if not capture0._state else capture0.get()
                value_600 = _Cell(value_599)
                return value_598(value_600)
            return _Function(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_32361___8ba47185ab, invoke, clone, state._function_code(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_32361___8ba47185ab), (state, capture0,))
        value_601 = value_598(value_597)
        value_602 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "observeWindowOffset", 0.0, "()=>observeWindowOffset", False, True, value_601, True)
        value_603 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_595, "observeWindowOffset", value_602, True)
        value_604 = local_t2p_l4143_43b65b1995_485
        value_605 = local_t2p_l4115_3b35d9eb44_81
        value_606 = _Cell(value_605)
        def value_607(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_32403___534dfe5620(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_608 = capture0._value if not capture0._state else capture0.get()
                value_609 = _Cell(value_608)
                return value_607(value_609)
            return _Function(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_32403___534dfe5620, invoke, clone, state._function_code(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_32403___534dfe5620), (state, capture0,))
        value_610 = value_607(value_606)
        value_611 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "observeWindowRect", 0.0, "()=>observeWindowRect", False, True, value_610, True)
        value_612 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_604, "observeWindowRect", value_611, True)
        value_613 = local_t2p_l4143_43b65b1995_485
        value_614 = local_t2p_l4098_dcc7a6d101_35
        value_615 = _Cell(value_614)
        def value_616(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_32440___8a8617bc4d(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_617 = capture0._value if not capture0._state else capture0.get()
                value_618 = _Cell(value_617)
                return value_616(value_618)
            return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_32440___8a8617bc4d, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_32440___8a8617bc4d), (state, capture0,))
        value_619 = value_616(value_615)
        value_620 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "useVirtualizer", 0.0, "()=>useVirtualizer", False, True, value_619, True)
        value_621 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_613, "useVirtualizer", value_620, True)
        value_622 = local_t2p_l4143_43b65b1995_485
        value_623 = local_t2p_l4099_55d2254279_40
        value_624 = _Cell(value_623)
        def value_625(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_32480___1ae19366f4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_626 = capture0._value if not capture0._state else capture0.get()
                value_627 = _Cell(value_626)
                return value_625(value_627)
            return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_32480___1ae19366f4, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_32480___1ae19366f4), (state, capture0,))
        value_628 = value_625(value_624)
        value_629 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "useWindowVirtualizer", 0.0, "()=>useWindowVirtualizer", False, True, value_628, True)
        value_630 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_622, "useWindowVirtualizer", value_629, True)
        value_631 = local_t2p_l4143_43b65b1995_485
        value_632 = local_t2p_l4122_5101f5d3d0_95
        value_633 = _Cell(value_632)
        def value_634(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_32518___8949d6acb9(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_635 = capture0._value if not capture0._state else capture0.get()
                value_636 = _Cell(value_635)
                return value_634(value_636)
            return _Function(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_32518___8949d6acb9, invoke, clone, state._function_code(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_32518___8949d6acb9), (state, capture0,))
        value_637 = value_634(value_633)
        value_638 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "windowScroll", 0.0, "()=>windowScroll", False, True, value_637, True)
        value_639 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_631, "windowScroll", value_638, True)
        value_640 = local_t2p_l4143_43b65b1995_485
        value_641 = value_640
        value_642 = _Cell(value_641)
        value_643 = _Vector([value_642], 1)
        local_t2p_l4144_a925c78a45_643 = _Cell(value_643)
        value_645 = local_t2p_l4144_a925c78a45_643
        value_646 = value_645
        value_647 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_482, value_483, value_484, value_646, True)
        value_648 = value_647
        value_649 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_469, value_648, True)
        value_650 = local_t2p_l4127_6c655f8061_111
        value_651 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, "document", True, True)
        value_652 = value_651
        value_653 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_652,))
        value_654 = "undefined"
        value_655 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_654,))
        value_656 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_653, value_655, True)
        value_657 = not (value_656)
        value_658 = value_657
        value_659 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_658,))
        value_660 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_659, True)
        if value_660:
            value_662 = local_t2p_l4103_34a4e98ec9_57
            value_663 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_662, True)
            value_664 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_663, "useLayoutEffect", True)
            value_661 = value_664
        else:
            value_665 = local_t2p_l4103_34a4e98ec9_57
            value_666 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_665, True)
            value_667 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_666, "useEffect", True)
            value_661 = value_667
        value_668 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_650, value_661, True)
        value_669 = local_t2p_l4128_8377bd7df0_113
        value_670 = local_t2p_l4126_930318b9f3_106
        value_671 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_670, True)
        value_672 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_669, value_671, True)
        value_673 = local_t2p_l4100_d643e3f5d9_45
        value_674 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_673, True)
        local_t2p_l4145_8b0ffa2aab_674 = value_674
        value_676 = "exports"
        value_677 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_676,))
        local_t2p_l4146_65b59192b6_677 = value_677
        value_679 = local_t2p_l4128_8377bd7df0_113
        value_680 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_679, True)
        local_t2p_l4147_15515b1cc0_680 = value_680
        value_682 = local_t2p_l4145_8b0ffa2aab_674
        value_683 = local_t2p_l4146_65b59192b6_677
        value_684 = local_t2p_l4147_15515b1cc0_680
        value_685 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_682, value_683, value_684, True, True)
        value_686 = local_t2p_l4147_15515b1cc0_680
        value_687 = value_686
        value_688 = value_687
        value_689 = local_t2p_l4100_d643e3f5d9_45
        value_690 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_689, True)
        value_691 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_690, "exports", True)
        return value_691
        value_692 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_692
        return None
    except _Return as returned:
        return returned.value
