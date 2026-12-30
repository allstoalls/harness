# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_092a8a23ac = False
def fn____npm_cache_packages_e149b34141797f1bdf_092a8a23ac(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_092a8a23ac"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_092a8a23ac, unit_00eb3e0eb282, unit_51fda80c043a, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_092a8a23ac:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_092a8a23ac = True
    try:
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_5, True)
        local_t2p_l5_b0cb50bf84_6 = value_6
        value_8 = local_t2p_l5_b0cb50bf84_6
        value_9 = "_isoDateTime"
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
        value_21 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_20, "ZodISODateTime", "ZodISODateTime", True)
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l4_683efe3e44_3
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_22, value_24], 2)
        local_t2p_l8_73d7c64049_25 = _Cell(value_25)
        value_27 = local_t2p_l8_73d7c64049_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_28, True)
        value_30 = value_29
        return value_30
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3f440f7ad6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3f440f7ad6(state, local_t2p_l9_48b1474cb7_0, local_t2p_l10_bfb1783f2d_1, local_t2p_l11_3de17e38ad_2, local_t2p_l12_ce5cecb714_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3f440f7ad6"
    if not _by_value:
        local_t2p_l12_ce5cecb714_3 = local_t2p_l12_ce5cecb714_3._value if not local_t2p_l12_ce5cecb714_3._state else local_t2p_l12_ce5cecb714_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f440f7ad6, unit_00eb3e0eb282, unit_51fda80c043a, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f440f7ad6:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f440f7ad6 = True
    try:
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_5, True)
        local_t2p_l13_7c5e0b83ce_6 = value_6
        value_8 = local_t2p_l13_7c5e0b83ce_6
        value_9 = "_isoDate"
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
        value_21 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_20, "ZodISODate", "ZodISODate", True)
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l12_ce5cecb714_3
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_22, value_24], 2)
        local_t2p_l16_0ee134e0ea_25 = _Cell(value_25)
        value_27 = local_t2p_l16_0ee134e0ea_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_28, True)
        value_30 = value_29
        return value_30
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1fc8b84454 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1fc8b84454(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1fc8b84454"
    if not _by_value:
        local_t2p_l20_414de710bd_3 = local_t2p_l20_414de710bd_3._value if not local_t2p_l20_414de710bd_3._state else local_t2p_l20_414de710bd_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1fc8b84454, unit_00eb3e0eb282, unit_51fda80c043a, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1fc8b84454:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1fc8b84454 = True
    try:
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_5, True)
        local_t2p_l21_5df930dc86_6 = value_6
        value_8 = local_t2p_l21_5df930dc86_6
        value_9 = "_isoTime"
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
        value_21 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_20, "ZodISOTime", "ZodISOTime", True)
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l20_414de710bd_3
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_22, value_24], 2)
        local_t2p_l24_80c640f929_25 = _Cell(value_25)
        value_27 = local_t2p_l24_80c640f929_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_28, True)
        value_30 = value_29
        return value_30
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_31
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0431cefabc = False
def fn____npm_cache_packages_e149b34141797f1bdf_0431cefabc(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0431cefabc"
    if not _by_value:
        local_t2p_l28_fa5f01525c_3 = local_t2p_l28_fa5f01525c_3._value if not local_t2p_l28_fa5f01525c_3._state else local_t2p_l28_fa5f01525c_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0431cefabc, unit_00eb3e0eb282, unit_51fda80c043a, unit_5f1acd6a945c, unit_6b5c5ea96b87, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0431cefabc:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0431cefabc = True
    try:
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_5, True)
        local_t2p_l29_4c5d1997b2_6 = value_6
        value_8 = local_t2p_l29_4c5d1997b2_6
        value_9 = "_isoDuration"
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
        value_21 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_20, "ZodISODuration", "ZodISODuration", True)
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l28_fa5f01525c_3
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_22, value_24], 2)
        local_t2p_l32_adacdc6612_25 = _Cell(value_25)
        value_27 = local_t2p_l32_adacdc6612_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_28, True)
        value_30 = value_29
        return value_30
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_31
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_b1d3c7e835(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b1d3c7e835"
    try:
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ff41f743ac = False
def fn____npm_cache_packages_e149b34141797f1bdf_ff41f743ac(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ff41f743ac"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ff41f743ac, unit_00eb3e0eb282, unit_6b5c5ea96b87
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ff41f743ac:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ff41f743ac = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = _Vector([value_2, value_4, value_6], 3)
        local_t2p_l33_2273933e52_7 = _Cell(value_7)
        value_9 = local_t2p_l33_2273933e52_7
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e7e309c3c5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e7e309c3c5(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e7e309c3c5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7e309c3c5, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7e309c3c5:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7e309c3c5 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7d8a97be0b = False
def fn____npm_cache_packages_e149b34141797f1bdf_7d8a97be0b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7d8a97be0b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d8a97be0b, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d8a97be0b:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7d8a97be0b = True
    try:
        def value_1():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6(state)
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "ZodISODate", "ZodISODate", "./schemas.js", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6(state)
            def clone():
                return value_5()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "ZodISODateTime", "ZodISODateTime", "./schemas.js", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6(state)
            def clone():
                return value_9()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "ZodISODuration", "ZodISODuration", "./schemas.js", value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6(state)
            def clone():
                return value_13()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleIndirec_2dea440c3b(state, "ZodISOTime", "ZodISOTime", "./schemas.js", value_14, True)
        value_16 = _Cell(value_15)
        value_17 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb
        value_17 = value_17._value if not value_17._state else value_17.get()
        def value_18():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_16420d8701(state)
            def clone():
                return value_18()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_16420d8701, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_16420d8701), (state, ))
        value_19 = value_18()
        value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "datetime", value_17, "datetime_232", value_19, True)
        value_21 = _Cell(value_20)
        value_22 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb
        value_22 = value_22._value if not value_22._state else value_22.get()
        def value_23():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_5e65c51011(state)
            def clone():
                return value_23()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_5e65c51011, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_5e65c51011), (state, ))
        value_24 = value_23()
        value_25 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "date", value_22, "date_323", value_24, True)
        value_26 = _Cell(value_25)
        value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb
        value_27 = value_27._value if not value_27._state else value_27.get()
        def value_28():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_023ee46da0(state)
            def clone():
                return value_28()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_023ee46da0, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_023ee46da0), (state, ))
        value_29 = value_28()
        value_30 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "time", value_27, "time_402", value_29, True)
        value_31 = _Cell(value_30)
        value_32 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb
        value_32 = value_32._value if not value_32._state else value_32.get()
        def value_33():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_4ae201ac5f(state)
            def clone():
                return value_33()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_4ae201ac5f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_4ae201ac5f), (state, ))
        value_34 = value_33()
        value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "duration", value_32, "duration_481", value_34, True)
        value_36 = _Cell(value_35)
        value_37 = _Vector([value_4, value_8, value_12, value_16, value_21, value_26, value_31, value_36], 8)
        local_t2p_l34_ff37ecc8ca_37 = _Cell(value_37)
        value_39 = local_t2p_l34_ff37ecc8ca_37
        return value_39
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_394f87c4fa = False
def fn____npm_cache_packages_e149b34141797f1bdf_394f87c4fa(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_394f87c4fa"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_394f87c4fa, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_394f87c4fa:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_394f87c4fa = True
    try:
        def value_1():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6(state)
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6), (state, ))
        value_2 = value_1()
        value_3 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "ZodISODate", "./schemas.js", value_2, True)
        value_4 = _Cell(value_3)
        def value_5():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6(state)
            def clone():
                return value_5()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6), (state, ))
        value_6 = value_5()
        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "ZodISODateTime", "./schemas.js", value_6, True)
        value_8 = _Cell(value_7)
        def value_9():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6(state)
            def clone():
                return value_9()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6), (state, ))
        value_10 = value_9()
        value_11 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "ZodISODuration", "./schemas.js", value_10, True)
        value_12 = _Cell(value_11)
        def value_13():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6(state)
            def clone():
                return value_13()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6), (state, ))
        value_14 = value_13()
        value_15 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, "ZodISOTime", "./schemas.js", value_14, True)
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_4, value_8, value_12, value_16], 4)
        local_t2p_l35_b2aa569bbd_17 = _Cell(value_17)
        value_19 = local_t2p_l35_b2aa569bbd_17
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b461b28c9f = False
def fn____npm_cache_packages_e149b34141797f1bdf_b461b28c9f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b461b28c9f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b461b28c9f, unit_6b5c5ea96b87
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b461b28c9f:
        from pcc_npm_zod.units.v4.core import index_0c60495e46 as unit_6b5c5ea96b87
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b461b28c9f = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_add16e8266
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6, unit_00eb3e0eb282
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6:
        from pcc_npm_zod.units.v4.classic import schemas_9c70400467 as unit_00eb3e0eb282
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cc911919a6 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e2436104be
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_defaf0f660 = False
def fn____npm_cache_packages_e149b34141797f1bdf_defaf0f660(state, local_t2p_l36_817f2a98e4_0, local_t2p_l37_91a9f6584d_1, local_t2p_l38_1ba6fabe56_2, local_t2p_l39_f5e4bdac94_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_defaf0f660"
    if not _by_value:
        local_t2p_l36_817f2a98e4_0 = local_t2p_l36_817f2a98e4_0._value if not local_t2p_l36_817f2a98e4_0._state else local_t2p_l36_817f2a98e4_0.get()
        local_t2p_l37_91a9f6584d_1 = local_t2p_l37_91a9f6584d_1._value if not local_t2p_l37_91a9f6584d_1._state else local_t2p_l37_91a9f6584d_1.get()
        local_t2p_l39_f5e4bdac94_3 = local_t2p_l39_f5e4bdac94_3._value if not local_t2p_l39_f5e4bdac94_3._state else local_t2p_l39_f5e4bdac94_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_defaf0f660, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_defaf0f660:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_defaf0f660 = True
    try:
        value_5 = local_t2p_l37_91a9f6584d_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l39_f5e4bdac94_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l36_817f2a98e4_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l39_f5e4bdac94_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_092a8a23ac(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_aa8c5d2912(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aa8c5d2912"
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_16420d8701 = False
def fn____npm_cache_packages_e149b34141797f1bdf_16420d8701(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_16420d8701"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_16420d8701, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_16420d8701:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_16420d8701 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_defaf0f660(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_defaf0f660, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_defaf0f660), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_iso_js:232", "datetime", 1.0, "function datetime(params) {\n    return core._isoDateTime(ZodISODateTime, params);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7e55e76d32 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7e55e76d32(state, local_t2p_l40_8779ef86a9_0, local_t2p_l41_2e65edf862_1, local_t2p_l42_cf6373f4d7_2, local_t2p_l43_afdf41e8b9_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7e55e76d32"
    if not _by_value:
        local_t2p_l40_8779ef86a9_0 = local_t2p_l40_8779ef86a9_0._value if not local_t2p_l40_8779ef86a9_0._state else local_t2p_l40_8779ef86a9_0.get()
        local_t2p_l41_2e65edf862_1 = local_t2p_l41_2e65edf862_1._value if not local_t2p_l41_2e65edf862_1._state else local_t2p_l41_2e65edf862_1.get()
        local_t2p_l43_afdf41e8b9_3 = local_t2p_l43_afdf41e8b9_3._value if not local_t2p_l43_afdf41e8b9_3._state else local_t2p_l43_afdf41e8b9_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e55e76d32, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e55e76d32:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7e55e76d32 = True
    try:
        value_5 = local_t2p_l41_2e65edf862_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l43_afdf41e8b9_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l40_8779ef86a9_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l43_afdf41e8b9_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_3f440f7ad6(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5e65c51011 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5e65c51011(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5e65c51011"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5e65c51011, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5e65c51011:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5e65c51011 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_7e55e76d32(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_7e55e76d32, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_7e55e76d32), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_iso_js:323", "date", 1.0, "function date(params) {\n    return core._isoDate(ZodISODate, params);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a108219d06 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a108219d06(state, local_t2p_l44_98e87f3811_0, local_t2p_l45_43479e4ff3_1, local_t2p_l46_1d7e83e9bb_2, local_t2p_l47_e24738c294_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a108219d06"
    if not _by_value:
        local_t2p_l44_98e87f3811_0 = local_t2p_l44_98e87f3811_0._value if not local_t2p_l44_98e87f3811_0._state else local_t2p_l44_98e87f3811_0.get()
        local_t2p_l45_43479e4ff3_1 = local_t2p_l45_43479e4ff3_1._value if not local_t2p_l45_43479e4ff3_1._state else local_t2p_l45_43479e4ff3_1.get()
        local_t2p_l47_e24738c294_3 = local_t2p_l47_e24738c294_3._value if not local_t2p_l47_e24738c294_3._state else local_t2p_l47_e24738c294_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a108219d06, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a108219d06:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a108219d06 = True
    try:
        value_5 = local_t2p_l45_43479e4ff3_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l47_e24738c294_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l44_98e87f3811_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l47_e24738c294_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_1fc8b84454(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_023ee46da0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_023ee46da0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_023ee46da0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_023ee46da0, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_023ee46da0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_023ee46da0 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_a108219d06(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_a108219d06, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_a108219d06), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_iso_js:402", "time", 1.0, "function time(params) {\n    return core._isoTime(ZodISOTime, params);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ccd0a79ebf = False
def fn____npm_cache_packages_e149b34141797f1bdf_ccd0a79ebf(state, local_t2p_l48_6e13c3f6c3_0, local_t2p_l49_dfa465f779_1, local_t2p_l50_a93244f920_2, local_t2p_l51_495981ac44_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ccd0a79ebf"
    if not _by_value:
        local_t2p_l48_6e13c3f6c3_0 = local_t2p_l48_6e13c3f6c3_0._value if not local_t2p_l48_6e13c3f6c3_0._state else local_t2p_l48_6e13c3f6c3_0.get()
        local_t2p_l49_dfa465f779_1 = local_t2p_l49_dfa465f779_1._value if not local_t2p_l49_dfa465f779_1._state else local_t2p_l49_dfa465f779_1.get()
        local_t2p_l51_495981ac44_3 = local_t2p_l51_495981ac44_3._value if not local_t2p_l51_495981ac44_3._state else local_t2p_l51_495981ac44_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ccd0a79ebf, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ccd0a79ebf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ccd0a79ebf = True
    try:
        value_5 = local_t2p_l49_dfa465f779_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l51_495981ac44_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l48_6e13c3f6c3_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l51_495981ac44_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_e149b34141797f1bdf_0431cefabc(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4ae201ac5f = False
def fn____npm_cache_packages_e149b34141797f1bdf_4ae201ac5f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4ae201ac5f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ae201ac5f, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ae201ac5f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4ae201ac5f = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn____npm_cache_packages_e149b34141797f1bdf_ccd0a79ebf(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ccd0a79ebf, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ccd0a79ebf), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_iso_js:481", "duration", 1.0, "function duration(params) {\n    return core._isoDuration(ZodISODuration, params);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b6176e4f48 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b6176e4f48(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b6176e4f48"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b6176e4f48, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b6176e4f48:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b6176e4f48 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_ff41f743ac(state)
            def clone():
                return value_2()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ff41f743ac, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ff41f743ac), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_b1d3c7e835(state)
            def clone():
                return value_4()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b1d3c7e835, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b1d3c7e835), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_7d8a97be0b(state)
            def clone():
                return value_8()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_7d8a97be0b, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_7d8a97be0b), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn____npm_cache_packages_e149b34141797f1bdf_394f87c4fa(state)
            def clone():
                return value_10()
            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_394f87c4fa, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_394f87c4fa), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9325d32624 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9325d32624(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9325d32624"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9325d32624, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9325d32624:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9325d32624 = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_1d1faec441(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1d1faec441"
    try:
        value_1 = fn____npm_cache_packages_e149b34141797f1bdf_b6176e4f48(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
