# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_a58423444e = False
def fn____npm_cache_packages_e149b34141797f1bdf_a58423444e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a58423444e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a58423444e, unit_05c5b9600a1d, unit_27fa1200fdb8, unit_6748c8aed5c7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a58423444e:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import errors_9b5c07b2a9 as unit_6748c8aed5c7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a58423444e = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_f22ce6e7df
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = _Vector([value_2, value_4, value_6], 3)
        local_t2p_l64_adcd6ff785_7 = _Cell(value_7)
        value_9 = local_t2p_l64_adcd6ff785_7
        return value_9
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_c968f165a7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c968f165a7"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l66_5e235f308e_1 = _Cell(value_1)
        value_3 = local_t2p_l66_5e235f308e_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3768982302 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3768982302(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3768982302"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3768982302, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3768982302:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3768982302 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_164045d242 = False
def fn____npm_cache_packages_e149b34141797f1bdf_164045d242(state, local_t2p_l202_29620d5fd4_0, local_t2p_l203_4e0e49947a_1, local_t2p_l204_5d2babe075_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_164045d242"
    if not _by_value:
        local_t2p_l202_29620d5fd4_0 = local_t2p_l202_29620d5fd4_0._value if not local_t2p_l202_29620d5fd4_0._state else local_t2p_l202_29620d5fd4_0.get()
        local_t2p_l203_4e0e49947a_1 = local_t2p_l203_4e0e49947a_1._value if not local_t2p_l203_4e0e49947a_1._state else local_t2p_l203_4e0e49947a_1.get()
        local_t2p_l204_5d2babe075_2 = local_t2p_l204_5d2babe075_2._value if not local_t2p_l204_5d2babe075_2._state else local_t2p_l204_5d2babe075_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_164045d242, unit_36bc92ef753e, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_164045d242:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_0 as unit_36bc92ef753e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_164045d242 = True
    try:
        value_4 = local_t2p_l204_5d2babe075_2
        value_5 = local_t2p_l204_5d2babe075_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = local_t2p_l202_29620d5fd4_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l203_4e0e49947a_1
        value_10 = _Cell(value_9)
        def value_11(capture0, capture1):
            def invoke(argument2):
                return unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_6d3c7f0668(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _storage._copy_e18b50ad06c684(value_12, True)
                value_14 = _Cell(value_13)
                value_15 = capture1._value if not capture1._state else capture1.get()
                value_16 = _Cell(value_15)
                return value_11(value_14, value_16)
            return _Function(unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_6d3c7f0668, invoke, clone, state._function_code(unit_36bc92ef753e.fn____npm_cache_packages_e149b34141797f1bdf_6d3c7f0668), (state, capture0, capture1,))
        value_17 = value_11(value_8, value_10)
        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_4, value_6, value_17, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9f7b1a0c81 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9f7b1a0c81(state, local_t2p_l246_0cb76d6b74_0, local_t2p_l247_8ba40fafca_1, local_t2p_l248_babe08786a_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9f7b1a0c81"
    if not _by_value:
        local_t2p_l246_0cb76d6b74_0 = local_t2p_l246_0cb76d6b74_0._value if not local_t2p_l246_0cb76d6b74_0._state else local_t2p_l246_0cb76d6b74_0.get()
        local_t2p_l247_8ba40fafca_1 = local_t2p_l247_8ba40fafca_1._value if not local_t2p_l247_8ba40fafca_1._state else local_t2p_l247_8ba40fafca_1.get()
        local_t2p_l248_babe08786a_2 = local_t2p_l248_babe08786a_2._value if not local_t2p_l248_babe08786a_2._state else local_t2p_l248_babe08786a_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9f7b1a0c81, unit_02428befb117, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9f7b1a0c81:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_a as unit_02428befb117
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9f7b1a0c81 = True
    try:
        value_4 = local_t2p_l248_babe08786a_2
        value_5 = local_t2p_l248_babe08786a_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "@t2:async:1089:1093:parameterInput", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_6, True)
        value_8 = local_t2p_l248_babe08786a_2
        value_9 = local_t2p_l246_0cb76d6b74_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l247_8ba40fafca_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_b333834b89(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _storage._copy_e18b50ad06c684(value_14, True)
                value_16 = _Cell(value_15)
                value_17 = capture1._value if not capture1._state else capture1.get()
                value_18 = _Cell(value_17)
                return value_13(value_16, value_18)
            return _Function(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_b333834b89, invoke, clone, state._function_code(unit_02428befb117.fn____npm_cache_packages_e149b34141797f1bdf_b333834b89), (state, capture0, capture1,))
        value_19 = value_13(value_10, value_12)
        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_19, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1d6cfcce42 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1d6cfcce42(state, local_t2p_l375_d66d67585e_0, local_t2p_l376_fb16f85676_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1d6cfcce42"
    if not _by_value:
        local_t2p_l376_fb16f85676_1 = local_t2p_l376_fb16f85676_1._value if not local_t2p_l376_fb16f85676_1._state else local_t2p_l376_fb16f85676_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d6cfcce42, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d6cfcce42:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d6cfcce42 = True
    try:
        value_3 = local_t2p_l376_fb16f85676_1
        value_4 = local_t2p_l376_fb16f85676_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_40f6c30588 = False
def fn____npm_cache_packages_e149b34141797f1bdf_40f6c30588(state, local_t2p_l449_a4336b834a_0, local_t2p_l450_ac16e4845a_1, local_t2p_l451_be64301109_2, local_t2p_l452_bb5b1c697e_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_40f6c30588"
    if not _by_value:
        local_t2p_l449_a4336b834a_0 = local_t2p_l449_a4336b834a_0._value if not local_t2p_l449_a4336b834a_0._state else local_t2p_l449_a4336b834a_0.get()
        local_t2p_l450_ac16e4845a_1 = local_t2p_l450_ac16e4845a_1._value if not local_t2p_l450_ac16e4845a_1._state else local_t2p_l450_ac16e4845a_1.get()
        local_t2p_l452_bb5b1c697e_3 = local_t2p_l452_bb5b1c697e_3._value if not local_t2p_l452_bb5b1c697e_3._state else local_t2p_l452_bb5b1c697e_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_40f6c30588, unit_51fda80c043a, unit_5c9e608c7107
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_40f6c30588:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_5 as unit_5c9e608c7107
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_40f6c30588 = True
    try:
        value_5 = local_t2p_l452_bb5b1c697e_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l449_a4336b834a_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l450_ac16e4845a_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l452_bb5b1c697e_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l452_bb5b1c697e_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l452_bb5b1c697e_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_5c9e608c7107.fn____npm_cache_packages_e149b34141797f1bdf_bfd6ff2f07(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f44afc9d9e = False
def fn____npm_cache_packages_e149b34141797f1bdf_f44afc9d9e(state, local_t2p_l591_f4ccb114d8_0, local_t2p_l592_8741627745_1, local_t2p_l593_49880a0aff_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f44afc9d9e"
    if not _by_value:
        local_t2p_l591_f4ccb114d8_0 = local_t2p_l591_f4ccb114d8_0._value if not local_t2p_l591_f4ccb114d8_0._state else local_t2p_l591_f4ccb114d8_0.get()
        local_t2p_l592_8741627745_1 = local_t2p_l592_8741627745_1._value if not local_t2p_l592_8741627745_1._state else local_t2p_l592_8741627745_1.get()
        local_t2p_l593_49880a0aff_2 = local_t2p_l593_49880a0aff_2._value if not local_t2p_l593_49880a0aff_2._state else local_t2p_l593_49880a0aff_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f44afc9d9e, unit_a28d0c353178, unit_fb5019f0c468
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f44afc9d9e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_4 as unit_fb5019f0c468
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f44afc9d9e = True
    try:
        value_4 = local_t2p_l593_49880a0aff_2
        value_5 = local_t2p_l593_49880a0aff_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, "schema_6633", value_6, True)
        value_8 = local_t2p_l593_49880a0aff_2
        value_9 = local_t2p_l591_f4ccb114d8_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l592_8741627745_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_9eada91eab(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_9eada91eab, invoke, clone, state._function_code(unit_fb5019f0c468.fn____npm_cache_packages_e149b34141797f1bdf_9eada91eab), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9d8b2edbdd = False
def fn____npm_cache_packages_e149b34141797f1bdf_9d8b2edbdd(state, local_t2p_l594_2eb9e74e20_0, local_t2p_l595_702cd2a90c_1, local_t2p_l596_a29b823e1a_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9d8b2edbdd"
    if not _by_value:
        local_t2p_l594_2eb9e74e20_0 = local_t2p_l594_2eb9e74e20_0._value if not local_t2p_l594_2eb9e74e20_0._state else local_t2p_l594_2eb9e74e20_0.get()
        local_t2p_l595_702cd2a90c_1 = local_t2p_l595_702cd2a90c_1._value if not local_t2p_l595_702cd2a90c_1._state else local_t2p_l595_702cd2a90c_1.get()
        local_t2p_l596_a29b823e1a_2 = local_t2p_l596_a29b823e1a_2._value if not local_t2p_l596_a29b823e1a_2._state else local_t2p_l596_a29b823e1a_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9d8b2edbdd, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9d8b2edbdd:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9d8b2edbdd = True
    try:
        value_4 = local_t2p_l596_a29b823e1a_2
        value_5 = local_t2p_l596_a29b823e1a_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "@t2:async:6633:6639:parameterInput", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_6, True)
        value_8 = local_t2p_l596_a29b823e1a_2
        value_9 = local_t2p_l594_2eb9e74e20_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l595_702cd2a90c_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return fn____npm_cache_packages_e149b34141797f1bdf_f44afc9d9e(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_f44afc9d9e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_f44afc9d9e), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9f7b9bdabd = False
def fn____npm_cache_packages_e149b34141797f1bdf_9f7b9bdabd(state, local_t2p_l631_a651988f89_0, local_t2p_l632_8be0073996_1, local_t2p_l633_e0a42c7c9f_2, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9f7b9bdabd"
    if not _by_value:
        local_t2p_l631_a651988f89_0 = local_t2p_l631_a651988f89_0._value if not local_t2p_l631_a651988f89_0._state else local_t2p_l631_a651988f89_0.get()
        local_t2p_l632_8be0073996_1 = local_t2p_l632_8be0073996_1._value if not local_t2p_l632_8be0073996_1._state else local_t2p_l632_8be0073996_1.get()
        local_t2p_l633_e0a42c7c9f_2 = local_t2p_l633_e0a42c7c9f_2._value if not local_t2p_l633_e0a42c7c9f_2._state else local_t2p_l633_e0a42c7c9f_2.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9f7b9bdabd, unit_0260a531f05d, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9f7b9bdabd:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_9 as unit_0260a531f05d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9f7b9bdabd = True
    try:
        value_4 = local_t2p_l633_e0a42c7c9f_2
        value_5 = local_t2p_l633_e0a42c7c9f_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, "_params_7071", value_6, True)
        value_8 = local_t2p_l633_e0a42c7c9f_2
        value_9 = local_t2p_l631_a651988f89_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l632_8be0073996_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_374692f94b(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_374692f94b, invoke, clone, state._function_code(unit_0260a531f05d.fn____npm_cache_packages_e149b34141797f1bdf_374692f94b), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a95c2bc106 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a95c2bc106(state, local_t2p_l752_f592c34038_0, local_t2p_l753_373fe7cb50_1, local_t2p_l754_13cbea76dc_2, local_t2p_l755_ee96717f92_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a95c2bc106"
    if not _by_value:
        local_t2p_l755_ee96717f92_3 = local_t2p_l755_ee96717f92_3._value if not local_t2p_l755_ee96717f92_3._state else local_t2p_l755_ee96717f92_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a95c2bc106, unit_ac73ed8aef22, unit_dbbe94e869d8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a95c2bc106:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_6 as unit_dbbe94e869d8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a95c2bc106 = True
    try:
        value_5 = local_t2p_l755_ee96717f92_3
        value_6 = _Cell(value_5)
        def value_7(capture0):
            def invoke(argument1, argument2):
                return unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_0da10fcaea(state, capture0, _Cell(argument1), _Cell(argument2))
            def clone():
                value_8 = capture0._value if not capture0._state else capture0.get()
                value_9 = _storage._copy_e18b50ad06c684(value_8, True)
                value_10 = _Cell(value_9)
                return value_7(value_10)
            return _Function(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_0da10fcaea, invoke, clone, state._function_code(unit_dbbe94e869d8.fn____npm_cache_packages_e149b34141797f1bdf_0da10fcaea), (state, capture0,))
        value_11 = value_7(value_6)
        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "", 3.0, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ea705dfd0a = False
def fn____npm_cache_packages_e149b34141797f1bdf_ea705dfd0a(state, local_t2p_l762_958dc011ef_0, local_t2p_l763_8a8c0ae1d2_1, _by_value=False) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ea705dfd0a"
    if not _by_value:
        local_t2p_l763_8a8c0ae1d2_1 = local_t2p_l763_8a8c0ae1d2_1._value if not local_t2p_l763_8a8c0ae1d2_1._state else local_t2p_l763_8a8c0ae1d2_1.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea705dfd0a, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea705dfd0a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ea705dfd0a = True
    try:
        value_3 = local_t2p_l763_8a8c0ae1d2_1
        value_4 = local_t2p_l763_8a8c0ae1d2_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_27384c0b5c = False
def fn____npm_cache_packages_e149b34141797f1bdf_27384c0b5c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_27384c0b5c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_27384c0b5c, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_27384c0b5c:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_27384c0b5c = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_ce482f7658
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_957ff8ba24 = False
def fn____npm_cache_packages_e149b34141797f1bdf_957ff8ba24(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_957ff8ba24"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_957ff8ba24, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_957ff8ba24:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_957ff8ba24 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_08ecc17eb5
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_920f14d22c = False
def fn____npm_cache_packages_e149b34141797f1bdf_920f14d22c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_920f14d22c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_920f14d22c, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_920f14d22c:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_920f14d22c = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_5ffa2293e9
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6f25e9b059 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6f25e9b059(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6f25e9b059"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f25e9b059, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f25e9b059:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f25e9b059 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "safeDecode", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_358e33af68 = False
def fn____npm_cache_packages_e149b34141797f1bdf_358e33af68(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_358e33af68"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_358e33af68, unit_0c8101eb7a9e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_358e33af68:
        from pcc_npm_zod.units.v4.core.parse_3bee6becd9.functions import part_1 as unit_0c8101eb7a9e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_358e33af68 = True
    try:
        value_1 = unit_0c8101eb7a9e.fn____npm_cache_packages_e149b34141797f1bdf_787170378f(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
