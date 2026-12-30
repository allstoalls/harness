# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zustand._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zustand import _values as _storage
_linked_fn____npm_cache_packages_087394cbb9aede56c3_809154e7d2 = False
def fn____npm_cache_packages_087394cbb9aede56c3_809154e7d2(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, local_t2p_l59_1390630493_3, local_t2p_l60_9f8a8b22eb_4, local_t2p_l61_2f58a2b6a6_5, local_t2p_l62_b3013a9588_6, local_t2p_l63_db453540ac_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_809154e7d2"
    if not _by_value:
        local_t2p_l56_3eec12e389_0 = local_t2p_l56_3eec12e389_0._value if not local_t2p_l56_3eec12e389_0._state else local_t2p_l56_3eec12e389_0.get()
        local_t2p_l57_b6d032597d_1 = local_t2p_l57_b6d032597d_1._value if not local_t2p_l57_b6d032597d_1._state else local_t2p_l57_b6d032597d_1.get()
        local_t2p_l61_2f58a2b6a6_5 = local_t2p_l61_2f58a2b6a6_5._value if not local_t2p_l61_2f58a2b6a6_5._state else local_t2p_l61_2f58a2b6a6_5.get()
        local_t2p_l63_db453540ac_7 = local_t2p_l63_db453540ac_7._value if not local_t2p_l63_db453540ac_7._state else local_t2p_l63_db453540ac_7.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_809154e7d2, unit_232313f05355, unit_4d89f1d7a209, unit_5e1635a7b8e7, unit_66cd12e18018, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_809154e7d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_6 as unit_5e1635a7b8e7
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_2 as unit_66cd12e18018
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_809154e7d2 = True
    try:
        value_9 = local_t2p_l63_db453540ac_7
        local_t2p_l64_adcd6ff785_9 = value_9
        value_11 = "dispatch"
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        local_t2p_l65_f9c133897b_12 = value_12
        value_14 = local_t2p_l56_3eec12e389_0
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l61_2f58a2b6a6_5
        value_17 = _Cell(value_16)
        def value_18(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_a7d0af2aaf(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                value_21 = _Cell(value_20)
                value_22 = capture1._value if not capture1._state else capture1.get()
                value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                value_24 = _Cell(value_23)
                return value_18(value_21, value_24)
            return _Function(unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_a7d0af2aaf, invoke, clone, state._function_code(unit_66cd12e18018.fn____npm_cache_packages_087394cbb9aede56c3_a7d0af2aaf), (state, capture0, capture1,))
        value_25 = value_18(value_15, value_17)
        value_26 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_25, True)
        local_t2p_l66_5e235f308e_26 = value_26
        value_28 = local_t2p_l64_adcd6ff785_9
        value_29 = local_t2p_l65_f9c133897b_12
        value_30 = local_t2p_l66_5e235f308e_26
        value_31 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_28, value_29, value_30, True, True)
        value_32 = local_t2p_l66_5e235f308e_26
        value_33 = value_32
        value_34 = value_33
        value_35 = local_t2p_l63_db453540ac_7
        local_t2p_l67_c324e1f797_35 = value_35
        value_37 = "dispatchFromDevtools"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        local_t2p_l68_7c1e8a52bd_38 = value_38
        value_40 = True
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_40,))
        local_t2p_l69_b7c6e616fa_41 = value_41
        value_43 = local_t2p_l67_c324e1f797_35
        value_44 = local_t2p_l68_7c1e8a52bd_38
        value_45 = local_t2p_l69_b7c6e616fa_41
        value_46 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_43, value_44, value_45, True, True)
        value_47 = local_t2p_l69_b7c6e616fa_41
        value_48 = value_47
        value_49 = value_48
        value_50 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l70_df915044d4_50 = value_50
        value_52 = local_t2p_l70_df915044d4_50
        value_53 = local_t2p_l63_db453540ac_7
        value_54 = _Cell(value_53)
        def value_55(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_31fbca379b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_56 = capture0._value if not capture0._state else capture0.get()
                value_57 = _storage._copy_e18b50ad06c684(value_56, True)
                value_58 = _Cell(value_57)
                return value_55(value_58)
            return _Function(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_31fbca379b, invoke, clone, state._function_code(unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_31fbca379b), (state, capture0,))
        value_59 = value_55(value_54)
        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "dispatch", 0.0, "", False, True, value_59, True)
        value_61 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_52, "dispatch", value_60, True)
        value_62 = local_t2p_l70_df915044d4_50
        value_63 = local_t2p_l57_b6d032597d_1
        value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_62, value_63, True)
        value_65 = local_t2p_l70_df915044d4_50
        value_66 = value_65
        return value_66
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_67
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_8ffa4bedf2 = False
def fn____npm_cache_packages_087394cbb9aede56c3_8ffa4bedf2(state, local_t2p_l301_ffbfeb1fe0_0, local_t2p_l302_10e8864d93_1, local_t2p_l303_3e82642130_2, local_t2p_l304_f7bf752b09_3, local_t2p_l305_b60955803d_4, local_t2p_l306_e215249c92_5, local_t2p_l307_165bfd6498_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_8ffa4bedf2"
    if not _by_value:
        local_t2p_l301_ffbfeb1fe0_0 = local_t2p_l301_ffbfeb1fe0_0._value if not local_t2p_l301_ffbfeb1fe0_0._state else local_t2p_l301_ffbfeb1fe0_0.get()
        local_t2p_l302_10e8864d93_1 = local_t2p_l302_10e8864d93_1._value if not local_t2p_l302_10e8864d93_1._state else local_t2p_l302_10e8864d93_1.get()
        local_t2p_l303_3e82642130_2 = local_t2p_l303_3e82642130_2._value if not local_t2p_l303_3e82642130_2._state else local_t2p_l303_3e82642130_2.get()
        local_t2p_l304_f7bf752b09_3 = local_t2p_l304_f7bf752b09_3._value if not local_t2p_l304_f7bf752b09_3._state else local_t2p_l304_f7bf752b09_3.get()
        local_t2p_l305_b60955803d_4 = local_t2p_l305_b60955803d_4._value if not local_t2p_l305_b60955803d_4._state else local_t2p_l305_b60955803d_4.get()
        local_t2p_l307_165bfd6498_6 = local_t2p_l307_165bfd6498_6._value if not local_t2p_l307_165bfd6498_6._state else local_t2p_l307_165bfd6498_6.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_8ffa4bedf2, unit_51fda80c043a, unit_8b118f05f99e
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_8ffa4bedf2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_5 as unit_8b118f05f99e
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_8ffa4bedf2 = True
    try:
        value_8 = local_t2p_l301_ffbfeb1fe0_0
        value_9 = local_t2p_l302_10e8864d93_1
        value_10 = local_t2p_l303_3e82642130_2
        value_11 = local_t2p_l307_165bfd6498_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l304_f7bf752b09_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l305_b60955803d_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l307_165bfd6498_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_b66791301c(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_bc23c8b883 = False
def fn____npm_cache_packages_087394cbb9aede56c3_bc23c8b883(state, local_t2p_l679_59386d15de_0, local_t2p_l680_60d4bff0cf_1, local_t2p_l681_68a5fc9c41_2, local_t2p_l682_ba80ab6d2f_3, local_t2p_l683_80b808841d_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_bc23c8b883"
    if not _by_value:
        local_t2p_l679_59386d15de_0 = local_t2p_l679_59386d15de_0._value if not local_t2p_l679_59386d15de_0._state else local_t2p_l679_59386d15de_0.get()
        local_t2p_l680_60d4bff0cf_1 = local_t2p_l680_60d4bff0cf_1._value if not local_t2p_l680_60d4bff0cf_1._state else local_t2p_l680_60d4bff0cf_1.get()
        local_t2p_l681_68a5fc9c41_2 = local_t2p_l681_68a5fc9c41_2._value if not local_t2p_l681_68a5fc9c41_2._state else local_t2p_l681_68a5fc9c41_2.get()
        local_t2p_l683_80b808841d_4 = local_t2p_l683_80b808841d_4._value if not local_t2p_l683_80b808841d_4._state else local_t2p_l683_80b808841d_4.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_bc23c8b883, unit_071eec8ac670, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_bc23c8b883:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_3 as unit_071eec8ac670
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_bc23c8b883 = True
    try:
        value_6 = local_t2p_l679_59386d15de_0
        value_7 = local_t2p_l683_80b808841d_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l680_60d4bff0cf_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l681_68a5fc9c41_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l683_80b808841d_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_545c5ab703(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_7495217276 = False
def fn____npm_cache_packages_087394cbb9aede56c3_7495217276(state, local_t2p_l923_8eaca52f49_0, local_t2p_l924_90476d8159_1, local_t2p_l925_62f5dd8f2e_2, local_t2p_l926_b296909323_3, local_t2p_l927_7bd715d3ff_4, local_t2p_l928_9ea648a8e3_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_7495217276"
    if not _by_value:
        local_t2p_l923_8eaca52f49_0 = local_t2p_l923_8eaca52f49_0._value if not local_t2p_l923_8eaca52f49_0._state else local_t2p_l923_8eaca52f49_0.get()
        local_t2p_l924_90476d8159_1 = local_t2p_l924_90476d8159_1._value if not local_t2p_l924_90476d8159_1._state else local_t2p_l924_90476d8159_1.get()
        local_t2p_l925_62f5dd8f2e_2 = local_t2p_l925_62f5dd8f2e_2._value if not local_t2p_l925_62f5dd8f2e_2._state else local_t2p_l925_62f5dd8f2e_2.get()
        local_t2p_l926_b296909323_3 = local_t2p_l926_b296909323_3._value if not local_t2p_l926_b296909323_3._state else local_t2p_l926_b296909323_3.get()
        local_t2p_l928_9ea648a8e3_5 = local_t2p_l928_9ea648a8e3_5._value if not local_t2p_l928_9ea648a8e3_5._state else local_t2p_l928_9ea648a8e3_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_7495217276, unit_071eec8ac670, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_7495217276:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_3 as unit_071eec8ac670
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_7495217276 = True
    try:
        value_7 = local_t2p_l923_8eaca52f49_0
        value_8 = local_t2p_l924_90476d8159_1
        value_9 = local_t2p_l928_9ea648a8e3_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l925_62f5dd8f2e_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l926_b296909323_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l928_9ea648a8e3_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l928_9ea648a8e3_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = unit_071eec8ac670.fn____npm_cache_packages_087394cbb9aede56c3_ca588b8067(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_19180d3b7c = False
def fn____npm_cache_packages_087394cbb9aede56c3_19180d3b7c(state, local_t2p_l1403_a9d081a42f_0, local_t2p_l1404_188807efad_1, local_t2p_l1405_b7bec9590d_2, local_t2p_l1406_76b3f97177_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_19180d3b7c"
    if not _by_value:
        local_t2p_l1403_a9d081a42f_0 = local_t2p_l1403_a9d081a42f_0._value if not local_t2p_l1403_a9d081a42f_0._state else local_t2p_l1403_a9d081a42f_0.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_19180d3b7c, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_19180d3b7c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_19180d3b7c = True
    try:
        value_5 = local_t2p_l1403_a9d081a42f_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        return value_6
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_087394cbb9aede56c3_05201a75f9(state, local_t2p_l1407_8ae3dcc2cb_0, local_t2p_l1408_9f7670c680_1, local_t2p_l1409_8ad94046d1_2, local_t2p_l1410_94bf5acd57_3, local_t2p_l1411_4909ad9f3c_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_05201a75f9"
    if not _by_value:
        local_t2p_l1407_8ae3dcc2cb_0 = local_t2p_l1407_8ae3dcc2cb_0._value if not local_t2p_l1407_8ae3dcc2cb_0._state else local_t2p_l1407_8ae3dcc2cb_0.get()
        local_t2p_l1408_9f7670c680_1 = local_t2p_l1408_9f7670c680_1._value if not local_t2p_l1408_9f7670c680_1._state else local_t2p_l1408_9f7670c680_1.get()
        local_t2p_l1409_8ad94046d1_2 = local_t2p_l1409_8ad94046d1_2._value if not local_t2p_l1409_8ad94046d1_2._state else local_t2p_l1409_8ad94046d1_2.get()
        local_t2p_l1411_4909ad9f3c_4 = local_t2p_l1411_4909ad9f3c_4._value if not local_t2p_l1411_4909ad9f3c_4._state else local_t2p_l1411_4909ad9f3c_4.get()
    try:
        value_6 = local_t2p_l1407_8ae3dcc2cb_0
        value_7 = local_t2p_l1411_4909ad9f3c_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1408_9f7670c680_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1409_8ad94046d1_2
        value_12 = _Cell(value_11)
        value_13 = fn____npm_cache_packages_087394cbb9aede56c3_19180d3b7c(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_137b03b71c = False
def fn____npm_cache_packages_087394cbb9aede56c3_137b03b71c(state, local_t2p_l1603_f1dcd035a8_0, local_t2p_l1604_f70011fe1b_1, local_t2p_l1605_60750d9a57_2, local_t2p_l1606_9baef8b129_3, local_t2p_l1607_c66fa577de_4, local_t2p_l1608_e83a8139ff_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_137b03b71c"
    if not _by_value:
        local_t2p_l1603_f1dcd035a8_0 = local_t2p_l1603_f1dcd035a8_0._value if not local_t2p_l1603_f1dcd035a8_0._state else local_t2p_l1603_f1dcd035a8_0.get()
        local_t2p_l1604_f70011fe1b_1 = local_t2p_l1604_f70011fe1b_1._value if not local_t2p_l1604_f70011fe1b_1._state else local_t2p_l1604_f70011fe1b_1.get()
        local_t2p_l1608_e83a8139ff_5 = local_t2p_l1608_e83a8139ff_5._value if not local_t2p_l1608_e83a8139ff_5._state else local_t2p_l1608_e83a8139ff_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_137b03b71c, unit_232313f05355, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_137b03b71c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_137b03b71c = True
    try:
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1609_1393d963e2_7 = value_7
        value_9 = local_t2p_l1609_1393d963e2_7
        value_10 = local_t2p_l1603_f1dcd035a8_0
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10, True)
        value_12 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_9, value_11, True)
        value_13 = local_t2p_l1609_1393d963e2_7
        value_14 = local_t2p_l1608_e83a8139ff_5
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_13, value_14, True)
        value_16 = local_t2p_l1609_1393d963e2_7
        value_17 = value_16
        local_t2p_l1610_c5bb484954_17 = value_17
        value_19 = local_t2p_l1603_f1dcd035a8_0
        value_20 = local_t2p_l1610_c5bb484954_17
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_19, value_20, True)
        value_22 = local_t2p_l1610_c5bb484954_17
        value_23 = value_22
        value_24 = value_23
        value_25 = local_t2p_l1608_e83a8139ff_5
        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_25, "storage", True)
        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
        if value_27:
            value_28 = local_t2p_l1608_e83a8139ff_5
            value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_28, "storage", True)
            local_t2p_l1611_a7bad2e2da_29 = value_29
            value_31 = local_t2p_l1604_f70011fe1b_1
            value_32 = local_t2p_l1611_a7bad2e2da_29
            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_31, value_32, True)
            value_34 = local_t2p_l1611_a7bad2e2da_29
            value_35 = value_34
            value_36 = value_35
        else:
            pass
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_37
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_b4210a4e7a = False
def fn____npm_cache_packages_087394cbb9aede56c3_b4210a4e7a(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_b4210a4e7a"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_b4210a4e7a, unit_cd8f1bf3f4c0
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_b4210a4e7a:
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_b4210a4e7a = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_4676c1257b
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_087394cbb9aede56c3_76be61176d = False
def fn____npm_cache_packages_087394cbb9aede56c3_76be61176d(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_76be61176d"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_76be61176d, unit_73e301235121, unit_b3812b289ee3
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_76be61176d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_8 as unit_b3812b289ee3
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_76be61176d = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_b9fa6d5da4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_b9fa6d5da4, invoke, clone, state._function_code(unit_b3812b289ee3.fn____npm_cache_packages_087394cbb9aede56c3_b9fa6d5da4), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_087394cbb9aede56c3ea8e8b24b7e59698e4ce11d7481957f01f7ea8f75d52c21f785e52fd4679ab49260ac9d1a93d541c54197213450c3ccc6d0b2e7ac1d697_package_esm_middleware_mjs:9176", "createJSONStorage", 2.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
