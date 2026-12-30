# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_28f0725488 = False
def fn____npm_cache_packages_e149b34141797f1bdf_28f0725488(state, local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, local_t2p_l82_620cd159b2_2, local_t2p_l83_8862fa430a_3, local_t2p_l84_b80febd6a6_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_28f0725488"
    if not _by_value:
        local_t2p_l80_57d75c6e32_0 = local_t2p_l80_57d75c6e32_0._value if not local_t2p_l80_57d75c6e32_0._state else local_t2p_l80_57d75c6e32_0.get()
        local_t2p_l81_ac80d6242e_1 = local_t2p_l81_ac80d6242e_1._value if not local_t2p_l81_ac80d6242e_1._state else local_t2p_l81_ac80d6242e_1.get()
        local_t2p_l82_620cd159b2_2 = local_t2p_l82_620cd159b2_2._value if not local_t2p_l82_620cd159b2_2._state else local_t2p_l82_620cd159b2_2.get()
        local_t2p_l84_b80febd6a6_4 = local_t2p_l84_b80febd6a6_4._value if not local_t2p_l84_b80febd6a6_4._state else local_t2p_l84_b80febd6a6_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_28f0725488, unit_51fda80c043a, unit_aec0e51b2d6e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_28f0725488:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_3 as unit_aec0e51b2d6e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_28f0725488 = True
    try:
        value_6 = local_t2p_l80_57d75c6e32_0
        value_7 = local_t2p_l84_b80febd6a6_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l81_ac80d6242e_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l82_620cd159b2_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l84_b80febd6a6_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_6579084ba4(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_01cdc5b622 = False
def fn____npm_cache_packages_e149b34141797f1bdf_01cdc5b622(state, local_t2p_l140_e536a2cffc_0, local_t2p_l141_870182163f_1, local_t2p_l142_7614050236_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_01cdc5b622"
    if not _by_value:
        local_t2p_l140_e536a2cffc_0 = local_t2p_l140_e536a2cffc_0._value if not local_t2p_l140_e536a2cffc_0._state else local_t2p_l140_e536a2cffc_0.get()
        local_t2p_l141_870182163f_1 = local_t2p_l141_870182163f_1._value if not local_t2p_l141_870182163f_1._state else local_t2p_l141_870182163f_1.get()
        local_t2p_l142_7614050236_2 = local_t2p_l142_7614050236_2._value if not local_t2p_l142_7614050236_2._state else local_t2p_l142_7614050236_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_01cdc5b622, unit_a28d0c353178, unit_a3f5c78ce292, unit_aec0e51b2d6e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_01cdc5b622:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_3 as unit_aec0e51b2d6e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_01cdc5b622 = True
    try:
        value_4 = local_t2p_l142_7614050236_2
        value_5 = local_t2p_l142_7614050236_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "result_1191", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "value", True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_7, True)
        value_9 = local_t2p_l142_7614050236_2
        value_10 = local_t2p_l140_e536a2cffc_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l141_870182163f_1
        value_13 = _Cell(value_12)
        def value_14(capture0, capture1):
            def invoke(argument2):
                return unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_1c597ed479(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_15 = capture0._value if not capture0._state else capture0.get()
                value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _Cell(value_18)
                return value_14(value_17, value_19)
            return _Function(unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_1c597ed479, invoke, clone, state._function_code(unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_1c597ed479), (state, capture0, capture1,))
        value_20 = value_14(value_11, value_13)
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_790e8d9f1a = False
def fn____npm_cache_packages_e149b34141797f1bdf_790e8d9f1a(state, local_t2p_l161_56399994a4_0, local_t2p_l162_8080691cd2_1, local_t2p_l163_2b47db7f96_2, local_t2p_l164_eedf7b2887_3, local_t2p_l165_e9f40e69ab_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_790e8d9f1a"
    if not _by_value:
        local_t2p_l161_56399994a4_0 = local_t2p_l161_56399994a4_0._value if not local_t2p_l161_56399994a4_0._state else local_t2p_l161_56399994a4_0.get()
        local_t2p_l165_e9f40e69ab_4 = local_t2p_l165_e9f40e69ab_4._value if not local_t2p_l165_e9f40e69ab_4._state else local_t2p_l165_e9f40e69ab_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_790e8d9f1a, unit_05c5b9600a1d, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_790e8d9f1a:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_790e8d9f1a = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6, True)
        local_t2p_l166_17780fbaaa_7 = value_7
        value_9 = local_t2p_l166_17780fbaaa_7
        value_10 = "finalizeIssue"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l167_539316a31d_12 = value_12
        value_14 = local_t2p_l166_17780fbaaa_7
        value_15 = local_t2p_l167_539316a31d_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l168_b0cb593167_16 = value_16
        value_18 = local_t2p_l168_b0cb593167_16
        value_19 = local_t2p_l166_17780fbaaa_7
        value_20 = local_t2p_l167_539316a31d_12
        value_21 = local_t2p_l165_e9f40e69ab_4
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l161_56399994a4_0
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23, True)
        value_25 = _Cell(value_24)
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l169_cfb1510321_27 = value_27
        value_29 = local_t2p_l169_cfb1510321_27
        value_30 = "config"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l170_ee05324780_32 = value_32
        value_34 = local_t2p_l169_cfb1510321_27
        value_35 = local_t2p_l170_ee05324780_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l171_a234491217_36 = value_36
        value_38 = local_t2p_l171_a234491217_36
        value_39 = local_t2p_l169_cfb1510321_27
        value_40 = local_t2p_l170_ee05324780_32
        value_41 = _Vector([], 0)
        local_t2p_l172_329f1406cf_41 = _Cell(value_41)
        value_43 = local_t2p_l172_329f1406cf_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_44, True)
        value_46 = value_45
        value_47 = _Cell(value_46)
        value_48 = _Vector([value_22, value_25, value_47], 3)
        local_t2p_l173_06567c6827_48 = _Cell(value_48)
        value_50 = local_t2p_l173_06567c6827_48
        value_51 = value_50
        value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_51, True)
        value_53 = value_52
        return value_53
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6d3c7f0668 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6d3c7f0668(state, local_t2p_l198_da5bf2b888_0, local_t2p_l199_7c77063e68_1, local_t2p_l200_41909c15b8_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d3c7f0668"
    if not _by_value:
        local_t2p_l198_da5bf2b888_0 = local_t2p_l198_da5bf2b888_0._value if not local_t2p_l198_da5bf2b888_0._state else local_t2p_l198_da5bf2b888_0.get()
        local_t2p_l199_7c77063e68_1 = local_t2p_l199_7c77063e68_1._value if not local_t2p_l199_7c77063e68_1._state else local_t2p_l199_7c77063e68_1.get()
        local_t2p_l200_41909c15b8_2 = local_t2p_l200_41909c15b8_2._value if not local_t2p_l200_41909c15b8_2._state else local_t2p_l200_41909c15b8_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d3c7f0668, unit_9d4e3b4a2f2b, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d3c7f0668:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_8 as unit_9d4e3b4a2f2b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d3c7f0668 = True
    try:
        value_4 = local_t2p_l200_41909c15b8_2
        value_5 = local_t2p_l200_41909c15b8_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        local_t2p_l201_6cec617665_6 = value_6
        value_8 = local_t2p_l200_41909c15b8_2
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_8, "result_1191", True)
        value_10 = local_t2p_l201_6cec617665_6
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_9, value_10, True)
        value_12 = local_t2p_l201_6cec617665_6
        value_13 = value_12
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_13, True)
        value_15 = local_t2p_l200_41909c15b8_2
        value_16 = local_t2p_l198_da5bf2b888_0
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l199_7c77063e68_1
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1):
            def invoke(argument2):
                return unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_a038639ede(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = _Cell(value_24)
                return value_20(value_23, value_25)
            return _Function(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_a038639ede, invoke, clone, state._function_code(unit_9d4e3b4a2f2b.fn____npm_cache_packages_e149b34141797f1bdf_a038639ede), (state, capture0, capture1,))
        value_26 = value_20(value_17, value_19)
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_26, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_18e025a355 = False
def fn____npm_cache_packages_e149b34141797f1bdf_18e025a355(state, local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1, local_t2p_l254_9eb1c5a67d_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_18e025a355"
    if not _by_value:
        local_t2p_l252_8ef0626be3_0 = local_t2p_l252_8ef0626be3_0._value if not local_t2p_l252_8ef0626be3_0._state else local_t2p_l252_8ef0626be3_0.get()
        local_t2p_l253_976a7ba71d_1 = local_t2p_l253_976a7ba71d_1._value if not local_t2p_l253_976a7ba71d_1._state else local_t2p_l253_976a7ba71d_1.get()
        local_t2p_l254_9eb1c5a67d_2 = local_t2p_l254_9eb1c5a67d_2._value if not local_t2p_l254_9eb1c5a67d_2._state else local_t2p_l254_9eb1c5a67d_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_18e025a355, unit_a28d0c353178, unit_aec0e51b2d6e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_18e025a355:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_3 as unit_aec0e51b2d6e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_18e025a355 = True
    try:
        value_4 = local_t2p_l254_9eb1c5a67d_2
        value_5 = local_t2p_l254_9eb1c5a67d_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "@t2:async:1082:1087:parameterInput", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_6, True)
        value_8 = local_t2p_l254_9eb1c5a67d_2
        value_9 = local_t2p_l252_8ef0626be3_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l253_976a7ba71d_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_3ed4c2cca7(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                value_17 = capture1._value if not capture1._state else capture1.get()
                value_18 = _Cell(value_17)
                return value_13(value_16, value_18)
            return _Function(unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_3ed4c2cca7, invoke, clone, state._function_code(unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_3ed4c2cca7), (state, capture0, capture1,))
        value_19 = value_13(value_10, value_12)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f4f9225ee3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f4f9225ee3(state, local_t2p_l300_5837fcac6d_0, local_t2p_l301_ffbfeb1fe0_1, local_t2p_l302_10e8864d93_2, local_t2p_l303_3e82642130_3, local_t2p_l304_f7bf752b09_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f4f9225ee3"
    if not _by_value:
        local_t2p_l300_5837fcac6d_0 = local_t2p_l300_5837fcac6d_0._value if not local_t2p_l300_5837fcac6d_0._state else local_t2p_l300_5837fcac6d_0.get()
        local_t2p_l301_ffbfeb1fe0_1 = local_t2p_l301_ffbfeb1fe0_1._value if not local_t2p_l301_ffbfeb1fe0_1._state else local_t2p_l301_ffbfeb1fe0_1.get()
        local_t2p_l302_10e8864d93_2 = local_t2p_l302_10e8864d93_2._value if not local_t2p_l302_10e8864d93_2._state else local_t2p_l302_10e8864d93_2.get()
        local_t2p_l304_f7bf752b09_4 = local_t2p_l304_f7bf752b09_4._value if not local_t2p_l304_f7bf752b09_4._state else local_t2p_l304_f7bf752b09_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4f9225ee3, unit_02428befb117, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4f9225ee3:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_a as unit_02428befb117
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4f9225ee3 = True
    try:
        value_6 = local_t2p_l300_5837fcac6d_0
        value_7 = local_t2p_l304_f7bf752b09_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l301_ffbfeb1fe0_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l302_10e8864d93_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l304_f7bf752b09_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l304_f7bf752b09_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = local_t2p_l304_f7bf752b09_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 2.0, True)
        value_19 = unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_ed7b2b3493(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7e55e8776a = False
def fn____npm_cache_packages_e149b34141797f1bdf_7e55e8776a(state, local_t2p_l309_1a90556cb8_0, local_t2p_l310_3975a271aa_1, local_t2p_l311_53ad2dc0e0_2, local_t2p_l312_ab6f8b126c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7e55e8776a"
    if not _by_value:
        local_t2p_l309_1a90556cb8_0 = local_t2p_l309_1a90556cb8_0._value if not local_t2p_l309_1a90556cb8_0._state else local_t2p_l309_1a90556cb8_0.get()
        local_t2p_l310_3975a271aa_1 = local_t2p_l310_3975a271aa_1._value if not local_t2p_l310_3975a271aa_1._state else local_t2p_l310_3975a271aa_1.get()
        local_t2p_l312_ab6f8b126c_3 = local_t2p_l312_ab6f8b126c_3._value if not local_t2p_l312_ab6f8b126c_3._state else local_t2p_l312_ab6f8b126c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e55e8776a, unit_51fda80c043a, unit_aec0e51b2d6e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e55e8776a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_3 as unit_aec0e51b2d6e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e55e8776a = True
    try:
        value_5 = local_t2p_l312_ab6f8b126c_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l309_1a90556cb8_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l310_3975a271aa_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l312_ab6f8b126c_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_aec0e51b2d6e.fn____npm_cache_packages_e149b34141797f1bdf_047d04fb69(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8991815dc2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8991815dc2(state, local_t2p_l531_fc838e851f_0, local_t2p_l532_691e756ac2_1, local_t2p_l533_ecda6dd5e5_2, local_t2p_l534_4bfc2a95c8_3, local_t2p_l535_ce7ac7303c_4, local_t2p_l536_9efe786c56_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8991815dc2"
    if not _by_value:
        local_t2p_l531_fc838e851f_0 = local_t2p_l531_fc838e851f_0._value if not local_t2p_l531_fc838e851f_0._state else local_t2p_l531_fc838e851f_0.get()
        local_t2p_l532_691e756ac2_1 = local_t2p_l532_691e756ac2_1._value if not local_t2p_l532_691e756ac2_1._state else local_t2p_l532_691e756ac2_1.get()
        local_t2p_l533_ecda6dd5e5_2 = local_t2p_l533_ecda6dd5e5_2._value if not local_t2p_l533_ecda6dd5e5_2._state else local_t2p_l533_ecda6dd5e5_2.get()
        local_t2p_l534_4bfc2a95c8_3 = local_t2p_l534_4bfc2a95c8_3._value if not local_t2p_l534_4bfc2a95c8_3._state else local_t2p_l534_4bfc2a95c8_3.get()
        local_t2p_l536_9efe786c56_5 = local_t2p_l536_9efe786c56_5._value if not local_t2p_l536_9efe786c56_5._state else local_t2p_l536_9efe786c56_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8991815dc2, unit_51fda80c043a, unit_e3124f21a6ed
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8991815dc2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_2 as unit_e3124f21a6ed
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8991815dc2 = True
    try:
        value_7 = local_t2p_l531_fc838e851f_0
        value_8 = local_t2p_l532_691e756ac2_1
        value_9 = local_t2p_l536_9efe786c56_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l533_ecda6dd5e5_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l534_4bfc2a95c8_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l536_9efe786c56_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l536_9efe786c56_5
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = local_t2p_l536_9efe786c56_5
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 2.0, True)
        value_21 = local_t2p_l536_9efe786c56_5
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 3.0, True)
        value_23 = unit_e3124f21a6ed.fn____npm_cache_packages_e149b34141797f1bdf_fc36d9c395(state, value_7, value_8, value_10, value_12, value_14, value_16, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6f8036f4fd = False
def fn____npm_cache_packages_e149b34141797f1bdf_6f8036f4fd(state, local_t2p_l727_e2574c6b2b_0, local_t2p_l728_caa1846780_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6f8036f4fd"
    if not _by_value:
        local_t2p_l727_e2574c6b2b_0 = local_t2p_l727_e2574c6b2b_0._value if not local_t2p_l727_e2574c6b2b_0._state else local_t2p_l727_e2574c6b2b_0.get()
        local_t2p_l728_caa1846780_1 = local_t2p_l728_caa1846780_1._value if not local_t2p_l728_caa1846780_1._state else local_t2p_l728_caa1846780_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f8036f4fd, unit_a28d0c353178, unit_fb5019f0c468
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f8036f4fd:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_4 as unit_fb5019f0c468
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f8036f4fd = True
    try:
        value_3 = local_t2p_l728_caa1846780_1
        value_4 = local_t2p_l728_caa1846780_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "ctx_7828", value_5, True)
        value_7 = local_t2p_l728_caa1846780_1
        value_8 = local_t2p_l727_e2574c6b2b_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_641576b4bb(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_641576b4bb, invoke, clone, state._function_code(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_641576b4bb), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_440fefb8e2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_440fefb8e2(state, local_t2p_l735_f2e3b34d93_0, local_t2p_l736_ceda6febf0_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_440fefb8e2"
    if not _by_value:
        local_t2p_l735_f2e3b34d93_0 = local_t2p_l735_f2e3b34d93_0._value if not local_t2p_l735_f2e3b34d93_0._state else local_t2p_l735_f2e3b34d93_0.get()
        local_t2p_l736_ceda6febf0_1 = local_t2p_l736_ceda6febf0_1._value if not local_t2p_l736_ceda6febf0_1._state else local_t2p_l736_ceda6febf0_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_440fefb8e2, unit_a1cb8cd74ab7, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_440fefb8e2:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_b as unit_a1cb8cd74ab7
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_440fefb8e2 = True
    try:
        value_3 = local_t2p_l736_ceda6febf0_1
        value_4 = local_t2p_l736_ceda6febf0_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, "_ctx_7807", value_5, True)
        value_7 = local_t2p_l736_ceda6febf0_1
        value_8 = local_t2p_l735_f2e3b34d93_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_0dc2fe66ef(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_0dc2fe66ef, invoke, clone, state._function_code(unit_a1cb8cd74ab7.fn____npm_cache_packages_e149b34141797f1bdf_0dc2fe66ef), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_14, True)
        return None
    except _Return as returned:
        return returned.value
