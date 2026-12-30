# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_a5e16ff36c = False
def fn____npm_cache_packages_e149b34141797f1bdf_a5e16ff36c(state, local_t2p_l6_67104717c4_0, local_t2p_l7_cf2c831fd4_1, local_t2p_l8_73d7c64049_2, local_t2p_l9_48b1474cb7_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a5e16ff36c"
    if not _by_value:
        local_t2p_l9_48b1474cb7_3 = local_t2p_l9_48b1474cb7_3._value if not local_t2p_l9_48b1474cb7_3._state else local_t2p_l9_48b1474cb7_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5e16ff36c, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_cad46ea5357d, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5e16ff36c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_d as unit_cad46ea5357d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5e16ff36c = True
    try:
        value_5 = local_t2p_l9_48b1474cb7_3
        local_t2p_l10_bfb1783f2d_5 = value_5
        value_7 = local_t2p_l10_bfb1783f2d_5
        value_8 = "map"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l11_3de17e38ad_10 = value_10
        value_12 = local_t2p_l10_bfb1783f2d_5
        value_13 = local_t2p_l11_3de17e38ad_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l12_ce5cecb714_14 = value_14
        value_16 = local_t2p_l12_ce5cecb714_14
        value_17 = local_t2p_l10_bfb1783f2d_5
        value_18 = local_t2p_l11_3de17e38ad_10
        def value_19():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_cad46ea5357d.fn____npm_cache_packages_e149b34141797f1bdf_5497a6b5a9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_19()
            return _Function(unit_cad46ea5357d.fn____npm_cache_packages_e149b34141797f1bdf_5497a6b5a9, invoke, clone, state._function_code(unit_cad46ea5357d.fn____npm_cache_packages_e149b34141797f1bdf_5497a6b5a9), (state, ))
        value_20 = value_19()
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(iss) => (iss.path ? { ...iss, path: iss.path.slice() } : { ...iss })", False, True, value_20, True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l13_7c5e0b83ce_23 = _Cell(value_23)
        value_25 = local_t2p_l13_7c5e0b83ce_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_26, True)
        value_28 = value_27
        return value_28
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_29
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5b5b735e89 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5b5b735e89(state, local_t2p_l298_485020c907_0, local_t2p_l299_75376850f1_1, local_t2p_l300_5837fcac6d_2, local_t2p_l301_ffbfeb1fe0_3, local_t2p_l302_10e8864d93_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5b5b735e89"
    if not _by_value:
        local_t2p_l298_485020c907_0 = local_t2p_l298_485020c907_0._value if not local_t2p_l298_485020c907_0._state else local_t2p_l298_485020c907_0.get()
        local_t2p_l299_75376850f1_1 = local_t2p_l299_75376850f1_1._value if not local_t2p_l299_75376850f1_1._state else local_t2p_l299_75376850f1_1.get()
        local_t2p_l300_5837fcac6d_2 = local_t2p_l300_5837fcac6d_2._value if not local_t2p_l300_5837fcac6d_2._state else local_t2p_l300_5837fcac6d_2.get()
        local_t2p_l302_10e8864d93_4 = local_t2p_l302_10e8864d93_4._value if not local_t2p_l302_10e8864d93_4._state else local_t2p_l302_10e8864d93_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b5b735e89, unit_51fda80c043a, unit_9be7310ff9d5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b5b735e89:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_c as unit_9be7310ff9d5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b5b735e89 = True
    try:
        value_6 = local_t2p_l298_485020c907_0
        value_7 = local_t2p_l302_10e8864d93_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l299_75376850f1_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l300_5837fcac6d_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l302_10e8864d93_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = local_t2p_l302_10e8864d93_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
        value_17 = unit_9be7310ff9d5.fn____npm_cache_packages_e149b34141797f1bdf_b7773a0014(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e2d1d6d4c8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e2d1d6d4c8(state, local_t2p_l450_ac16e4845a_0, local_t2p_l451_be64301109_1, local_t2p_l452_bb5b1c697e_2, local_t2p_l453_89415d9cf4_3, local_t2p_l454_5c168e2a85_4, local_t2p_l455_0676711305_5, local_t2p_l456_b9221b7e47_6, local_t2p_l457_5c93c63624_7, local_t2p_l458_738c2d6f83_8, local_t2p_l459_f025a8fe43_9, local_t2p_l460_9b507ad7c4_10, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e2d1d6d4c8"
    if not _by_value:
        local_t2p_l450_ac16e4845a_0 = local_t2p_l450_ac16e4845a_0._value if not local_t2p_l450_ac16e4845a_0._state else local_t2p_l450_ac16e4845a_0.get()
        local_t2p_l451_be64301109_1 = local_t2p_l451_be64301109_1._value if not local_t2p_l451_be64301109_1._state else local_t2p_l451_be64301109_1.get()
        local_t2p_l452_bb5b1c697e_2 = local_t2p_l452_bb5b1c697e_2._value if not local_t2p_l452_bb5b1c697e_2._state else local_t2p_l452_bb5b1c697e_2.get()
        local_t2p_l453_89415d9cf4_3 = local_t2p_l453_89415d9cf4_3._value if not local_t2p_l453_89415d9cf4_3._state else local_t2p_l453_89415d9cf4_3.get()
        local_t2p_l454_5c168e2a85_4 = local_t2p_l454_5c168e2a85_4._value if not local_t2p_l454_5c168e2a85_4._state else local_t2p_l454_5c168e2a85_4.get()
        local_t2p_l455_0676711305_5 = local_t2p_l455_0676711305_5._value if not local_t2p_l455_0676711305_5._state else local_t2p_l455_0676711305_5.get()
        local_t2p_l456_b9221b7e47_6 = local_t2p_l456_b9221b7e47_6._value if not local_t2p_l456_b9221b7e47_6._state else local_t2p_l456_b9221b7e47_6.get()
        local_t2p_l457_5c93c63624_7 = local_t2p_l457_5c93c63624_7._value if not local_t2p_l457_5c93c63624_7._state else local_t2p_l457_5c93c63624_7.get()
        local_t2p_l458_738c2d6f83_8 = local_t2p_l458_738c2d6f83_8._value if not local_t2p_l458_738c2d6f83_8._state else local_t2p_l458_738c2d6f83_8.get()
        local_t2p_l460_9b507ad7c4_10 = local_t2p_l460_9b507ad7c4_10._value if not local_t2p_l460_9b507ad7c4_10._state else local_t2p_l460_9b507ad7c4_10.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2d1d6d4c8, unit_51fda80c043a, unit_dd267c808d1e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2d1d6d4c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_e as unit_dd267c808d1e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2d1d6d4c8 = True
    try:
        value_12 = local_t2p_l450_ac16e4845a_0
        value_13 = local_t2p_l451_be64301109_1
        value_14 = local_t2p_l452_bb5b1c697e_2
        value_15 = local_t2p_l453_89415d9cf4_3
        value_16 = local_t2p_l454_5c168e2a85_4
        value_17 = local_t2p_l455_0676711305_5
        value_18 = local_t2p_l456_b9221b7e47_6
        value_19 = local_t2p_l460_9b507ad7c4_10
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l457_5c93c63624_7
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l458_738c2d6f83_8
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l460_9b507ad7c4_10
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_25, 0.0, True)
        value_27 = local_t2p_l460_9b507ad7c4_10
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_27, 1.0, True)
        value_29 = unit_dd267c808d1e.fn____npm_cache_packages_e149b34141797f1bdf_d34a614abc(state, value_12, value_13, value_14, value_15, value_16, value_17, value_18, value_20, value_22, value_24, value_26, value_28, True)
        return value_29
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6bcccf9efb = False
def fn____npm_cache_packages_e149b34141797f1bdf_6bcccf9efb(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6bcccf9efb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6bcccf9efb, unit_8b34cb6ffd73
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6bcccf9efb:
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6bcccf9efb = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_374c6076d6
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
