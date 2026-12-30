# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_mjs_t2p_top_1____dff999696c = False
def fn_chunk_react_mjs_t2p_top_1____dff999696c(state) -> None:
    "Generated function: fn_chunk_react_mjs_t2p_top_1____dff999696c"
    global _linked_fn_chunk_react_mjs_t2p_top_1____dff999696c, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_a50ec028897b, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_top_1____dff999696c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_a as unit_a50ec028897b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_top_1____dff999696c = True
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
        value_23 = "client.react.js"
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_22, "chunk", value_24, True)
        value_26 = local_t2p_l4_683efe3e44_16
        value_27 = "./client.rolldown-runtime.js"
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_29], 1)
        local_t2p_l5_b0cb50bf84_30 = _Cell(value_30)
        value_32 = local_t2p_l5_b0cb50bf84_30
        value_33 = value_32
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_33, True)
        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_26, "deps", value_34, True)
        value_36 = local_t2p_l4_683efe3e44_16
        def value_37():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a50ec028897b.fn_chunk_react_mjs_t2p_call_139____5923d6ab3f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_37()
            return _Function(unit_a50ec028897b.fn_chunk_react_mjs_t2p_call_139____5923d6ab3f, invoke, clone, state._function_code(unit_a50ec028897b.fn_chunk_react_mjs_t2p_call_139____5923d6ab3f), (state, ))
        value_38 = value_37()
        value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "factory", 1.0, "require=>{var module={exports:{}};var exports=module.exports;const require_rolldown_runtime=require(\"./client.rolldown-runtime.js\");\n/**\n* @license React\n* react.production.js\n*\n* Copyright (c) Meta Platforms, Inc. and affiliates.\n*\n* This source code is licensed under the MIT license found in the\n* LICENSE file in the root directory of this source tree.\n*/\nvar require_react_production=require_rolldown_runtime.t((exports=>{var REACT_ELEMENT_TYPE=Symbol.for(`react.transitional.element`),REACT_PORTAL_TYPE=Symbol.for(`react.portal`),REACT_FRAGMENT_TYPE=Symbol.for(`react.fragment`),REACT_STRICT_MODE_TYPE=Symbol.for(`react.strict_mode`),REACT_PROFILER_TYPE=Symbol.for(`react.profiler`),REACT_CONSUMER_TYPE=Symbol.for(`react.consumer`),REACT_CONTEXT_TYPE=Symbol.for(`react.context`),REACT_FORWARD_REF_TYPE=Symbol.for(`react.forward_ref`),REACT_SUSPENSE_TYPE=Symbol.for(`react.suspense`),REACT_MEMO_TYPE=Symbol.for(`react.memo`),REACT_LAZY_TYPE=Symbol.for(`react.lazy`),REACT_ACTIVITY_TYPE=Symbol.for(`react.activity`),REACT_VIEW_TRANSITION_TYPE=Symbol.for(`react.view_transition`),MAYBE_ITERATOR_SYMBOL=Symbol.iterator;function getIteratorFn(maybeIterable){if(null===maybeIterable||`object`!==typeof maybeIterable)return null;maybeIterable=MAYBE_ITERATOR_SYMBOL&&maybeIterable[MAYBE_ITERATOR_SYMBOL]||maybeIterable[`@@iterator`];return`function`===typeof maybeIterable?maybeIterable:null}var ReactNoopUpdateQueue={isMounted:function(){return!1},enqueueForceUpdate:function(){},enqueueReplaceState:function(){},enqueueSetState:function(){}},assign=Object.assign,emptyObject={};function Component(props,context,updater){this.props=props;this.context=context;this.refs=emptyObject;this.updater=updater||ReactNoopUpdateQueue}Component.prototype.isReactComponent={};Component.prototype.setState=function(partialState,callback){if(`object`!==typeof partialState&&`function`!==typeof partialState&&null!=partialState)throw Error(`takes an object of state variables to update or a function which returns an object of state variables.`);this.updater.enqueueSetState(this,partialState,callback,`setState`)};Component.prototype.forceUpdate=function(callback){this.updater.enqueueForceUpdate(this,callback,`forceUpdate`)};function ComponentDummy(){}ComponentDummy.prototype=Component.prototype;function PureComponent(props,context,updater){this.props=props;this.context=context;this.refs=emptyObject;this.updater=updater||ReactNoopUpdateQueue}var pureComponentPrototype=PureComponent.prototype=new ComponentDummy;pureComponentPrototype.constructor=PureComponent;assign(pureComponentPrototype,Component.prototype);pureComponentPrototype.isPureReactComponent=!0;var isArrayImpl=Array.isArray;function noop(){}var ReactSharedInternals={H:null,A:null,T:null,S:null},hasOwnProperty=Object.prototype.hasOwnProperty;function ReactElement(type,key,props){var refProp=props.ref;return{$$typeof:REACT_ELEMENT_TYPE,type,key,ref:void 0!==refProp?refProp:null,props}}function cloneAndReplaceKey(oldElement,newKey){return ReactElement(oldElement.type,newKey,oldElement.props)}function isValidElement(object){return`object`===typeof object&&null!==object&&object.$$typeof===REACT_ELEMENT_TYPE}function escape(key){var escaperLookup={\"=\":`=0`,\":\":`=2`};return`$`+key.replace(/[=:]/g,function(match){return escaperLookup[match]})}var userProvidedKeyEscapeRegex=/\\/+/g;function getElementKey(element,index){return`object`===typeof element&&null!==element&&null!=element.key?escape(``+element.key):index.toString(36)}function resolveThenable(thenable){switch(thenable.status){case`fulfilled`:return thenable.value;case`rejected`:throw thenable.reason;default:switch(`string`===typeof thenable.status?thenable.then(noop,noop):(thenable.status=`pending`,thenable.then(function(fulfilledValue){`pending`===thenable.status&&(thenable.status=`fulfilled`,thenable.value=fulfilledValue)},function(error){`pending`===thenable.status&&(thenable.status=`rejected`,thenable.reason=error)})),thenable.status){case`fulfilled`:return thenable.value;case`rejected`:throw thenable.reason}}throw thenable}function mapIntoArray(children,array,escapedPrefix,nameSoFar,callback){var type=typeof children;if(`undefined`===type||`boolean`===type)children=null;var invokeCallback=!1;if(null===children)invokeCallback=!0;else switch(type){case`bigint`:case`string`:case`number`:invokeCallback=!0;break;case`object`:switch(children.$$typeof){case REACT_ELEMENT_TYPE:case REACT_PORTAL_TYPE:invokeCallback=!0;break;case REACT_LAZY_TYPE:return invokeCallback=children._init,mapIntoArray(invokeCallback(children._payload),array,escapedPrefix,nameSoFar,callback)}}if(invokeCallback)return callback=callback(children),invokeCallback=``===nameSoFar?`.`+getElementKey(children,0):nameSoFar,isArrayImpl(callback)?(escapedPrefix=``,null!=invokeCallback&&(escapedPrefix=invokeCallback.replace(userProvidedKeyEscapeRegex,`$&/`)+`/`),mapIntoArray(callback,array,escapedPrefix,``,function(c){return c})):null!=callback&&(isValidElement(callback)&&(callback=cloneAndReplaceKey(callback,escapedPrefix+(null==callback.key||children&&children.key===callback.key?``:(``+callback.key).replace(userProvidedKeyEscapeRegex,`$&/`)+`/`)+invokeCallback)),array.push(callback)),1;invokeCallback=0;var nextNamePrefix=``===nameSoFar?`.`:nameSoFar+`:`;if(isArrayImpl(children))for(var i=0;i<children.length;i++)nameSoFar=children[i],type=nextNamePrefix+getElementKey(nameSoFar,i),invokeCallback+=mapIntoArray(nameSoFar,array,escapedPrefix,type,callback);else if(i=getIteratorFn(children),`function`===typeof i)for(children=i.call(children),i=0;!(nameSoFar=children.next()).done;)nameSoFar=nameSoFar.value,type=nextNamePrefix+getElementKey(nameSoFar,i++),invokeCallback+=mapIntoArray(nameSoFar,array,escapedPrefix,type,callback);else if(`object`===type){if(`function`===typeof children.then)return mapIntoArray(resolveThenable(children),array,escapedPrefix,nameSoFar,callback);array=String(children);throw Error(`Objects are not valid as a React child (found: `+(`[object Object]`===array?`object with keys {`+Object.keys(children).join(`, `)+`}`:array)+`). If you meant to render a collection of children, use an array instead.`)}return invokeCallback}function mapChildren(children,func,context){if(null==children)return children;var result=[],count=0;mapIntoArray(children,result,``,``,function(child){return func.call(context,child,count++)});return result}function lazyInitializer(payload){if(-1===payload._status){var ctor=payload._result,thenable=ctor();thenable.then(function(moduleObject){if(0===payload._status||-1===payload._status)payload._status=1,payload._result=moduleObject,void 0===thenable.status&&(thenable.status=`fulfilled`,thenable.value=moduleObject)},function(error){if(0===payload._status||-1===payload._status)payload._status=2,payload._result=error,void 0===thenable.status&&(thenable.status=`rejected`,thenable.reason=error)});-1===payload._status&&(payload._status=0,payload._result=thenable)}if(1===payload._status)return payload._result.default;throw payload._result}var reportGlobalError=`function`===typeof reportError?reportError:function(error){if(`object`===typeof window&&`function`===typeof window.ErrorEvent){var event=new window.ErrorEvent(`error`,{bubbles:!0,cancelable:!0,message:`object`===typeof error&&null!==error&&`string`===typeof error.message?String(error.message):String(error),error});if(!window.dispatchEvent(event))return}else if(`object`===typeof process&&`function`===typeof process.emit){process.emit(`uncaughtException`,error);return}console.error(error)};function startTransition(scope){var prevTransition=ReactSharedInternals.T,currentTransition={};currentTransition.types=null!==prevTransition?prevTransition.types:null;ReactSharedInternals.T=currentTransition;try{var returnValue=scope(),onStartTransitionFinish=ReactSharedInternals.S;null!==onStartTransitionFinish&&onStartTransitionFinish(currentTransition,returnValue);`object`===typeof returnValue&&null!==returnValue&&`function`===typeof returnValue.then&&returnValue.then(noop,reportGlobalError)}catch(error){reportGlobalError(error)}finally{null!==prevTransition&&null!==currentTransition.types&&(prevTransition.types=currentTransition.types),ReactSharedInternals.T=prevTransition}}function addTransitionType(type){var transition=ReactSharedInternals.T;if(null!==transition){var transitionTypes=transition.types;null===transitionTypes?transition.types=[type]:-1===transitionTypes.indexOf(type)&&transitionTypes.push(type)}else startTransition(addTransitionType.bind(null,type))}var Children={map:mapChildren,forEach:function(children,forEachFunc,forEachContext){mapChildren(children,function(){forEachFunc.apply(this,arguments)},forEachContext)},count:function(children){var n=0;mapChildren(children,function(){n++});return n},toArray:function(children){return mapChildren(children,function(child){return child})||[]},only:function(children){if(!isValidElement(children))throw Error(`React.Children.only expected to receive a single React element child.`);return children}};exports.Activity=REACT_ACTIVITY_TYPE;exports.Children=Children;exports.Component=Component;exports.Fragment=REACT_FRAGMENT_TYPE;exports.Profiler=REACT_PROFILER_TYPE;exports.PureComponent=PureComponent;exports.StrictMode=REACT_STRICT_MODE_TYPE;exports.Suspense=REACT_SUSPENSE_TYPE;exports.ViewTransition=REACT_VIEW_TRANSITION_TYPE;exports.__CLIENT_INTERNALS_DO_NOT_USE_OR_WARN_USERS_THEY_CANNOT_UPGRADE=ReactSharedInternals;exports.__COMPILER_RUNTIME={__proto__:null,c:function(size){return ReactSharedInternals.H.useMemoCache(size)}};exports.addTransitionType=addTransitionType;exports.cache=function(fn){return function(){return fn.apply(null,arguments)}};exports.cacheSignal=function(){return null};exports.cloneElement=function(element,config,children){if(null===element||void 0===element)throw Error(`The argument must be a React element, but you passed `+element+`.`);var props=assign({},element.props),key=element.key;if(null!=config)for(propName in void 0!==config.key&&(key=``+config.key),config)!hasOwnProperty.call(config,propName)||`key`===propName||`__self`===propName||`__source`===propName||`ref`===propName&&void 0===config.ref||(props[propName]=config[propName]);var propName=arguments.length-2;if(1===propName)props.children=children;else if(1<propName){for(var childArray=Array(propName),i=0;i<propName;i++)childArray[i]=arguments[i+2];props.children=childArray}return ReactElement(element.type,key,props)};exports.createContext=function(defaultValue){defaultValue={$$typeof:REACT_CONTEXT_TYPE,_currentValue:defaultValue,_currentValue2:defaultValue,_threadCount:0,Provider:null,Consumer:null};defaultValue.Provider=defaultValue;defaultValue.Consumer={$$typeof:REACT_CONSUMER_TYPE,_context:defaultValue};return defaultValue};exports.createElement=function(type,config,children){var propName,props={},key=null;if(null!=config)for(propName in void 0!==config.key&&(key=``+config.key),config)hasOwnProperty.call(config,propName)&&`key`!==propName&&`__self`!==propName&&`__source`!==propName&&(props[propName]=config[propName]);var childrenLength=arguments.length-2;if(1===childrenLength)props.children=children;else if(1<childrenLength){for(var childArray=Array(childrenLength),i=0;i<childrenLength;i++)childArray[i]=arguments[i+2];props.children=childArray}if(type&&type.defaultProps)for(propName in childrenLength=type.defaultProps,childrenLength)void 0===props[propName]&&(props[propName]=childrenLength[propName]);return ReactElement(type,key,props)};exports.createRef=function(){return{current:null}};exports.forwardRef=function(render){return{$$typeof:REACT_FORWARD_REF_TYPE,render}};exports.isValidElement=isValidElement;exports.lazy=function(ctor){return{$$typeof:REACT_LAZY_TYPE,_payload:{_status:-1,_result:ctor},_init:lazyInitializer}};exports.memo=function(type,compare){return{$$typeof:REACT_MEMO_TYPE,type,compare:void 0===compare?null:compare}};exports.startTransition=startTransition;exports.unstable_useCacheRefresh=function(){return ReactSharedInternals.H.useCacheRefresh()};exports.use=function(usable){return ReactSharedInternals.H.use(usable)};exports.useActionState=function(action,initialState,permalink){return ReactSharedInternals.H.useActionState(action,initialState,permalink)};exports.useCallback=function(callback,deps){return ReactSharedInternals.H.useCallback(callback,deps)};exports.useContext=function(Context){return ReactSharedInternals.H.useContext(Context)};exports.useDebugValue=function(){};exports.useDeferredValue=function(value,initialValue){return ReactSharedInternals.H.useDeferredValue(value,initialValue)};exports.useEffect=function(create,deps){return ReactSharedInternals.H.useEffect(create,deps)};exports.useEffectEvent=function(callback){return ReactSharedInternals.H.useEffectEvent(callback)};exports.useId=function(){return ReactSharedInternals.H.useId()};exports.useImperativeHandle=function(ref,create,deps){return ReactSharedInternals.H.useImperativeHandle(ref,create,deps)};exports.useInsertionEffect=function(create,deps){return ReactSharedInternals.H.useInsertionEffect(create,deps)};exports.useLayoutEffect=function(create,deps){return ReactSharedInternals.H.useLayoutEffect(create,deps)};exports.useMemo=function(create,deps){return ReactSharedInternals.H.useMemo(create,deps)};exports.useOptimistic=function(passthrough,reducer){return ReactSharedInternals.H.useOptimistic(passthrough,reducer)};exports.useReducer=function(reducer,initialArg,init){return ReactSharedInternals.H.useReducer(reducer,initialArg,init)};exports.useRef=function(initialValue){return ReactSharedInternals.H.useRef(initialValue)};exports.useState=function(initialState){return ReactSharedInternals.H.useState(initialState)};exports.useSyncExternalStore=function(subscribe,getSnapshot,getServerSnapshot){return ReactSharedInternals.H.useSyncExternalStore(subscribe,getSnapshot,getServerSnapshot)};exports.useTransition=function(){return ReactSharedInternals.H.useTransition()};exports.version=`19.3.1`}));var require_react=require_rolldown_runtime.t(((exports,module)=>{module.exports=require_react_production()}));var import_react=require_rolldown_runtime.r(require_react(),1);var react_default=import_react;module.exports=react_default;return module.exports}", False, True, value_38, True)
        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_36, "factory", value_39, True)
        value_41 = local_t2p_l4_683efe3e44_16
        value_42 = value_41
        value_43 = _Cell(value_42)
        value_44 = _Vector([value_43], 1)
        local_t2p_l6_67104717c4_44 = _Cell(value_44)
        value_46 = local_t2p_l6_67104717c4_44
        value_47 = value_46
        value_48 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_13, value_14, value_15, value_47, True)
        value_49 = value_48
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_6442____6d195cdda2 = False
def fn_chunk_react_mjs_t2p_fn_6442____6d195cdda2(state, local_t2p_l382_eec980ca0d_0, local_t2p_l383_c3ad26a57c_1, local_t2p_l384_0b8bfe78f7_2, local_t2p_l385_56d5c46ce1_3, local_t2p_l386_24bcf44e94_4, local_t2p_l387_4172b1a838_5, local_t2p_l388_6f31287587_6, local_t2p_l389_3da7494dc8_7, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_6442____6d195cdda2"
    if not _by_value:
        local_t2p_l382_eec980ca0d_0 = local_t2p_l382_eec980ca0d_0._value if not local_t2p_l382_eec980ca0d_0._state else local_t2p_l382_eec980ca0d_0.get()
        local_t2p_l383_c3ad26a57c_1 = local_t2p_l383_c3ad26a57c_1._value if not local_t2p_l383_c3ad26a57c_1._state else local_t2p_l383_c3ad26a57c_1.get()
        local_t2p_l384_0b8bfe78f7_2 = local_t2p_l384_0b8bfe78f7_2._value if not local_t2p_l384_0b8bfe78f7_2._state else local_t2p_l384_0b8bfe78f7_2.get()
        local_t2p_l389_3da7494dc8_7 = local_t2p_l389_3da7494dc8_7._value if not local_t2p_l389_3da7494dc8_7._state else local_t2p_l389_3da7494dc8_7.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_6442____6d195cdda2, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_fn_6442____6d195cdda2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_fn_6442____6d195cdda2 = True
    try:
        value_9 = local_t2p_l382_eec980ca0d_0
        local_t2p_l390_a7b6cdc305_9 = value_9
        value_11 = local_t2p_l390_a7b6cdc305_9
        value_12 = "call"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l391_0a6d4143c5_14 = value_14
        value_16 = local_t2p_l390_a7b6cdc305_9
        value_17 = local_t2p_l391_0a6d4143c5_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l392_0156687b58_18 = value_18
        value_20 = local_t2p_l392_0156687b58_18
        value_21 = local_t2p_l390_a7b6cdc305_9
        value_22 = local_t2p_l391_0a6d4143c5_14
        value_23 = local_t2p_l383_c3ad26a57c_1
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l389_3da7494dc8_7
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l384_0b8bfe78f7_2
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_27, "count", True)
        value_29 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_28, True)
        local_t2p_l393_684f42a4bb_29 = value_29
        value_31 = local_t2p_l393_684f42a4bb_29
        value_32 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_31, 1.0, True)
        local_t2p_l394_ee865972b1_32 = value_32
        value_34 = local_t2p_l384_0b8bfe78f7_2
        value_35 = local_t2p_l394_ee865972b1_32
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_34, value_35, True)
        value_37 = local_t2p_l393_684f42a4bb_29
        value_38 = value_37
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_24, value_26, value_39], 3)
        local_t2p_l395_a63f6b0a08_40 = _Cell(value_40)
        value_42 = local_t2p_l395_a63f6b0a08_40
        value_43 = value_42
        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_43, True)
        value_45 = value_44
        return value_45
        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_46
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_6828____ae4d6d808b = False
def fn_chunk_react_mjs_t2p_fn_6828____ae4d6d808b(state, local_t2p_l447_55e12650b7_0, local_t2p_l448_5962b1b3fa_1, local_t2p_l449_a4336b834a_2, local_t2p_l450_ac16e4845a_3, local_t2p_l451_be64301109_4, local_t2p_l452_bb5b1c697e_5, local_t2p_l453_89415d9cf4_6, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_6828____ae4d6d808b"
    if not _by_value:
        local_t2p_l447_55e12650b7_0 = local_t2p_l447_55e12650b7_0._value if not local_t2p_l447_55e12650b7_0._state else local_t2p_l447_55e12650b7_0.get()
        local_t2p_l448_5962b1b3fa_1 = local_t2p_l448_5962b1b3fa_1._value if not local_t2p_l448_5962b1b3fa_1._state else local_t2p_l448_5962b1b3fa_1.get()
        local_t2p_l453_89415d9cf4_6 = local_t2p_l453_89415d9cf4_6._value if not local_t2p_l453_89415d9cf4_6._state else local_t2p_l453_89415d9cf4_6.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_6828____ae4d6d808b, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_chunk_react_mjs_t2p_fn_6828____ae4d6d808b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_chunk_react_mjs_t2p_fn_6828____ae4d6d808b = True
    try:
        value_8 = 0.0
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_8,))
        value_10 = local_t2p_l447_55e12650b7_0
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "_status", True)
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_11, True)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        local_t2p_l454_5c168e2a85_14 = value_14
        value_16 = local_t2p_l454_5c168e2a85_14
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_19 = local_t2p_l454_5c168e2a85_14
            value_18 = value_19
        else:
            value_20 = 1.0
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_20,))
            value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_21, True)
            value_23 = local_t2p_l447_55e12650b7_0
            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "_status", True)
            value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_22, value_24, True)
            value_26 = value_25
            value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
            value_18 = value_27
        value_28 = value_18
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28, True)
        if value_29:
            value_30 = local_t2p_l447_55e12650b7_0
            local_t2p_l455_0676711305_30 = value_30
            value_32 = "_status"
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
            local_t2p_l456_b9221b7e47_33 = value_33
            value_35 = 2.0
            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_35,))
            local_t2p_l457_5c93c63624_36 = value_36
            value_38 = local_t2p_l455_0676711305_30
            value_39 = local_t2p_l456_b9221b7e47_33
            value_40 = local_t2p_l457_5c93c63624_36
            value_41 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_38, value_39, value_40, True, True)
            value_42 = local_t2p_l457_5c93c63624_36
            value_43 = value_42
            value_44 = value_43
            value_45 = local_t2p_l447_55e12650b7_0
            local_t2p_l458_738c2d6f83_45 = value_45
            value_47 = "_result"
            value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
            local_t2p_l459_f025a8fe43_48 = value_48
            value_50 = local_t2p_l453_89415d9cf4_6
            local_t2p_l460_9b507ad7c4_50 = value_50
            value_52 = local_t2p_l458_738c2d6f83_45
            value_53 = local_t2p_l459_f025a8fe43_48
            value_54 = local_t2p_l460_9b507ad7c4_50
            value_55 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_52, value_53, value_54, True, True)
            value_56 = local_t2p_l460_9b507ad7c4_50
            value_57 = value_56
            value_58 = value_57
            value_59 = 0.0
            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_59,))
            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_62 = value_61
            value_63 = local_t2p_l448_5962b1b3fa_1
            value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
            value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_64, "status", True)
            value_66 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_62, value_65, True)
            value_67 = value_66
            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_67,))
            local_t2p_l461_2459c399db_68 = value_68
            value_70 = local_t2p_l461_2459c399db_68
            value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_70, True)
            if value_71:
                value_73 = local_t2p_l448_5962b1b3fa_1
                value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73, True)
                local_t2p_l462_8dbc4a143e_74 = value_74
                value_76 = "status"
                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                local_t2p_l463_04970c883d_77 = value_77
                value_79 = "rejected"
                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                local_t2p_l464_06b95a23fa_80 = value_80
                value_82 = local_t2p_l462_8dbc4a143e_74
                value_83 = local_t2p_l463_04970c883d_77
                value_84 = local_t2p_l464_06b95a23fa_80
                value_85 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_82, value_83, value_84, True, True)
                value_86 = local_t2p_l464_06b95a23fa_80
                value_87 = value_86
                value_88 = value_87
                value_89 = local_t2p_l448_5962b1b3fa_1
                value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89, True)
                local_t2p_l465_674f3ec0aa_90 = value_90
                value_92 = "reason"
                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                local_t2p_l466_b2a921a891_93 = value_93
                value_95 = local_t2p_l453_89415d9cf4_6
                local_t2p_l467_77efe3b9a4_95 = value_95
                value_97 = local_t2p_l465_674f3ec0aa_90
                value_98 = local_t2p_l466_b2a921a891_93
                value_99 = local_t2p_l467_77efe3b9a4_95
                value_100 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_97, value_98, value_99, True, True)
                value_101 = local_t2p_l467_77efe3b9a4_95
                value_102 = value_101
                value_103 = value_102
                value_104 = value_103
                value_72 = value_104
            else:
                value_105 = local_t2p_l461_2459c399db_68
                value_72 = value_105
            value_106 = value_72
            value_107 = value_106
        else:
            pass
        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_108
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_8688____ad1f20f177 = False
def fn_chunk_react_mjs_t2p_call_8688____ad1f20f177(state, local_t2p_l690_e5fb00f723_0, local_t2p_l691_23161ab220_1, local_t2p_l692_134db50d7d_2, local_t2p_l693_291882e2f9_3, local_t2p_l694_4663863b8a_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_8688____ad1f20f177"
    if not _by_value:
        local_t2p_l690_e5fb00f723_0 = local_t2p_l690_e5fb00f723_0._value if not local_t2p_l690_e5fb00f723_0._state else local_t2p_l690_e5fb00f723_0.get()
        local_t2p_l691_23161ab220_1 = local_t2p_l691_23161ab220_1._value if not local_t2p_l691_23161ab220_1._state else local_t2p_l691_23161ab220_1.get()
        local_t2p_l692_134db50d7d_2 = local_t2p_l692_134db50d7d_2._value if not local_t2p_l692_134db50d7d_2._state else local_t2p_l692_134db50d7d_2.get()
        local_t2p_l693_291882e2f9_3 = local_t2p_l693_291882e2f9_3._value if not local_t2p_l693_291882e2f9_3._state else local_t2p_l693_291882e2f9_3.get()
        local_t2p_l694_4663863b8a_4 = local_t2p_l694_4663863b8a_4._value if not local_t2p_l694_4663863b8a_4._state else local_t2p_l694_4663863b8a_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_8688____ad1f20f177, unit_51fda80c043a, unit_a0352038d6de
    if not _linked_fn_chunk_react_mjs_t2p_call_8688____ad1f20f177:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_f as unit_a0352038d6de
        _linked_fn_chunk_react_mjs_t2p_call_8688____ad1f20f177 = True
    try:
        value_6 = local_t2p_l690_e5fb00f723_0
        value_7 = local_t2p_l694_4663863b8a_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l691_23161ab220_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l692_134db50d7d_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l693_291882e2f9_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l694_4663863b8a_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l694_4663863b8a_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = local_t2p_l694_4663863b8a_4
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 2.0, True)
        value_21 = unit_a0352038d6de.fn_chunk_react_mjs_t2p_fn_8688____8eca0f2f1c(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, True)
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_9868____06ffcfbb8e = False
def fn_chunk_react_mjs_t2p_call_9868____06ffcfbb8e(state, local_t2p_l850_0b696ecda2_0, local_t2p_l851_e0ba5d4a20_1, local_t2p_l852_424eb2d74c_2, local_t2p_l853_a16b08583d_3, local_t2p_l854_15d1a88b43_4, local_t2p_l855_9448e4b991_5, local_t2p_l856_5b0935ece8_6, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_9868____06ffcfbb8e"
    if not _by_value:
        local_t2p_l850_0b696ecda2_0 = local_t2p_l850_0b696ecda2_0._value if not local_t2p_l850_0b696ecda2_0._state else local_t2p_l850_0b696ecda2_0.get()
        local_t2p_l851_e0ba5d4a20_1 = local_t2p_l851_e0ba5d4a20_1._value if not local_t2p_l851_e0ba5d4a20_1._state else local_t2p_l851_e0ba5d4a20_1.get()
        local_t2p_l852_424eb2d74c_2 = local_t2p_l852_424eb2d74c_2._value if not local_t2p_l852_424eb2d74c_2._state else local_t2p_l852_424eb2d74c_2.get()
        local_t2p_l853_a16b08583d_3 = local_t2p_l853_a16b08583d_3._value if not local_t2p_l853_a16b08583d_3._state else local_t2p_l853_a16b08583d_3.get()
        local_t2p_l854_15d1a88b43_4 = local_t2p_l854_15d1a88b43_4._value if not local_t2p_l854_15d1a88b43_4._state else local_t2p_l854_15d1a88b43_4.get()
        local_t2p_l855_9448e4b991_5 = local_t2p_l855_9448e4b991_5._value if not local_t2p_l855_9448e4b991_5._state else local_t2p_l855_9448e4b991_5.get()
        local_t2p_l856_5b0935ece8_6 = local_t2p_l856_5b0935ece8_6._value if not local_t2p_l856_5b0935ece8_6._state else local_t2p_l856_5b0935ece8_6.get()
    global _linked_fn_chunk_react_mjs_t2p_call_9868____06ffcfbb8e, unit_51fda80c043a, unit_caee31b77d92
    if not _linked_fn_chunk_react_mjs_t2p_call_9868____06ffcfbb8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_d as unit_caee31b77d92
        _linked_fn_chunk_react_mjs_t2p_call_9868____06ffcfbb8e = True
    try:
        value_8 = local_t2p_l850_0b696ecda2_0
        value_9 = local_t2p_l851_e0ba5d4a20_1
        value_10 = local_t2p_l852_424eb2d74c_2
        value_11 = local_t2p_l856_5b0935ece8_6
        value_12 = local_t2p_l853_a16b08583d_3
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l854_15d1a88b43_4
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l855_9448e4b991_5
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l856_5b0935ece8_6
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 0.0, True)
        value_20 = local_t2p_l856_5b0935ece8_6
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 1.0, True)
        value_22 = local_t2p_l856_5b0935ece8_6
        value_23 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_22, 2.0, True)
        value_24 = unit_caee31b77d92.fn_chunk_react_mjs_t2p_fn_9868____7139b59bb5(state, value_8, value_9, value_10, value_11, value_13, value_15, value_17, value_19, value_21, value_23, True)
        return value_24
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_12385____e1b7744581 = False
def fn_chunk_react_mjs_t2p_fn_12385____e1b7744581(state, local_t2p_l1029_2426763fb3_0, local_t2p_l1030_27ce635381_1, local_t2p_l1031_6529ea265b_2, local_t2p_l1032_ef2c76b35d_3, local_t2p_l1033_2226c52d3e_4, local_t2p_l1034_89709077ed_5, local_t2p_l1035_96afe2a29e_6, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_12385____e1b7744581"
    if not _by_value:
        local_t2p_l1029_2426763fb3_0 = local_t2p_l1029_2426763fb3_0._value if not local_t2p_l1029_2426763fb3_0._state else local_t2p_l1029_2426763fb3_0.get()
        local_t2p_l1034_89709077ed_5 = local_t2p_l1034_89709077ed_5._value if not local_t2p_l1034_89709077ed_5._state else local_t2p_l1034_89709077ed_5.get()
        local_t2p_l1035_96afe2a29e_6 = local_t2p_l1035_96afe2a29e_6._value if not local_t2p_l1035_96afe2a29e_6._state else local_t2p_l1035_96afe2a29e_6.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_12385____e1b7744581, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_12385____e1b7744581:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_12385____e1b7744581 = True
    try:
        value_8 = local_t2p_l1029_2426763fb3_0
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "H", True)
        local_t2p_l1036_fc230e2556_10 = value_10
        value_12 = local_t2p_l1036_fc230e2556_10
        value_13 = "useCallback"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l1037_810c09e7d3_15 = value_15
        value_17 = local_t2p_l1036_fc230e2556_10
        value_18 = local_t2p_l1037_810c09e7d3_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l1038_e517f62b16_19 = value_19
        value_21 = local_t2p_l1038_e517f62b16_19
        value_22 = local_t2p_l1036_fc230e2556_10
        value_23 = local_t2p_l1037_810c09e7d3_15
        value_24 = local_t2p_l1034_89709077ed_5
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l1035_96afe2a29e_6
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_25, value_27], 2)
        local_t2p_l1039_1785849b0e_28 = _Cell(value_28)
        value_30 = local_t2p_l1039_1785849b0e_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_31, True)
        value_33 = value_32
        return value_33
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_34
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_12577____ff86766bc3 = False
def fn_chunk_react_mjs_t2p_call_12577____ff86766bc3(state, local_t2p_l1064_86bb99a3f7_0, local_t2p_l1065_b6437e2bdf_1, local_t2p_l1066_a9cef2f0ee_2, local_t2p_l1067_c3e4b71e2a_3, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_12577____ff86766bc3"
    if not _by_value:
        local_t2p_l1064_86bb99a3f7_0 = local_t2p_l1064_86bb99a3f7_0._value if not local_t2p_l1064_86bb99a3f7_0._state else local_t2p_l1064_86bb99a3f7_0.get()
        local_t2p_l1065_b6437e2bdf_1 = local_t2p_l1065_b6437e2bdf_1._value if not local_t2p_l1065_b6437e2bdf_1._state else local_t2p_l1065_b6437e2bdf_1.get()
        local_t2p_l1066_a9cef2f0ee_2 = local_t2p_l1066_a9cef2f0ee_2._value if not local_t2p_l1066_a9cef2f0ee_2._state else local_t2p_l1066_a9cef2f0ee_2.get()
        local_t2p_l1067_c3e4b71e2a_3 = local_t2p_l1067_c3e4b71e2a_3._value if not local_t2p_l1067_c3e4b71e2a_3._state else local_t2p_l1067_c3e4b71e2a_3.get()
    global _linked_fn_chunk_react_mjs_t2p_call_12577____ff86766bc3, unit_caee31b77d92
    if not _linked_fn_chunk_react_mjs_t2p_call_12577____ff86766bc3:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_d as unit_caee31b77d92
        _linked_fn_chunk_react_mjs_t2p_call_12577____ff86766bc3 = True
    try:
        value_5 = local_t2p_l1067_c3e4b71e2a_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1064_86bb99a3f7_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1065_b6437e2bdf_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1066_a9cef2f0ee_2
        value_12 = _Cell(value_11)
        value_13 = unit_caee31b77d92.fn_chunk_react_mjs_t2p_fn_12577____c8f5aff70c(state, value_6, value_8, value_10, value_12)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_12730____72cd20aac0 = False
def fn_chunk_react_mjs_t2p_fn_12730____72cd20aac0(state, local_t2p_l1084_e30b5e190e_0, local_t2p_l1085_1218bcd9c5_1, local_t2p_l1086_57a3be4a1d_2, local_t2p_l1087_3316335c97_3, local_t2p_l1088_6ec90a5108_4, local_t2p_l1089_a8052eb324_5, local_t2p_l1090_04032e6ced_6, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_fn_12730____72cd20aac0"
    if not _by_value:
        local_t2p_l1084_e30b5e190e_0 = local_t2p_l1084_e30b5e190e_0._value if not local_t2p_l1084_e30b5e190e_0._state else local_t2p_l1084_e30b5e190e_0.get()
        local_t2p_l1089_a8052eb324_5 = local_t2p_l1089_a8052eb324_5._value if not local_t2p_l1089_a8052eb324_5._state else local_t2p_l1089_a8052eb324_5.get()
        local_t2p_l1090_04032e6ced_6 = local_t2p_l1090_04032e6ced_6._value if not local_t2p_l1090_04032e6ced_6._state else local_t2p_l1090_04032e6ced_6.get()
    global _linked_fn_chunk_react_mjs_t2p_fn_12730____72cd20aac0, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_12730____72cd20aac0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_12730____72cd20aac0 = True
    try:
        value_8 = local_t2p_l1084_e30b5e190e_0
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "H", True)
        local_t2p_l1091_b2f5ec971b_10 = value_10
        value_12 = local_t2p_l1091_b2f5ec971b_10
        value_13 = "useEffect"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l1092_b1d9b8ff39_15 = value_15
        value_17 = local_t2p_l1091_b2f5ec971b_10
        value_18 = local_t2p_l1092_b1d9b8ff39_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l1093_c475a4fb51_19 = value_19
        value_21 = local_t2p_l1093_c475a4fb51_19
        value_22 = local_t2p_l1091_b2f5ec971b_10
        value_23 = local_t2p_l1092_b1d9b8ff39_15
        value_24 = local_t2p_l1089_a8052eb324_5
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l1090_04032e6ced_6
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_25, value_27], 2)
        local_t2p_l1094_94c0690383_28 = _Cell(value_28)
        value_30 = local_t2p_l1094_94c0690383_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_31, True)
        value_33 = value_32
        return value_33
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_34
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_12918____bc7add3acc = False
def fn_chunk_react_mjs_t2p_call_12918____bc7add3acc(state, local_t2p_l1124_23445257a5_0, local_t2p_l1125_d5b13939e9_1, local_t2p_l1126_0bb08889cf_2, local_t2p_l1127_4f25995696_3, local_t2p_l1128_a1f5f07b7e_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_12918____bc7add3acc"
    if not _by_value:
        local_t2p_l1124_23445257a5_0 = local_t2p_l1124_23445257a5_0._value if not local_t2p_l1124_23445257a5_0._state else local_t2p_l1124_23445257a5_0.get()
        local_t2p_l1125_d5b13939e9_1 = local_t2p_l1125_d5b13939e9_1._value if not local_t2p_l1125_d5b13939e9_1._state else local_t2p_l1125_d5b13939e9_1.get()
        local_t2p_l1126_0bb08889cf_2 = local_t2p_l1126_0bb08889cf_2._value if not local_t2p_l1126_0bb08889cf_2._state else local_t2p_l1126_0bb08889cf_2.get()
        local_t2p_l1127_4f25995696_3 = local_t2p_l1127_4f25995696_3._value if not local_t2p_l1127_4f25995696_3._state else local_t2p_l1127_4f25995696_3.get()
        local_t2p_l1128_a1f5f07b7e_4 = local_t2p_l1128_a1f5f07b7e_4._value if not local_t2p_l1128_a1f5f07b7e_4._state else local_t2p_l1128_a1f5f07b7e_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_12918____bc7add3acc, unit_a50ec028897b
    if not _linked_fn_chunk_react_mjs_t2p_call_12918____bc7add3acc:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_a as unit_a50ec028897b
        _linked_fn_chunk_react_mjs_t2p_call_12918____bc7add3acc = True
    try:
        value_6 = local_t2p_l1124_23445257a5_0
        value_7 = local_t2p_l1128_a1f5f07b7e_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1125_d5b13939e9_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1126_0bb08889cf_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1127_4f25995696_3
        value_14 = _Cell(value_13)
        value_15 = unit_a50ec028897b.fn_chunk_react_mjs_t2p_fn_12918____fe5ef57579(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_chunk_react_mjs_t2p_call_14014____7dc5fd2383 = False
def fn_chunk_react_mjs_t2p_call_14014____7dc5fd2383(state, local_t2p_l1283_c52587626a_0, local_t2p_l1284_8eb395771a_1, local_t2p_l1285_349f76df3f_2, local_t2p_l1286_6858a65314_3, local_t2p_l1287_6c91ae2312_4, _by_value=False):
    "Generated function: fn_chunk_react_mjs_t2p_call_14014____7dc5fd2383"
    if not _by_value:
        local_t2p_l1283_c52587626a_0 = local_t2p_l1283_c52587626a_0._value if not local_t2p_l1283_c52587626a_0._state else local_t2p_l1283_c52587626a_0.get()
        local_t2p_l1284_8eb395771a_1 = local_t2p_l1284_8eb395771a_1._value if not local_t2p_l1284_8eb395771a_1._state else local_t2p_l1284_8eb395771a_1.get()
        local_t2p_l1285_349f76df3f_2 = local_t2p_l1285_349f76df3f_2._value if not local_t2p_l1285_349f76df3f_2._state else local_t2p_l1285_349f76df3f_2.get()
        local_t2p_l1286_6858a65314_3 = local_t2p_l1286_6858a65314_3._value if not local_t2p_l1286_6858a65314_3._state else local_t2p_l1286_6858a65314_3.get()
        local_t2p_l1287_6c91ae2312_4 = local_t2p_l1287_6c91ae2312_4._value if not local_t2p_l1287_6c91ae2312_4._state else local_t2p_l1287_6c91ae2312_4.get()
    global _linked_fn_chunk_react_mjs_t2p_call_14014____7dc5fd2383, unit_e7882a700f67
    if not _linked_fn_chunk_react_mjs_t2p_call_14014____7dc5fd2383:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_8 as unit_e7882a700f67
        _linked_fn_chunk_react_mjs_t2p_call_14014____7dc5fd2383 = True
    try:
        value_6 = local_t2p_l1283_c52587626a_0
        value_7 = local_t2p_l1287_6c91ae2312_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1284_8eb395771a_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1285_349f76df3f_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1286_6858a65314_3
        value_14 = _Cell(value_13)
        value_15 = unit_e7882a700f67.fn_chunk_react_mjs_t2p_fn_14014____0d694c219e(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value
