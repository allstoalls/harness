# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_be0b10e15d = False
def fn____npm_cache_packages_e149b34141797f1bdf_be0b10e15d(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_be0b10e15d"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_be0b10e15d, unit_00eb3e0eb282, unit_51fda80c043a, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_be0b10e15d:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_be0b10e15d = True
    try:
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_5, True)
        local_t2p_l5_b0cb50bf84_6 = value_6
        value_8 = local_t2p_l5_b0cb50bf84_6
        value_9 = "_coercedString"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l6_67104717c4_11 = value_11
        value_13 = local_t2p_l5_b0cb50bf84_6
        value_14 = local_t2p_l6_67104717c4_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l7_cf2c831fd4_15 = value_15
        value_17 = local_t2p_l7_cf2c831fd4_15
        value_18 = local_t2p_l5_b0cb50bf84_6
        value_19 = local_t2p_l6_67104717c4_11
        value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_20, True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "ZodString", True)
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l4_683efe3e44_3
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_23, value_25], 2)
        local_t2p_l8_73d7c64049_26 = _Cell(value_26)
        value_28 = local_t2p_l8_73d7c64049_26
        value_29 = value_28
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_29, True)
        value_31 = value_30
        return value_31
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_32
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_398751a53b = False
def fn____npm_cache_packages_e149b34141797f1bdf_398751a53b(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2, local_t2p_l12_ce5cecb714_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_398751a53b"
    if not _by_value:
        local_t2p_l12_ce5cecb714_3 = local_t2p_l12_ce5cecb714_3._value if not local_t2p_l12_ce5cecb714_3._state else local_t2p_l12_ce5cecb714_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_398751a53b, unit_00eb3e0eb282, unit_51fda80c043a, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_398751a53b:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_398751a53b = True
    try:
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_5, True)
        local_t2p_l13_7c5e0b83ce_6 = value_6
        value_8 = local_t2p_l13_7c5e0b83ce_6
        value_9 = "_coercedNumber"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l14_1e0578a88a_11 = value_11
        value_13 = local_t2p_l13_7c5e0b83ce_6
        value_14 = local_t2p_l14_1e0578a88a_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l15_c11a0aeb31_15 = value_15
        value_17 = local_t2p_l15_c11a0aeb31_15
        value_18 = local_t2p_l13_7c5e0b83ce_6
        value_19 = local_t2p_l14_1e0578a88a_11
        value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_20, True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "ZodNumber", True)
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l12_ce5cecb714_3
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_23, value_25], 2)
        local_t2p_l16_0ee134e0ea_26 = _Cell(value_26)
        value_28 = local_t2p_l16_0ee134e0ea_26
        value_29 = value_28
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_29, True)
        value_31 = value_30
        return value_31
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_32
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a4b8a639aa = False
def fn____npm_cache_packages_e149b34141797f1bdf_a4b8a639aa(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a4b8a639aa"
    if not _by_value:
        local_t2p_l20_414de710bd_3 = local_t2p_l20_414de710bd_3._value if not local_t2p_l20_414de710bd_3._state else local_t2p_l20_414de710bd_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a4b8a639aa, unit_00eb3e0eb282, unit_51fda80c043a, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a4b8a639aa:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a4b8a639aa = True
    try:
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_5, True)
        local_t2p_l21_5df930dc86_6 = value_6
        value_8 = local_t2p_l21_5df930dc86_6
        value_9 = "_coercedBoolean"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l22_ac72df1520_11 = value_11
        value_13 = local_t2p_l21_5df930dc86_6
        value_14 = local_t2p_l22_ac72df1520_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l23_70c7383ef8_15 = value_15
        value_17 = local_t2p_l23_70c7383ef8_15
        value_18 = local_t2p_l21_5df930dc86_6
        value_19 = local_t2p_l22_ac72df1520_11
        value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_20, True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "ZodBoolean", True)
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l20_414de710bd_3
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_23, value_25], 2)
        local_t2p_l24_80c640f929_26 = _Cell(value_26)
        value_28 = local_t2p_l24_80c640f929_26
        value_29 = value_28
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_29, True)
        value_31 = value_30
        return value_31
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_32
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9e2c2a065b = False
def fn____npm_cache_packages_e149b34141797f1bdf_9e2c2a065b(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9e2c2a065b"
    if not _by_value:
        local_t2p_l28_fa5f01525c_3 = local_t2p_l28_fa5f01525c_3._value if not local_t2p_l28_fa5f01525c_3._state else local_t2p_l28_fa5f01525c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e2c2a065b, unit_00eb3e0eb282, unit_51fda80c043a, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e2c2a065b:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e2c2a065b = True
    try:
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_5, True)
        local_t2p_l29_4c5d1997b2_6 = value_6
        value_8 = local_t2p_l29_4c5d1997b2_6
        value_9 = "_coercedBigint"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l30_f4b3324412_11 = value_11
        value_13 = local_t2p_l29_4c5d1997b2_6
        value_14 = local_t2p_l30_f4b3324412_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l31_c45a39a612_15 = value_15
        value_17 = local_t2p_l31_c45a39a612_15
        value_18 = local_t2p_l29_4c5d1997b2_6
        value_19 = local_t2p_l30_f4b3324412_11
        value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_20, True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "ZodBigInt", True)
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l28_fa5f01525c_3
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_23, value_25], 2)
        local_t2p_l32_adacdc6612_26 = _Cell(value_26)
        value_28 = local_t2p_l32_adacdc6612_26
        value_29 = value_28
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_29, True)
        value_31 = value_30
        return value_31
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_32
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_91617d8e29 = False
def fn____npm_cache_packages_e149b34141797f1bdf_91617d8e29(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_91617d8e29"
    if not _by_value:
        local_t2p_l36_817f2a98e4_3 = local_t2p_l36_817f2a98e4_3._value if not local_t2p_l36_817f2a98e4_3._state else local_t2p_l36_817f2a98e4_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_91617d8e29, unit_00eb3e0eb282, unit_51fda80c043a, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_91617d8e29:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_91617d8e29 = True
    try:
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_5, True)
        local_t2p_l37_91a9f6584d_6 = value_6
        value_8 = local_t2p_l37_91a9f6584d_6
        value_9 = "_coercedDate"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l38_1ba6fabe56_11 = value_11
        value_13 = local_t2p_l37_91a9f6584d_6
        value_14 = local_t2p_l38_1ba6fabe56_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l39_f5e4bdac94_15 = value_15
        value_17 = local_t2p_l39_f5e4bdac94_15
        value_18 = local_t2p_l37_91a9f6584d_6
        value_19 = local_t2p_l38_1ba6fabe56_11
        value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_20, True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "ZodDate", True)
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l36_817f2a98e4_3
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_23, value_25], 2)
        local_t2p_l40_8779ef86a9_26 = _Cell(value_26)
        value_28 = local_t2p_l40_8779ef86a9_26
        value_29 = value_28
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_29, True)
        value_31 = value_30
        return value_31
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_32
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_1bc98c933b(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1bc98c933b"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ba4be551ae = False
def fn____npm_cache_packages_e149b34141797f1bdf_ba4be551ae(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ba4be551ae"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ba4be551ae, unit_00eb3e0eb282, unit_6b5c5ea96b87
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ba4be551ae:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ba4be551ae = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = _Vector([value_2, value_4], 2)
        local_t2p_l41_2e65edf862_5 = _Cell(value_5)
        value_7 = local_t2p_l41_2e65edf862_5
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cac175c5f9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cac175c5f9(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cac175c5f9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cac175c5f9, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cac175c5f9:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cac175c5f9 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_dda787972c
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_dda787972c
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_dda787972c
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ca450f884e = False
def fn____npm_cache_packages_e149b34141797f1bdf_ca450f884e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ca450f884e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca450f884e, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca450f884e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca450f884e = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_dda787972c
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_986252fb01(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_986252fb01, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_986252fb01), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "string", value_1, "string_99", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_dda787972c
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_9fa006763e(state)
            def clone():
                return value_7()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_9fa006763e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_9fa006763e), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "number", value_6, "number_193", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_dda787972c
        value_11 = value_11._value if not value_11._state else value_11.get()
        def value_12():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_fb5cbc1318(state)
            def clone():
                return value_12()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_fb5cbc1318, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_fb5cbc1318), (state, ))
        value_13 = value_12()
        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "boolean", value_11, "boolean_287", value_13, True)
        value_15 = _Cell(value_14)
        value_16 = state.global____npm_cache_packages_e149b34141797f1bdf_dda787972c
        value_16 = value_16._value if not value_16._state else value_16.get()
        def value_17():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_fecde54371(state)
            def clone():
                return value_17()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_fecde54371, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_fecde54371), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "bigint", value_16, "bigint_384", value_18, True)
        value_20 = _Cell(value_19)
        value_21 = state.global____npm_cache_packages_e149b34141797f1bdf_dda787972c
        value_21 = value_21._value if not value_21._state else value_21.get()
        def value_22():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_5706b8a7b9(state)
            def clone():
                return value_22()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_5706b8a7b9, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_5706b8a7b9), (state, ))
        value_23 = value_22()
        value_24 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "date", value_21, "date_478", value_23, True)
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_5, value_10, value_15, value_20, value_25], 5)
        local_t2p_l42_cf6373f4d7_26 = _Cell(value_26)
        value_28 = local_t2p_l42_cf6373f4d7_26
        return value_28
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_fd926b0b24(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fd926b0b24"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l43_afdf41e8b9_1 = _Cell(value_1)
        value_3 = local_t2p_l43_afdf41e8b9_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_42c1f56c01 = False
def fn____npm_cache_packages_e149b34141797f1bdf_42c1f56c01(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_42c1f56c01"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_42c1f56c01, unit_6b5c5ea96b87
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_42c1f56c01:
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_42c1f56c01 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bb8cc307a7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bb8cc307a7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bb8cc307a7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb8cc307a7, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb8cc307a7:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb8cc307a7 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_256dfef3b2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_256dfef3b2(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2, local_t2p_l47_e24738c294_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_256dfef3b2"
    if not _by_value:
        local_t2p_l44_98e87f3811_0 = local_t2p_l44_98e87f3811_0._value if not local_t2p_l44_98e87f3811_0._state else local_t2p_l44_98e87f3811_0.get()
        local_t2p_l45_43479e4ff3_1 = local_t2p_l45_43479e4ff3_1._value if not local_t2p_l45_43479e4ff3_1._state else local_t2p_l45_43479e4ff3_1.get()
        local_t2p_l47_e24738c294_3 = local_t2p_l47_e24738c294_3._value if not local_t2p_l47_e24738c294_3._state else local_t2p_l47_e24738c294_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_256dfef3b2, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_256dfef3b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_256dfef3b2 = True
    try:
        value_5 = local_t2p_l45_43479e4ff3_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l47_e24738c294_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l44_98e87f3811_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l47_e24738c294_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_be0b10e15d(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_b6e39d157d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b6e39d157d"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_dda787972c
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_986252fb01 = False
def fn____npm_cache_packages_e149b34141797f1bdf_986252fb01(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_986252fb01"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_986252fb01, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_986252fb01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_986252fb01 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_256dfef3b2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_256dfef3b2, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_256dfef3b2), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_coerce_js:99", "string", 1.0, "function string(params) {\n    return core._coercedString(schemas.ZodString, params);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_80403ba071 = False
def fn____npm_cache_packages_e149b34141797f1bdf_80403ba071(state, local_t2p_l48_6e13c3f6c3_0, local_t2p_l49_dfa465f779_1, local_t2p_l50_a93244f920_2, local_t2p_l51_495981ac44_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_80403ba071"
    if not _by_value:
        local_t2p_l48_6e13c3f6c3_0 = local_t2p_l48_6e13c3f6c3_0._value if not local_t2p_l48_6e13c3f6c3_0._state else local_t2p_l48_6e13c3f6c3_0.get()
        local_t2p_l49_dfa465f779_1 = local_t2p_l49_dfa465f779_1._value if not local_t2p_l49_dfa465f779_1._state else local_t2p_l49_dfa465f779_1.get()
        local_t2p_l51_495981ac44_3 = local_t2p_l51_495981ac44_3._value if not local_t2p_l51_495981ac44_3._state else local_t2p_l51_495981ac44_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_80403ba071, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_80403ba071:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_80403ba071 = True
    try:
        value_5 = local_t2p_l49_dfa465f779_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l51_495981ac44_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l48_6e13c3f6c3_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l51_495981ac44_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_398751a53b(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9fa006763e = False
def fn____npm_cache_packages_e149b34141797f1bdf_9fa006763e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9fa006763e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9fa006763e, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9fa006763e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9fa006763e = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_80403ba071(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_80403ba071, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_80403ba071), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_coerce_js:193", "number", 1.0, "function number(params) {\n    return core._coercedNumber(schemas.ZodNumber, params);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b41e466f06 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b41e466f06(state, local_t2p_l52_4223434bf1_0, local_t2p_l53_5fc9cb59f5_1, local_t2p_l54_0591951947_2, local_t2p_l55_88de113ff7_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b41e466f06"
    if not _by_value:
        local_t2p_l52_4223434bf1_0 = local_t2p_l52_4223434bf1_0._value if not local_t2p_l52_4223434bf1_0._state else local_t2p_l52_4223434bf1_0.get()
        local_t2p_l53_5fc9cb59f5_1 = local_t2p_l53_5fc9cb59f5_1._value if not local_t2p_l53_5fc9cb59f5_1._state else local_t2p_l53_5fc9cb59f5_1.get()
        local_t2p_l55_88de113ff7_3 = local_t2p_l55_88de113ff7_3._value if not local_t2p_l55_88de113ff7_3._state else local_t2p_l55_88de113ff7_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b41e466f06, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b41e466f06:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b41e466f06 = True
    try:
        value_5 = local_t2p_l53_5fc9cb59f5_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l55_88de113ff7_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l52_4223434bf1_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l55_88de113ff7_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_a4b8a639aa(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fb5cbc1318 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fb5cbc1318(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fb5cbc1318"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fb5cbc1318, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fb5cbc1318:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fb5cbc1318 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_b41e466f06(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b41e466f06, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b41e466f06), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_coerce_js:287", "boolean", 1.0, "function boolean(params) {\n    return core._coercedBoolean(schemas.ZodBoolean, params);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_38ba664b4a = False
def fn____npm_cache_packages_e149b34141797f1bdf_38ba664b4a(state, local_t2p_l56_3eec12e389_0, local_t2p_l57_b6d032597d_1, local_t2p_l58_6c79e4146d_2, local_t2p_l59_1390630493_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_38ba664b4a"
    if not _by_value:
        local_t2p_l56_3eec12e389_0 = local_t2p_l56_3eec12e389_0._value if not local_t2p_l56_3eec12e389_0._state else local_t2p_l56_3eec12e389_0.get()
        local_t2p_l57_b6d032597d_1 = local_t2p_l57_b6d032597d_1._value if not local_t2p_l57_b6d032597d_1._state else local_t2p_l57_b6d032597d_1.get()
        local_t2p_l59_1390630493_3 = local_t2p_l59_1390630493_3._value if not local_t2p_l59_1390630493_3._state else local_t2p_l59_1390630493_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_38ba664b4a, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_38ba664b4a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_38ba664b4a = True
    try:
        value_5 = local_t2p_l57_b6d032597d_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l59_1390630493_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l56_3eec12e389_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l59_1390630493_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_9e2c2a065b(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fecde54371 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fecde54371(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fecde54371"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fecde54371, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fecde54371:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fecde54371 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_38ba664b4a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_38ba664b4a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_38ba664b4a), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_coerce_js:384", "bigint", 1.0, "function bigint(params) {\n    return core._coercedBigint(schemas.ZodBigInt, params);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ebc9e43393 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ebc9e43393(state, local_t2p_l60_9f8a8b22eb_0, local_t2p_l61_2f58a2b6a6_1, local_t2p_l62_b3013a9588_2, local_t2p_l63_db453540ac_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ebc9e43393"
    if not _by_value:
        local_t2p_l60_9f8a8b22eb_0 = local_t2p_l60_9f8a8b22eb_0._value if not local_t2p_l60_9f8a8b22eb_0._state else local_t2p_l60_9f8a8b22eb_0.get()
        local_t2p_l61_2f58a2b6a6_1 = local_t2p_l61_2f58a2b6a6_1._value if not local_t2p_l61_2f58a2b6a6_1._state else local_t2p_l61_2f58a2b6a6_1.get()
        local_t2p_l63_db453540ac_3 = local_t2p_l63_db453540ac_3._value if not local_t2p_l63_db453540ac_3._state else local_t2p_l63_db453540ac_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebc9e43393, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebc9e43393:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebc9e43393 = True
    try:
        value_5 = local_t2p_l61_2f58a2b6a6_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l63_db453540ac_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l60_9f8a8b22eb_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l63_db453540ac_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_91617d8e29(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5706b8a7b9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5706b8a7b9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5706b8a7b9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5706b8a7b9, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5706b8a7b9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5706b8a7b9 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_ebc9e43393(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ebc9e43393, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ebc9e43393), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_coerce_js:478", "date", 1.0, "function date(params) {\n    return core._coercedDate(schemas.ZodDate, params);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_29042db76b = False
def fn____npm_cache_packages_e149b34141797f1bdf_29042db76b(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_29042db76b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_29042db76b, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_29042db76b:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_29042db76b = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_dda787972c
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_ba4be551ae(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ba4be551ae, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ba4be551ae), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_1bc98c933b(state)
            def clone():
                return value_4()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1bc98c933b, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1bc98c933b), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_dda787972c
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_ca450f884e(state)
            def clone():
                return value_8()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ca450f884e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ca450f884e), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_fd926b0b24(state)
            def clone():
                return value_10()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_fd926b0b24, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_fd926b0b24), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d8302db534 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d8302db534(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d8302db534"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d8302db534, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d8302db534:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d8302db534 = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_b2b9f07b22(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b2b9f07b22"
    try:
        value_1 = fn____npm_cache_packages_e149b34141797f1bdf_29042db76b(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
