# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_boot_0_script_mjs_t2p_top_0____4916d7593f = False
def fn_boot_0_script_mjs_t2p_top_0____4916d7593f(state) -> None:
    "Generated function: fn_boot_0_script_mjs_t2p_top_0____4916d7593f"
    global _linked_fn_boot_0_script_mjs_t2p_top_0____4916d7593f, unit_978244ecfe9e, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_boot_0_script_mjs_t2p_top_0____4916d7593f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_0_script_mjs_t2p_top_0____4916d7593f = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_boot_0_script_mjs_t2p_call_1____b3d42cd7ae(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_boot_0_script_mjs_t2p_call_1____b3d42cd7ae, invoke, clone, state._function_code(fn_boot_0_script_mjs_t2p_call_1____b3d42cd7ae), (state, ))
        value_2 = value_1()
        value_3 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "()=>{\nconst pendingQueue=[]\nwindow.__ModuleLoader__={\n  mode:\"queue\",\n  pendingQueue,\n  load(registration){pendingQueue.push(registration)},\n  create(options){\n    if(this.mode!==\"queue\")throw new Error(\"client-modules: window.__ModuleLoader__.create called after module-system boot\")\n    const index=pendingQueue.findIndex(registration=>registration.id===\"@deepseek-ai/dsh-client-modules\")\n    const registration=pendingQueue[index]\n    if(registration===undefined)throw new Error(\"client-modules: HTML did not preload @deepseek-ai/dsh-client-modules/client.js\")\n    pendingQueue.splice(index,1)\n    const exports=registration.factory(specifier=>{\n      throw new Error('client-modules: @deepseek-ai/dsh-client-modules/client.js requested external \"'+specifier+'\" before the module system existed')\n    })\n    if(typeof exports!==\"object\"||exports===null||typeof exports.createClientModuleSystem!==\"function\"||typeof exports.apply!==\"function\"){\n      throw new Error(\"client-modules: @deepseek-ai/dsh-client-modules/client.js did not export the bootstrap module face\")\n    }\n    return exports.createClientModuleSystem(this,{id:registration.id,exports},options)\n  }\n}\n}", False, True, value_2, True)
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = _Vector([], 0)
        local_t2p_l1_135d58562b_5 = _Cell(value_5)
        value_7 = local_t2p_l1_135d58562b_5
        value_8 = value_7
        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_3, value_4, value_8, "", False, True)
        return None
    except _Return as returned:
        return returned.value

def fn_boot_0_script_mjs_t2p_module_body____11116a8107(state) -> None:
    "Generated function: fn_boot_0_script_mjs_t2p_module_body____11116a8107"
    try:
        value_1 = fn_boot_0_script_mjs_t2p_top_0____4916d7593f(state)
        local_t2p_l2_2f5406a576_1 = value_1
        return None
    except _Return as returned:
        return returned.value

def fn_boot_0_script_mjs_t2p_module_dependencie_06e8b96930(state):
    "Generated function: fn_boot_0_script_mjs_t2p_module_dependencie_06e8b96930"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l3_4724bf89c3_1 = _Cell(value_1)
        value_3 = local_t2p_l3_4724bf89c3_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_boot_0_script_mjs_t2p_module_evaluate____0bcce0ece7 = False
def fn_boot_0_script_mjs_t2p_module_evaluate____0bcce0ece7(state) -> None:
    "Generated function: fn_boot_0_script_mjs_t2p_module_evaluate____0bcce0ece7"
    global _linked_fn_boot_0_script_mjs_t2p_module_evaluate____0bcce0ece7, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_boot_0_script_mjs_t2p_module_evaluate____0bcce0ece7:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_0_script_mjs_t2p_module_evaluate____0bcce0ece7 = True
    try:
        value_1 = state.global_boot_0_script_mjs_t2p_module_record____49802d15f5
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_boot_0_script_mjs_t2p_module_record____49802d15f5
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_boot_0_script_mjs_t2p_module_record____49802d15f5
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

def fn_boot_0_script_mjs_t2p_module_exports____91b4d4cef2(state):
    "Generated function: fn_boot_0_script_mjs_t2p_module_exports____91b4d4cef2"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l4_683efe3e44_1 = _Cell(value_1)
        value_3 = local_t2p_l4_683efe3e44_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

def fn_boot_0_script_mjs_t2p_module_imports____bc41da849c(state):
    "Generated function: fn_boot_0_script_mjs_t2p_module_imports____bc41da849c"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l5_b0cb50bf84_1 = _Cell(value_1)
        value_3 = local_t2p_l5_b0cb50bf84_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_boot_0_script_mjs_t2p_fn_89____1c06574543 = False
def fn_boot_0_script_mjs_t2p_fn_89____1c06574543(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, local_t2p_l9_48b1474cb7_3, local_t2p_l10_bfb1783f2d_4, local_t2p_l11_3de17e38ad_5, _by_value=False):
    "Generated function: fn_boot_0_script_mjs_t2p_fn_89____1c06574543"
    if not _by_value:
        local_t2p_l6_67104717c4_0 = local_t2p_l6_67104717c4_0._value if not local_t2p_l6_67104717c4_0._state else local_t2p_l6_67104717c4_0.get()
        local_t2p_l11_3de17e38ad_5 = local_t2p_l11_3de17e38ad_5._value if not local_t2p_l11_3de17e38ad_5._state else local_t2p_l11_3de17e38ad_5.get()
    global _linked_fn_boot_0_script_mjs_t2p_fn_89____1c06574543, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_boot_0_script_mjs_t2p_fn_89____1c06574543:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_0_script_mjs_t2p_fn_89____1c06574543 = True
    try:
        value_7 = local_t2p_l6_67104717c4_0
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        local_t2p_l12_ce5cecb714_8 = value_8
        value_10 = local_t2p_l12_ce5cecb714_8
        value_11 = "push"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_10, value_12, True)
        local_t2p_l13_7c5e0b83ce_13 = value_13
        value_15 = local_t2p_l12_ce5cecb714_8
        value_16 = local_t2p_l13_7c5e0b83ce_13
        value_17 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_15, value_16, True)
        local_t2p_l14_1e0578a88a_17 = value_17
        value_19 = local_t2p_l14_1e0578a88a_17
        value_20 = local_t2p_l12_ce5cecb714_8
        value_21 = local_t2p_l13_7c5e0b83ce_13
        value_22 = local_t2p_l11_3de17e38ad_5
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_23], 1)
        local_t2p_l15_c11a0aeb31_24 = _Cell(value_24)
        value_26 = local_t2p_l15_c11a0aeb31_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_19, value_20, value_21, value_27, True)
        value_29 = value_28
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn_boot_0_script_mjs_t2p_call_89____6c27f5b665 = False
def fn_boot_0_script_mjs_t2p_call_89____6c27f5b665(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4, _by_value=False):
    "Generated function: fn_boot_0_script_mjs_t2p_call_89____6c27f5b665"
    if not _by_value:
        local_t2p_l16_0ee134e0ea_0 = local_t2p_l16_0ee134e0ea_0._value if not local_t2p_l16_0ee134e0ea_0._state else local_t2p_l16_0ee134e0ea_0.get()
        local_t2p_l17_abcbcd630c_1 = local_t2p_l17_abcbcd630c_1._value if not local_t2p_l17_abcbcd630c_1._state else local_t2p_l17_abcbcd630c_1.get()
        local_t2p_l18_8601e4b9fd_2 = local_t2p_l18_8601e4b9fd_2._value if not local_t2p_l18_8601e4b9fd_2._state else local_t2p_l18_8601e4b9fd_2.get()
        local_t2p_l19_4c1a73dcb3_3 = local_t2p_l19_4c1a73dcb3_3._value if not local_t2p_l19_4c1a73dcb3_3._state else local_t2p_l19_4c1a73dcb3_3.get()
        local_t2p_l20_414de710bd_4 = local_t2p_l20_414de710bd_4._value if not local_t2p_l20_414de710bd_4._state else local_t2p_l20_414de710bd_4.get()
    global _linked_fn_boot_0_script_mjs_t2p_call_89____6c27f5b665, unit_51fda80c043a
    if not _linked_fn_boot_0_script_mjs_t2p_call_89____6c27f5b665:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_boot_0_script_mjs_t2p_call_89____6c27f5b665 = True
    try:
        value_6 = local_t2p_l16_0ee134e0ea_0
        value_7 = local_t2p_l20_414de710bd_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l17_abcbcd630c_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l18_8601e4b9fd_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l19_4c1a73dcb3_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l20_414de710bd_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = fn_boot_0_script_mjs_t2p_fn_89____1c06574543(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_boot_0_script_mjs_t2p_fn_325____78612972ff = False
def fn_boot_0_script_mjs_t2p_fn_325____78612972ff(state, local_t2p_l21_5df930dc86_0, local_t2p_l22_ac72df1520_1, local_t2p_l23_70c7383ef8_2, local_t2p_l24_80c640f929_3, _by_value=False):
    "Generated function: fn_boot_0_script_mjs_t2p_fn_325____78612972ff"
    if not _by_value:
        local_t2p_l24_80c640f929_3 = local_t2p_l24_80c640f929_3._value if not local_t2p_l24_80c640f929_3._state else local_t2p_l24_80c640f929_3.get()
    global _linked_fn_boot_0_script_mjs_t2p_fn_325____78612972ff, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_boot_0_script_mjs_t2p_fn_325____78612972ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_0_script_mjs_t2p_fn_325____78612972ff = True
    try:
        value_5 = local_t2p_l24_80c640f929_3
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "id", True)
        value_7 = "@deepseek-ai/dsh-client-modules"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_6, value_8, True)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_boot_0_script_mjs_t2p_call_325____1b3aac2380 = False
def fn_boot_0_script_mjs_t2p_call_325____1b3aac2380(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, _by_value=False):
    "Generated function: fn_boot_0_script_mjs_t2p_call_325____1b3aac2380"
    if not _by_value:
        local_t2p_l25_e68f9c066f_0 = local_t2p_l25_e68f9c066f_0._value if not local_t2p_l25_e68f9c066f_0._state else local_t2p_l25_e68f9c066f_0.get()
        local_t2p_l26_3953cfda15_1 = local_t2p_l26_3953cfda15_1._value if not local_t2p_l26_3953cfda15_1._state else local_t2p_l26_3953cfda15_1.get()
        local_t2p_l28_fa5f01525c_3 = local_t2p_l28_fa5f01525c_3._value if not local_t2p_l28_fa5f01525c_3._state else local_t2p_l28_fa5f01525c_3.get()
    global _linked_fn_boot_0_script_mjs_t2p_call_325____1b3aac2380, unit_51fda80c043a
    if not _linked_fn_boot_0_script_mjs_t2p_call_325____1b3aac2380:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_boot_0_script_mjs_t2p_call_325____1b3aac2380 = True
    try:
        value_5 = local_t2p_l28_fa5f01525c_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l25_e68f9c066f_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l26_3953cfda15_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l28_fa5f01525c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_boot_0_script_mjs_t2p_fn_325____78612972ff(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_boot_0_script_mjs_t2p_fn_637____5537436d20 = False
def fn_boot_0_script_mjs_t2p_fn_637____5537436d20(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, local_t2p_l32_adacdc6612_3, _by_value=False):
    "Generated function: fn_boot_0_script_mjs_t2p_fn_637____5537436d20"
    if not _by_value:
        local_t2p_l32_adacdc6612_3 = local_t2p_l32_adacdc6612_3._value if not local_t2p_l32_adacdc6612_3._state else local_t2p_l32_adacdc6612_3.get()
    global _linked_fn_boot_0_script_mjs_t2p_fn_637____5537436d20, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd
    if not _linked_fn_boot_0_script_mjs_t2p_fn_637____5537436d20:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_0_script_mjs_t2p_fn_637____5537436d20 = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_6 = "client-modules: @deepseek-ai/dsh-client-modules/client.js requested external \""
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = local_t2p_l32_adacdc6612_3
        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_7, value_8, True)
        value_10 = "\" before the module system existed"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_9, value_11, True)
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_13], 1)
        local_t2p_l33_2273933e52_14 = _Cell(value_14)
        value_16 = local_t2p_l33_2273933e52_14
        value_17 = value_16
        value_18 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_5, value_17, True)
        raise _Thrown("_exception_e18b50ad06c684", value_18, True)
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_19)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_boot_0_script_mjs_t2p_call_637____5a32b8ee5b = False
def fn_boot_0_script_mjs_t2p_call_637____5a32b8ee5b(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, local_t2p_l36_817f2a98e4_2, local_t2p_l37_91a9f6584d_3, _by_value=False):
    "Generated function: fn_boot_0_script_mjs_t2p_call_637____5a32b8ee5b"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
        local_t2p_l35_b2aa569bbd_1 = local_t2p_l35_b2aa569bbd_1._value if not local_t2p_l35_b2aa569bbd_1._state else local_t2p_l35_b2aa569bbd_1.get()
        local_t2p_l37_91a9f6584d_3 = local_t2p_l37_91a9f6584d_3._value if not local_t2p_l37_91a9f6584d_3._state else local_t2p_l37_91a9f6584d_3.get()
    global _linked_fn_boot_0_script_mjs_t2p_call_637____5a32b8ee5b, unit_51fda80c043a
    if not _linked_fn_boot_0_script_mjs_t2p_call_637____5a32b8ee5b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_boot_0_script_mjs_t2p_call_637____5a32b8ee5b = True
    try:
        value_5 = local_t2p_l37_91a9f6584d_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l34_ff37ecc8ca_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l35_b2aa569bbd_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l37_91a9f6584d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn_boot_0_script_mjs_t2p_fn_637____5537436d20(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_boot_0_script_mjs_t2p_fn_144____39ebb76fbd = False
def fn_boot_0_script_mjs_t2p_fn_144____39ebb76fbd(state, local_t2p_l38_1ba6fabe56_0, local_t2p_l39_f5e4bdac94_1, local_t2p_l40_8779ef86a9_2, local_t2p_l41_2e65edf862_3, local_t2p_l42_cf6373f4d7_4, local_t2p_l43_afdf41e8b9_5, _by_value=False):
    "Generated function: fn_boot_0_script_mjs_t2p_fn_144____39ebb76fbd"
    if not _by_value:
        local_t2p_l38_1ba6fabe56_0 = local_t2p_l38_1ba6fabe56_0._value if not local_t2p_l38_1ba6fabe56_0._state else local_t2p_l38_1ba6fabe56_0.get()
        local_t2p_l42_cf6373f4d7_4 = local_t2p_l42_cf6373f4d7_4._value if not local_t2p_l42_cf6373f4d7_4._state else local_t2p_l42_cf6373f4d7_4.get()
        local_t2p_l43_afdf41e8b9_5 = local_t2p_l43_afdf41e8b9_5._value if not local_t2p_l43_afdf41e8b9_5._state else local_t2p_l43_afdf41e8b9_5.get()
    global _linked_fn_boot_0_script_mjs_t2p_fn_144____39ebb76fbd, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_boot_0_script_mjs_t2p_fn_144____39ebb76fbd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_0_script_mjs_t2p_fn_144____39ebb76fbd = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "index", False, True)
        local_t2p_l44_98e87f3811_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "registration", False, True)
        local_t2p_l45_43479e4ff3_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "exports", False, True)
        local_t2p_l46_1d7e83e9bb_11 = value_11
        value_13 = local_t2p_l42_cf6373f4d7_4
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "mode", True)
        value_15 = "queue"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_14, value_16, True)
        value_18 = not (value_17)
        value_19 = value_18
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_20, True)
        if value_21:
            value_22 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_23 = "client-modules: window.__ModuleLoader__.create called after module-system boot"
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
            value_25 = _Cell(value_24)
            value_26 = _Vector([value_25], 1)
            local_t2p_l47_e24738c294_26 = _Cell(value_26)
            value_28 = local_t2p_l47_e24738c294_26
            value_29 = value_28
            value_30 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_22, value_29, True)
            raise _Thrown("_exception_e18b50ad06c684", value_30, True)
        else:
            pass
        value_31 = local_t2p_l44_98e87f3811_7
        value_32 = local_t2p_l38_1ba6fabe56_0
        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
        local_t2p_l48_6e13c3f6c3_33 = value_33
        value_35 = local_t2p_l48_6e13c3f6c3_33
        value_36 = "findIndex"
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_35, value_37, True)
        local_t2p_l49_dfa465f779_38 = value_38
        value_40 = local_t2p_l48_6e13c3f6c3_33
        value_41 = local_t2p_l49_dfa465f779_38
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_40, value_41, True)
        local_t2p_l50_a93244f920_42 = value_42
        value_44 = local_t2p_l50_a93244f920_42
        value_45 = local_t2p_l48_6e13c3f6c3_33
        value_46 = local_t2p_l49_dfa465f779_38
        def value_47():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_boot_0_script_mjs_t2p_call_325____1b3aac2380(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_47()
            return _Function(fn_boot_0_script_mjs_t2p_call_325____1b3aac2380, invoke, clone, state._function_code(fn_boot_0_script_mjs_t2p_call_325____1b3aac2380), (state, ))
        value_48 = value_47()
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "registration=>registration.id===\"@deepseek-ai/dsh-client-modules\"", False, True, value_48, True)
        value_50 = _Cell(value_49)
        value_51 = _Vector([value_50], 1)
        local_t2p_l51_495981ac44_51 = _Cell(value_51)
        value_53 = local_t2p_l51_495981ac44_51
        value_54 = value_53
        value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_44, value_45, value_46, value_54, True)
        value_56 = value_55
        value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_31, value_56, True)
        value_58 = local_t2p_l45_43479e4ff3_9
        value_59 = local_t2p_l38_1ba6fabe56_0
        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59, True)
        value_61 = local_t2p_l44_98e87f3811_7
        value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61, True)
        value_63 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_60, value_62, True)
        value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_58, value_63, True)
        value_65 = local_t2p_l45_43479e4ff3_9
        value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65, True)
        value_67 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_68 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_66, value_67, True)
        value_69 = value_68
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_70, True)
        if value_71:
            value_72 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_73 = "client-modules: HTML did not preload @deepseek-ai/dsh-client-modules/client.js"
            value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
            value_75 = _Cell(value_74)
            value_76 = _Vector([value_75], 1)
            local_t2p_l52_4223434bf1_76 = _Cell(value_76)
            value_78 = local_t2p_l52_4223434bf1_76
            value_79 = value_78
            value_80 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_72, value_79, True)
            raise _Thrown("_exception_e18b50ad06c684", value_80, True)
        else:
            pass
        value_81 = local_t2p_l38_1ba6fabe56_0
        value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81, True)
        local_t2p_l53_5fc9cb59f5_82 = value_82
        value_84 = local_t2p_l53_5fc9cb59f5_82
        value_85 = "splice"
        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
        value_87 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_84, value_86, True)
        local_t2p_l54_0591951947_87 = value_87
        value_89 = local_t2p_l53_5fc9cb59f5_82
        value_90 = local_t2p_l54_0591951947_87
        value_91 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_89, value_90, True)
        local_t2p_l55_88de113ff7_91 = value_91
        value_93 = local_t2p_l55_88de113ff7_91
        value_94 = local_t2p_l53_5fc9cb59f5_82
        value_95 = local_t2p_l54_0591951947_87
        value_96 = local_t2p_l44_98e87f3811_7
        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96, True)
        value_98 = _Cell(value_97)
        value_99 = 1.0
        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_99,))
        value_101 = _Cell(value_100)
        value_102 = _Vector([value_98, value_101], 2)
        local_t2p_l56_3eec12e389_102 = _Cell(value_102)
        value_104 = local_t2p_l56_3eec12e389_102
        value_105 = value_104
        value_106 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_93, value_94, value_95, value_105, True)
        value_107 = value_106
        value_108 = local_t2p_l46_1d7e83e9bb_11
        value_109 = local_t2p_l45_43479e4ff3_9
        value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_109, True)
        local_t2p_l57_b6d032597d_110 = value_110
        value_112 = local_t2p_l57_b6d032597d_110
        value_113 = "factory"
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
        value_115 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_112, value_114, True)
        local_t2p_l58_6c79e4146d_115 = value_115
        value_117 = local_t2p_l57_b6d032597d_110
        value_118 = local_t2p_l58_6c79e4146d_115
        value_119 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_117, value_118, True)
        local_t2p_l59_1390630493_119 = value_119
        value_121 = local_t2p_l59_1390630493_119
        value_122 = local_t2p_l57_b6d032597d_110
        value_123 = local_t2p_l58_6c79e4146d_115
        def value_124():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_boot_0_script_mjs_t2p_call_637____5a32b8ee5b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_124()
            return _Function(fn_boot_0_script_mjs_t2p_call_637____5a32b8ee5b, invoke, clone, state._function_code(fn_boot_0_script_mjs_t2p_call_637____5a32b8ee5b), (state, ))
        value_125 = value_124()
        value_126 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "specifier=>{\n      throw new Error('client-modules: @deepseek-ai/dsh-client-modules/client.js requested external \"'+specifier+'\" before the module system existed')\n    }", False, True, value_125, True)
        value_127 = _Cell(value_126)
        value_128 = _Vector([value_127], 1)
        local_t2p_l60_9f8a8b22eb_128 = _Cell(value_128)
        value_130 = local_t2p_l60_9f8a8b22eb_128
        value_131 = value_130
        value_132 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_121, value_122, value_123, value_131, True)
        value_133 = value_132
        value_134 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_108, value_133, True)
        value_135 = local_t2p_l46_1d7e83e9bb_11
        value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135, True)
        value_137 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_136, True)
        value_138 = value_137
        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
        value_140 = "object"
        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
        value_142 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_139, value_141, True)
        value_143 = not (value_142)
        value_144 = value_143
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_144,))
        local_t2p_l61_2f58a2b6a6_145 = _Cell(value_145)
        while True:
            value_147 = True
            if not value_147:
                break
            try:
                value_148 = local_t2p_l61_2f58a2b6a6_145._value if not local_t2p_l61_2f58a2b6a6_145._state else local_t2p_l61_2f58a2b6a6_145.get()
                value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_148, True)
                value_150 = not (value_149)
                if value_150:
                    def value_151():
                        nonlocal local_t2p_l38_1ba6fabe56_0, local_t2p_l42_cf6373f4d7_4, local_t2p_l43_afdf41e8b9_5
                        value_152 = local_t2p_l46_1d7e83e9bb_11
                        value_153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_152, True)
                        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        value_155 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_153, value_154, True)
                        value_156 = value_155
                        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_156,))
                        local_t2p_l61_2f58a2b6a6_145._value = value_157
                        local_t2p_l61_2f58a2b6a6_145._state = 0
                    value_151()
                else:
                    def value_158():
                        nonlocal local_t2p_l38_1ba6fabe56_0, local_t2p_l42_cf6373f4d7_4, local_t2p_l43_afdf41e8b9_5
                        raise _Break()
                    value_158()
                value_159 = local_t2p_l61_2f58a2b6a6_145._value if not local_t2p_l61_2f58a2b6a6_145._state else local_t2p_l61_2f58a2b6a6_145.get()
                value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_159, True)
                value_161 = not (value_160)
                if value_161:
                    def value_162():
                        nonlocal local_t2p_l38_1ba6fabe56_0, local_t2p_l42_cf6373f4d7_4, local_t2p_l43_afdf41e8b9_5
                        value_163 = local_t2p_l46_1d7e83e9bb_11
                        value_164 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_163, True)
                        value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_164, "createClientModuleSystem", True)
                        value_166 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_165, True)
                        value_167 = value_166
                        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_167,))
                        value_169 = "function"
                        value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_169,))
                        value_171 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_168, value_170, True)
                        value_172 = not (value_171)
                        value_173 = value_172
                        value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_173,))
                        local_t2p_l61_2f58a2b6a6_145._value = value_174
                        local_t2p_l61_2f58a2b6a6_145._state = 0
                    value_162()
                else:
                    def value_175():
                        nonlocal local_t2p_l38_1ba6fabe56_0, local_t2p_l42_cf6373f4d7_4, local_t2p_l43_afdf41e8b9_5
                        raise _Break()
                    value_175()
                value_176 = local_t2p_l61_2f58a2b6a6_145._value if not local_t2p_l61_2f58a2b6a6_145._state else local_t2p_l61_2f58a2b6a6_145.get()
                value_177 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_176, True)
                value_178 = not (value_177)
                if value_178:
                    def value_179():
                        nonlocal local_t2p_l38_1ba6fabe56_0, local_t2p_l42_cf6373f4d7_4, local_t2p_l43_afdf41e8b9_5
                        value_180 = local_t2p_l46_1d7e83e9bb_11
                        value_181 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_180, True)
                        value_182 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_181, "apply", True)
                        value_183 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_182, True)
                        value_184 = value_183
                        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_184,))
                        value_186 = "function"
                        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
                        value_188 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_185, value_187, True)
                        value_189 = not (value_188)
                        value_190 = value_189
                        value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_190,))
                        local_t2p_l61_2f58a2b6a6_145._value = value_191
                        local_t2p_l61_2f58a2b6a6_145._state = 0
                    value_179()
                else:
                    def value_192():
                        nonlocal local_t2p_l38_1ba6fabe56_0, local_t2p_l42_cf6373f4d7_4, local_t2p_l43_afdf41e8b9_5
                        raise _Break()
                    value_192()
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
        value_193 = local_t2p_l61_2f58a2b6a6_145._value if not local_t2p_l61_2f58a2b6a6_145._state else local_t2p_l61_2f58a2b6a6_145.get()
        value_194 = value_193
        value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_194, True)
        if value_195:
            value_196 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_197 = "client-modules: @deepseek-ai/dsh-client-modules/client.js did not export the bootstrap module face"
            value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_197,))
            value_199 = _Cell(value_198)
            value_200 = _Vector([value_199], 1)
            local_t2p_l62_b3013a9588_200 = _Cell(value_200)
            value_202 = local_t2p_l62_b3013a9588_200
            value_203 = value_202
            value_204 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_196, value_203, True)
            raise _Thrown("_exception_e18b50ad06c684", value_204, True)
        else:
            pass
        value_205 = local_t2p_l46_1d7e83e9bb_11
        value_206 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_205, True)
        local_t2p_l63_db453540ac_206 = value_206
        value_208 = local_t2p_l63_db453540ac_206
        value_209 = "createClientModuleSystem"
        value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_209,))
        value_211 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_208, value_210, True)
        local_t2p_l64_adcd6ff785_211 = value_211
        value_213 = local_t2p_l63_db453540ac_206
        value_214 = local_t2p_l64_adcd6ff785_211
        value_215 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_213, value_214, True)
        local_t2p_l65_f9c133897b_215 = value_215
        value_217 = local_t2p_l65_f9c133897b_215
        value_218 = local_t2p_l63_db453540ac_206
        value_219 = local_t2p_l64_adcd6ff785_211
        value_220 = local_t2p_l42_cf6373f4d7_4
        value_221 = _Cell(value_220)
        value_222 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l66_5e235f308e_222 = value_222
        value_224 = local_t2p_l66_5e235f308e_222
        value_225 = local_t2p_l45_43479e4ff3_9
        value_226 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_225, True)
        value_227 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_226, "id", True)
        value_228 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_224, "id", value_227, True)
        value_229 = local_t2p_l66_5e235f308e_222
        value_230 = local_t2p_l46_1d7e83e9bb_11
        value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230, True)
        value_232 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_229, "exports", value_231, True)
        value_233 = local_t2p_l66_5e235f308e_222
        value_234 = value_233
        value_235 = _Cell(value_234)
        value_236 = local_t2p_l43_afdf41e8b9_5
        value_237 = _Cell(value_236)
        value_238 = _Vector([value_221, value_235, value_237], 3)
        local_t2p_l67_c324e1f797_238 = _Cell(value_238)
        value_240 = local_t2p_l67_c324e1f797_238
        value_241 = value_240
        value_242 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_217, value_218, value_219, value_241, True)
        value_243 = value_242
        raise _Return(value_243)
        value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_244)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_boot_0_script_mjs_t2p_call_144____65ec1718d5 = False
def fn_boot_0_script_mjs_t2p_call_144____65ec1718d5(state, local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_2, local_t2p_l71_410ee583b3_3, local_t2p_l72_8a8b358134_4, _by_value=False):
    "Generated function: fn_boot_0_script_mjs_t2p_call_144____65ec1718d5"
    if not _by_value:
        local_t2p_l68_7c1e8a52bd_0 = local_t2p_l68_7c1e8a52bd_0._value if not local_t2p_l68_7c1e8a52bd_0._state else local_t2p_l68_7c1e8a52bd_0.get()
        local_t2p_l69_b7c6e616fa_1 = local_t2p_l69_b7c6e616fa_1._value if not local_t2p_l69_b7c6e616fa_1._state else local_t2p_l69_b7c6e616fa_1.get()
        local_t2p_l70_df915044d4_2 = local_t2p_l70_df915044d4_2._value if not local_t2p_l70_df915044d4_2._state else local_t2p_l70_df915044d4_2.get()
        local_t2p_l71_410ee583b3_3 = local_t2p_l71_410ee583b3_3._value if not local_t2p_l71_410ee583b3_3._state else local_t2p_l71_410ee583b3_3.get()
        local_t2p_l72_8a8b358134_4 = local_t2p_l72_8a8b358134_4._value if not local_t2p_l72_8a8b358134_4._state else local_t2p_l72_8a8b358134_4.get()
    global _linked_fn_boot_0_script_mjs_t2p_call_144____65ec1718d5, unit_51fda80c043a
    if not _linked_fn_boot_0_script_mjs_t2p_call_144____65ec1718d5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_boot_0_script_mjs_t2p_call_144____65ec1718d5 = True
    try:
        value_6 = local_t2p_l68_7c1e8a52bd_0
        value_7 = local_t2p_l72_8a8b358134_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l69_b7c6e616fa_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l70_df915044d4_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l71_410ee583b3_3
        value_14 = local_t2p_l72_8a8b358134_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = fn_boot_0_script_mjs_t2p_fn_144____39ebb76fbd(state, value_6, value_8, value_10, value_12, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_boot_0_script_mjs_t2p_fn_1____dddf5087d0 = False
def fn_boot_0_script_mjs_t2p_fn_1____dddf5087d0(state, local_t2p_l73_0c46b7f83c_0, local_t2p_l74_dfd2936577_1, local_t2p_l75_8904cfc5f1_2):
    "Generated function: fn_boot_0_script_mjs_t2p_fn_1____dddf5087d0"
    global _linked_fn_boot_0_script_mjs_t2p_fn_1____dddf5087d0, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_boot_0_script_mjs_t2p_fn_1____dddf5087d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_0_script_mjs_t2p_fn_1____dddf5087d0 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "pendingQueue", False, True)
        local_t2p_l76_7abea40ec6_4 = value_4
        value_6 = local_t2p_l76_7abea40ec6_4
        value_7 = _Vector([], 0)
        local_t2p_l77_93acd82ba8_7 = _Cell(value_7)
        value_9 = local_t2p_l77_93acd82ba8_7
        value_10 = value_9
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_10, True)
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_11, True)
        value_13 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "window", True, True)
        local_t2p_l78_74f2c69a00_13 = value_13
        value_15 = "__ModuleLoader__"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        local_t2p_l79_e582939d8a_16 = value_16
        value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l80_57d75c6e32_18 = value_18
        value_20 = local_t2p_l80_57d75c6e32_18
        value_21 = "queue"
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_20, "mode", value_22, True)
        value_24 = local_t2p_l80_57d75c6e32_18
        value_25 = local_t2p_l76_7abea40ec6_4
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25, True)
        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_24, "pendingQueue", value_26, True)
        value_28 = local_t2p_l80_57d75c6e32_18
        value_29 = local_t2p_l76_7abea40ec6_4
        value_30 = _Cell(value_29)
        def value_31(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_boot_0_script_mjs_t2p_call_89____6c27f5b665(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_32 = capture0._value if not capture0._state else capture0.get()
                value_33 = _Cell(value_32)
                return value_31(value_33)
            return _Function(fn_boot_0_script_mjs_t2p_call_89____6c27f5b665, invoke, clone, state._function_code(fn_boot_0_script_mjs_t2p_call_89____6c27f5b665), (state, capture0,))
        value_34 = value_31(value_30)
        value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "load", 1.0, "load(registration){pendingQueue.push(registration)}", False, True, value_34, True)
        value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_28, "load", value_35, True)
        value_37 = local_t2p_l80_57d75c6e32_18
        value_38 = local_t2p_l76_7abea40ec6_4
        value_39 = _Cell(value_38)
        def value_40(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return fn_boot_0_script_mjs_t2p_call_144____65ec1718d5(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_41 = capture0._value if not capture0._state else capture0.get()
                value_42 = _Cell(value_41)
                return value_40(value_42)
            return _Function(fn_boot_0_script_mjs_t2p_call_144____65ec1718d5, invoke, clone, state._function_code(fn_boot_0_script_mjs_t2p_call_144____65ec1718d5), (state, capture0,))
        value_43 = value_40(value_39)
        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "create", 1.0, "create(options){\n    if(this.mode!==\"queue\")throw new Error(\"client-modules: window.__ModuleLoader__.create called after module-system boot\")\n    const index=pendingQueue.findIndex(registration=>registration.id===\"@deepseek-ai/dsh-client-modules\")\n    const registration=pendingQueue[index]\n    if(registration===undefined)throw new Error(\"client-modules: HTML did not preload @deepseek-ai/dsh-client-modules/client.js\")\n    pendingQueue.splice(index,1)\n    const exports=registration.factory(specifier=>{\n      throw new Error('client-modules: @deepseek-ai/dsh-client-modules/client.js requested external \"'+specifier+'\" before the module system existed')\n    })\n    if(typeof exports!==\"object\"||exports===null||typeof exports.createClientModuleSystem!==\"function\"||typeof exports.apply!==\"function\"){\n      throw new Error(\"client-modules: @deepseek-ai/dsh-client-modules/client.js did not export the bootstrap module face\")\n    }\n    return exports.createClientModuleSystem(this,{id:registration.id,exports},options)\n  }", False, True, value_43, True)
        value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_37, "create", value_44, True)
        value_46 = local_t2p_l80_57d75c6e32_18
        value_47 = value_46
        local_t2p_l81_ac80d6242e_47 = value_47
        value_49 = local_t2p_l78_74f2c69a00_13
        value_50 = local_t2p_l79_e582939d8a_16
        value_51 = local_t2p_l81_ac80d6242e_47
        value_52 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_49, value_50, value_51, True, True)
        value_53 = local_t2p_l81_ac80d6242e_47
        value_54 = value_53
        value_55 = value_54
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_56
        return None
    except _Return as returned:
        return returned.value

def fn_boot_0_script_mjs_t2p_call_1____b3d42cd7ae(state, local_t2p_l82_620cd159b2_0, local_t2p_l83_8862fa430a_1, local_t2p_l84_b80febd6a6_2, local_t2p_l85_d19e62c43f_3, _by_value=False):
    "Generated function: fn_boot_0_script_mjs_t2p_call_1____b3d42cd7ae"
    if not _by_value:
        local_t2p_l82_620cd159b2_0 = local_t2p_l82_620cd159b2_0._value if not local_t2p_l82_620cd159b2_0._state else local_t2p_l82_620cd159b2_0.get()
        local_t2p_l83_8862fa430a_1 = local_t2p_l83_8862fa430a_1._value if not local_t2p_l83_8862fa430a_1._state else local_t2p_l83_8862fa430a_1.get()
        local_t2p_l85_d19e62c43f_3 = local_t2p_l85_d19e62c43f_3._value if not local_t2p_l85_d19e62c43f_3._state else local_t2p_l85_d19e62c43f_3.get()
    try:
        value_5 = local_t2p_l85_d19e62c43f_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l82_620cd159b2_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l83_8862fa430a_1
        value_10 = _Cell(value_9)
        value_11 = fn_boot_0_script_mjs_t2p_fn_1____dddf5087d0(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

def fn_boot_0_script_mjs_t2p_module_reference_b_9c1b660c9d(state):
    "Generated function: fn_boot_0_script_mjs_t2p_module_reference_b_9c1b660c9d"
    _leaf_result = None
    value_1 = state.global_boot_0_script_mjs_t2p_module_record____49802d15f5
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_boot_0_script_mjs__initialization_____f14b55136c = False
def fn_boot_0_script_mjs__initialization_____f14b55136c(state) -> None:
    "Generated function: fn_boot_0_script_mjs__initialization_____f14b55136c"
    global _linked_fn_boot_0_script_mjs__initialization_____f14b55136c, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_boot_0_script_mjs__initialization_____f14b55136c:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_0_script_mjs__initialization_____f14b55136c = True
    try:
        value_1 = state.global_boot_0_script_mjs_t2p_module_record____49802d15f5
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_boot_0_script_mjs_t2p_module_dependencie_06e8b96930(state)
            def clone():
                return value_2()
            return _Function(fn_boot_0_script_mjs_t2p_module_dependencie_06e8b96930, invoke, clone, state._function_code(fn_boot_0_script_mjs_t2p_module_dependencie_06e8b96930), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_boot_0_script_mjs_t2p_module_body____11116a8107(state)
            def clone():
                return value_4()
            return _Function(fn_boot_0_script_mjs_t2p_module_body____11116a8107, invoke, clone, state._function_code(fn_boot_0_script_mjs_t2p_module_body____11116a8107), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_boot_0_script_mjs_t2p_module_record____49802d15f5
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_boot_0_script_mjs_t2p_module_exports____91b4d4cef2(state)
            def clone():
                return value_8()
            return _Function(fn_boot_0_script_mjs_t2p_module_exports____91b4d4cef2, invoke, clone, state._function_code(fn_boot_0_script_mjs_t2p_module_exports____91b4d4cef2), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_boot_0_script_mjs_t2p_module_imports____bc41da849c(state)
            def clone():
                return value_10()
            return _Function(fn_boot_0_script_mjs_t2p_module_imports____bc41da849c, invoke, clone, state._function_code(fn_boot_0_script_mjs_t2p_module_imports____bc41da849c), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_boot_0_script_mjs_t2p_module_record___in_bce0da1a11 = False
def fn_boot_0_script_mjs_t2p_module_record___in_bce0da1a11(state):
    "Generated function: fn_boot_0_script_mjs_t2p_module_record___in_bce0da1a11"
    global _linked_fn_boot_0_script_mjs_t2p_module_record___in_bce0da1a11, unit_fa6768f26563
    if not _linked_fn_boot_0_script_mjs_t2p_module_record___in_bce0da1a11:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_0_script_mjs_t2p_module_record___in_bce0da1a11 = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value

def fn_boot_0_script_mjs__initialization_cell___c6afc2f872(state) -> None:
    "Generated function: fn_boot_0_script_mjs__initialization_cell___c6afc2f872"
    try:
        value_1 = fn_boot_0_script_mjs__initialization_____f14b55136c(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
