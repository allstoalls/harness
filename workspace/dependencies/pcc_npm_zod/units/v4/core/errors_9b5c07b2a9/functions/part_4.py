# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_d12b13bf43 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d12b13bf43(state, local_t2p_l206_5d7f623191_0, local_t2p_l207_f203ca8f52_1, local_t2p_l208_22c452a454_2, local_t2p_l209_724b6680cc_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d12b13bf43"
    if not _by_value:
        local_t2p_l209_724b6680cc_3 = local_t2p_l209_724b6680cc_3._value if not local_t2p_l209_724b6680cc_3._state else local_t2p_l209_724b6680cc_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d12b13bf43, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563, unit_fd95ee7caf64
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d12b13bf43:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_0 as unit_fd95ee7caf64
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d12b13bf43 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "value", False, True)
        local_t2p_l210_0f00f135c2_5 = value_5
        value_7 = local_t2p_l210_0f00f135c2_5
        value_8 = local_t2p_l209_724b6680cc_3
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_fd95ee7caf64.fn____npm_cache_packages_e149b34141797f1bdf_e539744d48(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_fd95ee7caf64.fn____npm_cache_packages_e149b34141797f1bdf_e539744d48, invoke, clone, state._function_code(unit_fd95ee7caf64.fn____npm_cache_packages_e149b34141797f1bdf_e539744d48), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "value", 0.0, "() => this.message", False, True, value_14, True)
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_15, True)
        value_17 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l211_804722c2e7_17 = value_17
        value_19 = local_t2p_l211_804722c2e7_17
        value_20 = "defineProperty"
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
        value_22 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_19, value_21, True)
        local_t2p_l212_c44a312e45_22 = value_22
        value_24 = local_t2p_l211_804722c2e7_17
        value_25 = local_t2p_l212_c44a312e45_22
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_24, value_25, True)
        local_t2p_l213_82c75efeee_26 = value_26
        value_28 = local_t2p_l213_82c75efeee_26
        value_29 = local_t2p_l211_804722c2e7_17
        value_30 = local_t2p_l212_c44a312e45_22
        value_31 = local_t2p_l209_724b6680cc_3
        value_32 = _Cell(value_31)
        value_33 = "toString"
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
        value_35 = _Cell(value_34)
        value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l214_0cab2ba1c0_36 = value_36
        value_38 = local_t2p_l214_0cab2ba1c0_36
        value_39 = local_t2p_l210_0f00f135c2_5
        value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39, True)
        value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_38, "value", value_40, True)
        value_42 = local_t2p_l214_0cab2ba1c0_36
        value_43 = True
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
        value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_42, "configurable", value_44, True)
        value_46 = local_t2p_l214_0cab2ba1c0_36
        value_47 = True
        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
        value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_46, "writable", value_48, True)
        value_50 = local_t2p_l214_0cab2ba1c0_36
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_32, value_35, value_52], 3)
        local_t2p_l215_d22d0faa12_53 = _Cell(value_53)
        value_55 = local_t2p_l215_d22d0faa12_53
        value_56 = value_55
        value_57 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_28, value_29, value_30, value_56, True)
        value_58 = value_57
        value_59 = local_t2p_l210_0f00f135c2_5
        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59, True)
        return value_60
        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_61
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_59aa1ea316 = False
def fn____npm_cache_packages_e149b34141797f1bdf_59aa1ea316(state, local_t2p_l230_8e22a7c75d_0, local_t2p_l231_a364d5672e_1, local_t2p_l232_30d45adcf1_2, local_t2p_l233_e0ea624ee3_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_59aa1ea316"
    if not _by_value:
        local_t2p_l230_8e22a7c75d_0 = local_t2p_l230_8e22a7c75d_0._value if not local_t2p_l230_8e22a7c75d_0._state else local_t2p_l230_8e22a7c75d_0.get()
        local_t2p_l231_a364d5672e_1 = local_t2p_l231_a364d5672e_1._value if not local_t2p_l231_a364d5672e_1._state else local_t2p_l231_a364d5672e_1.get()
        local_t2p_l232_30d45adcf1_2 = local_t2p_l232_30d45adcf1_2._value if not local_t2p_l232_30d45adcf1_2._state else local_t2p_l232_30d45adcf1_2.get()
        local_t2p_l233_e0ea624ee3_3 = local_t2p_l233_e0ea624ee3_3._value if not local_t2p_l233_e0ea624ee3_3._state else local_t2p_l233_e0ea624ee3_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_59aa1ea316, unit_3ba0cc875d5f, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_59aa1ea316:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_e as unit_3ba0cc875d5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_59aa1ea316 = True
    try:
        value_5 = local_t2p_l233_e0ea624ee3_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l230_8e22a7c75d_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l231_a364d5672e_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l232_30d45adcf1_2
        value_12 = local_t2p_l233_e0ea624ee3_3
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 0.0, True)
        value_14 = unit_3ba0cc875d5f.fn____npm_cache_packages_e149b34141797f1bdf_b98410d5fe(state, value_6, value_8, value_10, value_11, value_13, True)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_73538ad079 = False
def fn____npm_cache_packages_e149b34141797f1bdf_73538ad079(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_73538ad079"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_73538ad079, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_73538ad079:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_73538ad079 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_messageDesc", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1902b2b1ce = False
def fn____npm_cache_packages_e149b34141797f1bdf_1902b2b1ce(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1902b2b1ce"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1902b2b1ce, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1902b2b1ce:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1902b2b1ce = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_installedToString", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
