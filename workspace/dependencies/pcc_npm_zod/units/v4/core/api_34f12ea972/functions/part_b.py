# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_9831a1acf0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9831a1acf0(state, local_t2p_l198_da5bf2b888_0, local_t2p_l199_7c77063e68_1, local_t2p_l200_41909c15b8_2, local_t2p_l201_6cec617665_3, local_t2p_l202_29620d5fd4_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9831a1acf0"
    if not _by_value:
        local_t2p_l201_6cec617665_3 = local_t2p_l201_6cec617665_3._value if not local_t2p_l201_6cec617665_3._state else local_t2p_l201_6cec617665_3.get()
        local_t2p_l202_29620d5fd4_4 = local_t2p_l202_29620d5fd4_4._value if not local_t2p_l202_29620d5fd4_4._state else local_t2p_l202_29620d5fd4_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9831a1acf0, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9831a1acf0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9831a1acf0 = True
    try:
        value_6 = local_t2p_l201_6cec617665_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l203_4e0e49947a_7 = value_7
        value_9 = local_t2p_l203_4e0e49947a_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l203_4e0e49947a_7
        value_14 = "ipv6"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l203_4e0e49947a_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l203_4e0e49947a_7
        value_22 = False
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "abort", value_23, True)
        value_25 = local_t2p_l203_4e0e49947a_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l204_5d2babe075_27 = value_27
        value_29 = local_t2p_l204_5d2babe075_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l205_1523613f66_32 = value_32
        value_34 = local_t2p_l204_5d2babe075_27
        value_35 = local_t2p_l205_1523613f66_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l206_5d7f623191_36 = value_36
        value_38 = local_t2p_l206_5d7f623191_36
        value_39 = local_t2p_l204_5d2babe075_27
        value_40 = local_t2p_l205_1523613f66_32
        value_41 = local_t2p_l202_29620d5fd4_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l207_f203ca8f52_43 = _Cell(value_43)
        value_45 = local_t2p_l207_f203ca8f52_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l203_4e0e49947a_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l208_22c452a454_53 = _Cell(value_53)
        value_55 = local_t2p_l208_22c452a454_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b799b10c56 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b799b10c56(state, local_t2p_l341_e05c5baa67_0, local_t2p_l342_b343c6b969_1, local_t2p_l343_a5205c3b57_2, local_t2p_l344_14dfc5db96_3, local_t2p_l345_3f7dd99a61_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b799b10c56"
    if not _by_value:
        local_t2p_l344_14dfc5db96_3 = local_t2p_l344_14dfc5db96_3._value if not local_t2p_l344_14dfc5db96_3._state else local_t2p_l344_14dfc5db96_3.get()
        local_t2p_l345_3f7dd99a61_4 = local_t2p_l345_3f7dd99a61_4._value if not local_t2p_l345_3f7dd99a61_4._state else local_t2p_l345_3f7dd99a61_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b799b10c56, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b799b10c56:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b799b10c56 = True
    try:
        value_6 = local_t2p_l344_14dfc5db96_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l346_6915abd1f2_7 = value_7
        value_9 = local_t2p_l346_6915abd1f2_7
        value_10 = "string"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l346_6915abd1f2_7
        value_14 = "duration"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "format", value_15, True)
        value_17 = local_t2p_l346_6915abd1f2_7
        value_18 = "string_format"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "check", value_19, True)
        value_21 = local_t2p_l346_6915abd1f2_7
        value_22 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_22 = value_22._value if not value_22._state else value_22.get()
        value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_22, True)
        local_t2p_l347_8684e3be51_23 = value_23
        value_25 = local_t2p_l347_8684e3be51_23
        value_26 = "normalizeParams"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_25, value_27, True)
        local_t2p_l348_5ae7dcd2e8_28 = value_28
        value_30 = local_t2p_l347_8684e3be51_23
        value_31 = local_t2p_l348_5ae7dcd2e8_28
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_30, value_31, True)
        local_t2p_l349_5e2d6d5316_32 = value_32
        value_34 = local_t2p_l349_5e2d6d5316_32
        value_35 = local_t2p_l347_8684e3be51_23
        value_36 = local_t2p_l348_5ae7dcd2e8_28
        value_37 = local_t2p_l345_3f7dd99a61_4
        value_38 = _Cell(value_37)
        value_39 = _Vector([value_38], 1)
        local_t2p_l350_8dda48208b_39 = _Cell(value_39)
        value_41 = local_t2p_l350_8dda48208b_39
        value_42 = value_41
        value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_35, value_36, value_42, True)
        value_44 = value_43
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_21, value_44, True)
        value_46 = local_t2p_l346_6915abd1f2_7
        value_47 = value_46
        value_48 = _Cell(value_47)
        value_49 = _Vector([value_48], 1)
        local_t2p_l351_b2d5fd1391_49 = _Cell(value_49)
        value_51 = local_t2p_l351_b2d5fd1391_49
        value_52 = value_51
        value_53 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_52, True)
        return value_53
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_54
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7dba43059a = False
def fn____npm_cache_packages_e149b34141797f1bdf_7dba43059a(state, local_t2p_l400_502dc902b0_0, local_t2p_l401_708029a851_1, local_t2p_l402_f15f260e94_2, local_t2p_l403_6b35d8057f_3, local_t2p_l404_5f22ac6c13_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7dba43059a"
    if not _by_value:
        local_t2p_l403_6b35d8057f_3 = local_t2p_l403_6b35d8057f_3._value if not local_t2p_l403_6b35d8057f_3._state else local_t2p_l403_6b35d8057f_3.get()
        local_t2p_l404_5f22ac6c13_4 = local_t2p_l404_5f22ac6c13_4._value if not local_t2p_l404_5f22ac6c13_4._state else local_t2p_l404_5f22ac6c13_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7dba43059a, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7dba43059a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7dba43059a = True
    try:
        value_6 = local_t2p_l403_6b35d8057f_3
        value_7 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l405_1e5446f27f_7 = value_7
        value_9 = local_t2p_l405_1e5446f27f_7
        value_10 = "number"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_9, "type", value_11, True)
        value_13 = local_t2p_l405_1e5446f27f_7
        value_14 = "number_format"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_13, "check", value_15, True)
        value_17 = local_t2p_l405_1e5446f27f_7
        value_18 = False
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
        value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_17, "abort", value_19, True)
        value_21 = local_t2p_l405_1e5446f27f_7
        value_22 = "float64"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_21, "format", value_23, True)
        value_25 = local_t2p_l405_1e5446f27f_7
        value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_26 = value_26._value if not value_26._state else value_26.get()
        value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_26, True)
        local_t2p_l406_d8306e591d_27 = value_27
        value_29 = local_t2p_l406_d8306e591d_27
        value_30 = "normalizeParams"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_29, value_31, True)
        local_t2p_l407_abe4c55afc_32 = value_32
        value_34 = local_t2p_l406_d8306e591d_27
        value_35 = local_t2p_l407_abe4c55afc_32
        value_36 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_34, value_35, True)
        local_t2p_l408_0278637f05_36 = value_36
        value_38 = local_t2p_l408_0278637f05_36
        value_39 = local_t2p_l406_d8306e591d_27
        value_40 = local_t2p_l407_abe4c55afc_32
        value_41 = local_t2p_l404_5f22ac6c13_4
        value_42 = _Cell(value_41)
        value_43 = _Vector([value_42], 1)
        local_t2p_l409_9f61996219_43 = _Cell(value_43)
        value_45 = local_t2p_l409_9f61996219_43
        value_46 = value_45
        value_47 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_38, value_39, value_40, value_46, True)
        value_48 = value_47
        value_49 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_25, value_48, True)
        value_50 = local_t2p_l405_1e5446f27f_7
        value_51 = value_50
        value_52 = _Cell(value_51)
        value_53 = _Vector([value_52], 1)
        local_t2p_l410_988862de5b_53 = _Cell(value_53)
        value_55 = local_t2p_l410_988862de5b_53
        value_56 = value_55
        value_57 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_56, True)
        return value_57
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_58
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_45940365e0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_45940365e0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_45940365e0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_45940365e0, unit_c6a971e3d376
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_45940365e0:
        from pcc_npm_zod.units.v4.core import registries_6ce8e88ea1 as unit_c6a971e3d376
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_45940365e0 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_43669fa668
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_40a07296cf = False
def fn____npm_cache_packages_e149b34141797f1bdf_40a07296cf(state, local_t2p_l1329_27b9b079a7_0, local_t2p_l1330_c9453930cf_1, local_t2p_l1331_4485f46601_2, local_t2p_l1332_d3a753b02b_3, local_t2p_l1333_9295fcca58_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_40a07296cf"
    if not _by_value:
        local_t2p_l1329_27b9b079a7_0 = local_t2p_l1329_27b9b079a7_0._value if not local_t2p_l1329_27b9b079a7_0._state else local_t2p_l1329_27b9b079a7_0.get()
        local_t2p_l1333_9295fcca58_4 = local_t2p_l1333_9295fcca58_4._value if not local_t2p_l1333_9295fcca58_4._state else local_t2p_l1333_9295fcca58_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_40a07296cf, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_40a07296cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_40a07296cf = True
    try:
        value_6 = local_t2p_l1333_9295fcca58_4
        local_t2p_l1334_c303ee934b_6 = value_6
        value_8 = local_t2p_l1334_c303ee934b_6
        value_9 = "normalize"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l1335_3202cb875a_11 = value_11
        value_13 = local_t2p_l1334_c303ee934b_6
        value_14 = local_t2p_l1335_3202cb875a_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l1336_2c2947d66e_15 = value_15
        value_17 = local_t2p_l1336_2c2947d66e_15
        value_18 = local_t2p_l1334_c303ee934b_6
        value_19 = local_t2p_l1335_3202cb875a_11
        value_20 = local_t2p_l1329_27b9b079a7_0
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l1337_2c99b6794c_22 = _Cell(value_22)
        value_24 = local_t2p_l1337_2c99b6794c_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_25, True)
        value_27 = value_26
        return value_27
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_930eea0b6b = False
def fn____npm_cache_packages_e149b34141797f1bdf_930eea0b6b(state, local_t2p_l1410_94bf5acd57_0, local_t2p_l1411_4909ad9f3c_1, local_t2p_l1412_ae748a23bd_2, local_t2p_l1413_db7f8324f5_3, local_t2p_l1414_bb53569d08_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_930eea0b6b"
    if not _by_value:
        local_t2p_l1410_94bf5acd57_0 = local_t2p_l1410_94bf5acd57_0._value if not local_t2p_l1410_94bf5acd57_0._state else local_t2p_l1410_94bf5acd57_0.get()
        local_t2p_l1411_4909ad9f3c_1 = local_t2p_l1411_4909ad9f3c_1._value if not local_t2p_l1411_4909ad9f3c_1._state else local_t2p_l1411_4909ad9f3c_1.get()
        local_t2p_l1412_ae748a23bd_2 = local_t2p_l1412_ae748a23bd_2._value if not local_t2p_l1412_ae748a23bd_2._state else local_t2p_l1412_ae748a23bd_2.get()
        local_t2p_l1413_db7f8324f5_3 = local_t2p_l1413_db7f8324f5_3._value if not local_t2p_l1413_db7f8324f5_3._state else local_t2p_l1413_db7f8324f5_3.get()
        local_t2p_l1414_bb53569d08_4 = local_t2p_l1414_bb53569d08_4._value if not local_t2p_l1414_bb53569d08_4._state else local_t2p_l1414_bb53569d08_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_930eea0b6b, unit_0cabd0e8d364
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_930eea0b6b:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_0 as unit_0cabd0e8d364
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_930eea0b6b = True
    try:
        value_6 = local_t2p_l1410_94bf5acd57_0
        value_7 = local_t2p_l1414_bb53569d08_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1411_4909ad9f3c_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1412_ae748a23bd_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1413_db7f8324f5_3
        value_14 = _Cell(value_13)
        value_15 = unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_988793f27c(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cd95969db9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cd95969db9(state, local_t2p_l1476_18da7eec56_0, local_t2p_l1477_e6f7eae089_1, local_t2p_l1478_9de4f182bf_2, local_t2p_l1479_a540d97b25_3, local_t2p_l1480_981f205935_4, local_t2p_l1481_4fb054f1df_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cd95969db9"
    if not _by_value:
        local_t2p_l1476_18da7eec56_0 = local_t2p_l1476_18da7eec56_0._value if not local_t2p_l1476_18da7eec56_0._state else local_t2p_l1476_18da7eec56_0.get()
        local_t2p_l1477_e6f7eae089_1 = local_t2p_l1477_e6f7eae089_1._value if not local_t2p_l1477_e6f7eae089_1._state else local_t2p_l1477_e6f7eae089_1.get()
        local_t2p_l1478_9de4f182bf_2 = local_t2p_l1478_9de4f182bf_2._value if not local_t2p_l1478_9de4f182bf_2._state else local_t2p_l1478_9de4f182bf_2.get()
        local_t2p_l1479_a540d97b25_3 = local_t2p_l1479_a540d97b25_3._value if not local_t2p_l1479_a540d97b25_3._state else local_t2p_l1479_a540d97b25_3.get()
        local_t2p_l1481_4fb054f1df_5 = local_t2p_l1481_4fb054f1df_5._value if not local_t2p_l1481_4fb054f1df_5._state else local_t2p_l1481_4fb054f1df_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd95969db9, unit_51fda80c043a, unit_c67d7eb9eeb9
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd95969db9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_f as unit_c67d7eb9eeb9
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd95969db9 = True
    try:
        value_7 = local_t2p_l1476_18da7eec56_0
        value_8 = local_t2p_l1477_e6f7eae089_1
        value_9 = local_t2p_l1481_4fb054f1df_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1478_9de4f182bf_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1479_a540d97b25_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1481_4fb054f1df_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_c67d7eb9eeb9.fn____npm_cache_packages_e149b34141797f1bdf_1b5522d3b0(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_914133714f = False
def fn____npm_cache_packages_e149b34141797f1bdf_914133714f(state, local_t2p_l1511_ccf4a2c3c8_0, local_t2p_l1512_9bdb08a4b7_1, local_t2p_l1513_dfad8940a9_2, local_t2p_l1514_fb6db232c5_3, local_t2p_l1515_03dadc0f6a_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_914133714f"
    if not _by_value:
        local_t2p_l1511_ccf4a2c3c8_0 = local_t2p_l1511_ccf4a2c3c8_0._value if not local_t2p_l1511_ccf4a2c3c8_0._state else local_t2p_l1511_ccf4a2c3c8_0.get()
        local_t2p_l1515_03dadc0f6a_4 = local_t2p_l1515_03dadc0f6a_4._value if not local_t2p_l1515_03dadc0f6a_4._state else local_t2p_l1515_03dadc0f6a_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_914133714f, unit_232313f05355, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c6a971e3d376, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_914133714f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import registries_6ce8e88ea1 as unit_c6a971e3d376
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_914133714f = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "existing", False, True)
        local_t2p_l1516_06f61a9aa2_6 = value_6
        value_8 = local_t2p_l1516_06f61a9aa2_6
        value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_43669fa668
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_9, True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "globalRegistry", True)
        local_t2p_l1517_e1e7112b94_11 = value_11
        value_13 = local_t2p_l1517_e1e7112b94_11
        value_14 = "get"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_15, True)
        local_t2p_l1518_a18278d261_16 = value_16
        value_18 = local_t2p_l1517_e1e7112b94_11
        value_19 = local_t2p_l1518_a18278d261_16
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_18, value_19, True)
        local_t2p_l1519_3a6d5b8c39_20 = value_20
        value_22 = local_t2p_l1519_3a6d5b8c39_20
        value_23 = local_t2p_l1517_e1e7112b94_11
        value_24 = local_t2p_l1518_a18278d261_16
        value_25 = local_t2p_l1515_03dadc0f6a_4
        value_26 = _Cell(value_25)
        value_27 = _Vector([value_26], 1)
        local_t2p_l1520_c39725d8eb_27 = _Cell(value_27)
        value_29 = local_t2p_l1520_c39725d8eb_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_22, value_23, value_24, value_30, True)
        value_32 = value_31
        local_t2p_l1521_01997123cb_32 = value_32
        value_34 = local_t2p_l1521_01997123cb_32
        value_35 = value_34.tag
        value_36 = value_35 == 0
        value_37 = value_36
        if not value_36:
            value_38 = local_t2p_l1521_01997123cb_32
            value_39 = value_38.tag
            value_40 = value_39 == 1
            value_37 = value_40
        if value_37:
            value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l1522_212f692a1a_42 = value_42
            value_44 = local_t2p_l1522_212f692a1a_42
            value_45 = value_44
            value_41 = value_45
        else:
            value_46 = local_t2p_l1521_01997123cb_32
            value_41 = value_46
        value_47 = value_41
        value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_47, True)
        value_49 = state.global____npm_cache_packages_e149b34141797f1bdf_43669fa668
        value_49 = value_49._value if not value_49._state else value_49.get()
        value_50 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_49, True)
        value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_50, "globalRegistry", True)
        local_t2p_l1523_60ece38d42_51 = value_51
        value_53 = local_t2p_l1523_60ece38d42_51
        value_54 = "add"
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
        value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_53, value_55, True)
        local_t2p_l1524_0d5aecad37_56 = value_56
        value_58 = local_t2p_l1523_60ece38d42_51
        value_59 = local_t2p_l1524_0d5aecad37_56
        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_58, value_59, True)
        local_t2p_l1525_6ce5f32d6a_60 = value_60
        value_62 = local_t2p_l1525_6ce5f32d6a_60
        value_63 = local_t2p_l1523_60ece38d42_51
        value_64 = local_t2p_l1524_0d5aecad37_56
        value_65 = local_t2p_l1515_03dadc0f6a_4
        value_66 = _Cell(value_65)
        value_67 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1526_ae5860fdbb_67 = value_67
        value_69 = local_t2p_l1526_ae5860fdbb_67
        value_70 = local_t2p_l1516_06f61a9aa2_6
        value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70, True)
        value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_69, value_71, True)
        value_73 = local_t2p_l1526_ae5860fdbb_67
        value_74 = local_t2p_l1511_ccf4a2c3c8_0
        value_75 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_73, value_74, True)
        value_76 = local_t2p_l1526_ae5860fdbb_67
        value_77 = value_76
        value_78 = _Cell(value_77)
        value_79 = _Vector([value_66, value_78], 2)
        local_t2p_l1527_b5c3df7bb0_79 = _Cell(value_79)
        value_81 = local_t2p_l1527_b5c3df7bb0_79
        value_82 = value_81
        value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_62, value_63, value_64, value_82, True)
        value_84 = value_83
        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_85
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4800e8aa27 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4800e8aa27(state, local_t2p_l1564_e5776ec7dd_0, local_t2p_l1565_1c867710b4_1, local_t2p_l1566_95039040d1_2, local_t2p_l1567_78e24b75a8_3, local_t2p_l1568_1f96886123_4, local_t2p_l1569_796877d639_5, local_t2p_l1570_7c3e50e5c3_6, local_t2p_l1571_b53a56d587_7, local_t2p_l1572_4daf635c62_8, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4800e8aa27"
    if not _by_value:
        local_t2p_l1564_e5776ec7dd_0 = local_t2p_l1564_e5776ec7dd_0._value if not local_t2p_l1564_e5776ec7dd_0._state else local_t2p_l1564_e5776ec7dd_0.get()
        local_t2p_l1565_1c867710b4_1 = local_t2p_l1565_1c867710b4_1._value if not local_t2p_l1565_1c867710b4_1._state else local_t2p_l1565_1c867710b4_1.get()
        local_t2p_l1566_95039040d1_2 = local_t2p_l1566_95039040d1_2._value if not local_t2p_l1566_95039040d1_2._state else local_t2p_l1566_95039040d1_2.get()
        local_t2p_l1567_78e24b75a8_3 = local_t2p_l1567_78e24b75a8_3._value if not local_t2p_l1567_78e24b75a8_3._state else local_t2p_l1567_78e24b75a8_3.get()
        local_t2p_l1571_b53a56d587_7 = local_t2p_l1571_b53a56d587_7._value if not local_t2p_l1571_b53a56d587_7._state else local_t2p_l1571_b53a56d587_7.get()
        local_t2p_l1572_4daf635c62_8 = local_t2p_l1572_4daf635c62_8._value if not local_t2p_l1572_4daf635c62_8._state else local_t2p_l1572_4daf635c62_8.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4800e8aa27, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4800e8aa27:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4800e8aa27 = True
    try:
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "data", True, True)
        local_t2p_l1573_d074ebd4a5_10 = value_10
        value_12 = local_t2p_l1573_d074ebd4a5_10
        value_13 = local_t2p_l1571_b53a56d587_7
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_13, True)
        value_15 = local_t2p_l1564_e5776ec7dd_0
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15, True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "case", True)
        value_18 = "sensitive"
        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
        value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_17, value_19, True)
        value_21 = not (value_20)
        value_22 = value_21
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
        if value_24:
            value_25 = local_t2p_l1573_d074ebd4a5_10
            value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25, True)
            local_t2p_l1574_538c9becae_26 = value_26
            value_28 = local_t2p_l1574_538c9becae_26
            value_29 = "toLowerCase"
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
            value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_28, value_30, True)
            local_t2p_l1575_20a0f2bf0e_31 = value_31
            value_33 = local_t2p_l1574_538c9becae_26
            value_34 = local_t2p_l1575_20a0f2bf0e_31
            value_35 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_33, value_34, True)
            local_t2p_l1576_0335a5efcf_35 = value_35
            value_37 = local_t2p_l1576_0335a5efcf_35
            value_38 = local_t2p_l1574_538c9becae_26
            value_39 = local_t2p_l1575_20a0f2bf0e_31
            value_40 = _Vector([], 0)
            local_t2p_l1577_59efa7a20f_40 = _Cell(value_40)
            value_42 = local_t2p_l1577_59efa7a20f_40
            value_43 = value_42
            value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_37, value_38, value_39, value_43, True)
            value_45 = value_44
            local_t2p_l1578_7ac6d9586f_45 = value_45
            value_47 = local_t2p_l1573_d074ebd4a5_10
            value_48 = local_t2p_l1578_7ac6d9586f_45
            value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_47, value_48, True)
            value_50 = local_t2p_l1578_7ac6d9586f_45
            value_51 = value_50
            value_52 = value_51
        else:
            pass
        value_53 = local_t2p_l1565_1c867710b4_1
        value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_53, True)
        local_t2p_l1579_8206e46504_54 = value_54
        value_56 = local_t2p_l1579_8206e46504_54
        value_57 = "has"
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
        value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_56, value_58, True)
        local_t2p_l1580_1909955480_59 = value_59
        value_61 = local_t2p_l1579_8206e46504_54
        value_62 = local_t2p_l1580_1909955480_59
        value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_61, value_62, True)
        local_t2p_l1581_2d87df055c_63 = value_63
        value_65 = local_t2p_l1581_2d87df055c_63
        value_66 = local_t2p_l1579_8206e46504_54
        value_67 = local_t2p_l1580_1909955480_59
        value_68 = local_t2p_l1573_d074ebd4a5_10
        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68, True)
        value_70 = _Cell(value_69)
        value_71 = _Vector([value_70], 1)
        local_t2p_l1582_c8f5bd2fef_71 = _Cell(value_71)
        value_73 = local_t2p_l1582_c8f5bd2fef_71
        value_74 = value_73
        value_75 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_65, value_66, value_67, value_74, True)
        value_76 = value_75
        value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_76, True)
        if value_77:
            value_78 = True
            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_78,))
            return value_79
        else:
            value_80 = local_t2p_l1566_95039040d1_2
            value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80, True)
            local_t2p_l1583_a645ce4491_81 = value_81
            value_83 = local_t2p_l1583_a645ce4491_81
            value_84 = "has"
            value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
            value_86 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_83, value_85, True)
            local_t2p_l1584_dc044e874b_86 = value_86
            value_88 = local_t2p_l1583_a645ce4491_81
            value_89 = local_t2p_l1584_dc044e874b_86
            value_90 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_88, value_89, True)
            local_t2p_l1585_321631bf4c_90 = value_90
            value_92 = local_t2p_l1585_321631bf4c_90
            value_93 = local_t2p_l1583_a645ce4491_81
            value_94 = local_t2p_l1584_dc044e874b_86
            value_95 = local_t2p_l1573_d074ebd4a5_10
            value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95, True)
            value_97 = _Cell(value_96)
            value_98 = _Vector([value_97], 1)
            local_t2p_l1586_768e866e13_98 = _Cell(value_98)
            value_100 = local_t2p_l1586_768e866e13_98
            value_101 = value_100
            value_102 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_92, value_93, value_94, value_101, True)
            value_103 = value_102
            value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_103, True)
            if value_104:
                value_105 = False
                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_105,))
                return value_106
            else:
                value_107 = local_t2p_l1572_4daf635c62_8
                value_108 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_107, "issues", True)
                local_t2p_l1587_003c71ccc2_108 = value_108
                value_110 = local_t2p_l1587_003c71ccc2_108
                value_111 = "push"
                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                value_113 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_110, value_112, True)
                local_t2p_l1588_00f54d98b5_113 = value_113
                value_115 = local_t2p_l1587_003c71ccc2_108
                value_116 = local_t2p_l1588_00f54d98b5_113
                value_117 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_115, value_116, True)
                local_t2p_l1589_cb5f17c588_117 = value_117
                value_119 = local_t2p_l1589_cb5f17c588_117
                value_120 = local_t2p_l1587_003c71ccc2_108
                value_121 = local_t2p_l1588_00f54d98b5_113
                value_122 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l1590_bf43ab69f7_122 = value_122
                value_124 = local_t2p_l1590_bf43ab69f7_122
                value_125 = "invalid_value"
                value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
                value_127 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_124, "code", value_126, True)
                value_128 = local_t2p_l1590_bf43ab69f7_122
                value_129 = "stringbool"
                value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
                value_131 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_128, "expected", value_130, True)
                value_132 = local_t2p_l1590_bf43ab69f7_122
                value_133 = _Vector([], 0)
                local_t2p_l1591_6a01b3a610_133 = _Cell(value_133)
                value_135 = local_t2p_l1591_6a01b3a610_133
                value_136 = local_t2p_l1565_1c867710b4_1
                value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136, True)
                value_138 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_135, value_137, True)
                value_139 = local_t2p_l1591_6a01b3a610_133
                value_140 = local_t2p_l1566_95039040d1_2
                value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_140, True)
                value_142 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_139, value_141, True)
                value_143 = local_t2p_l1591_6a01b3a610_133
                value_144 = value_143
                value_145 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_144, True)
                value_146 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_132, "values", value_145, True)
                value_147 = local_t2p_l1590_bf43ab69f7_122
                value_148 = local_t2p_l1572_4daf635c62_8
                value_149 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_148, "value", True)
                value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_147, "input", value_149, True)
                value_151 = local_t2p_l1590_bf43ab69f7_122
                value_152 = local_t2p_l1567_78e24b75a8_3
                value_153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_152, True)
                value_154 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_151, "inst", value_153, True)
                value_155 = local_t2p_l1590_bf43ab69f7_122
                value_156 = False
                value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_156,))
                value_158 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_155, "continue", value_157, True)
                value_159 = local_t2p_l1590_bf43ab69f7_122
                value_160 = value_159
                value_161 = _Cell(value_160)
                value_162 = _Vector([value_161], 1)
                local_t2p_l1592_e56ce52d78_162 = _Cell(value_162)
                value_164 = local_t2p_l1592_e56ce52d78_162
                value_165 = value_164
                value_166 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_119, value_120, value_121, value_165, True)
                value_167 = value_166
                value_168 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                local_t2p_l1593_28a1848bf9_168 = value_168
                value_170 = local_t2p_l1593_28a1848bf9_168
                value_171 = value_170
                return value_171
        value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_172
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ee19023c8d = False
def fn____npm_cache_packages_e149b34141797f1bdf_ee19023c8d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ee19023c8d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ee19023c8d, unit_73e301235121, unit_a47092e9b420
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ee19023c8d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_5 as unit_a47092e9b420
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ee19023c8d = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_a47092e9b420.fn____npm_cache_packages_e149b34141797f1bdf_4c1df55635(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_a47092e9b420.fn____npm_cache_packages_e149b34141797f1bdf_4c1df55635, invoke, clone, state._function_code(unit_a47092e9b420.fn____npm_cache_packages_e149b34141797f1bdf_4c1df55635), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:1893", "_uuidv7", 2.0, "function _uuidv7(Class, params) {\n    return new Class({\n        type: \"string\",\n        format: \"uuid\",\n        check: \"string_format\",\n        abort: false,\n        version: \"v7\",\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3ac618bd6d = False
def fn____npm_cache_packages_e149b34141797f1bdf_3ac618bd6d(state, local_t2p_l1675_fb8b5f4f14_0, local_t2p_l1676_cd24b91367_1, local_t2p_l1677_ab66f141b7_2, local_t2p_l1678_c6eacc41ab_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3ac618bd6d"
    if not _by_value:
        local_t2p_l1675_fb8b5f4f14_0 = local_t2p_l1675_fb8b5f4f14_0._value if not local_t2p_l1675_fb8b5f4f14_0._state else local_t2p_l1675_fb8b5f4f14_0.get()
        local_t2p_l1676_cd24b91367_1 = local_t2p_l1676_cd24b91367_1._value if not local_t2p_l1676_cd24b91367_1._state else local_t2p_l1676_cd24b91367_1.get()
        local_t2p_l1678_c6eacc41ab_3 = local_t2p_l1678_c6eacc41ab_3._value if not local_t2p_l1678_c6eacc41ab_3._state else local_t2p_l1678_c6eacc41ab_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ac618bd6d, unit_51fda80c043a, unit_ee3ad2c3b464
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ac618bd6d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_3 as unit_ee3ad2c3b464
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ac618bd6d = True
    try:
        value_5 = local_t2p_l1676_cd24b91367_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1678_c6eacc41ab_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1675_fb8b5f4f14_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1678_c6eacc41ab_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1678_c6eacc41ab_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_ee3ad2c3b464.fn____npm_cache_packages_e149b34141797f1bdf_a95a664e6c(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9f49952a46 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9f49952a46(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9f49952a46"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9f49952a46, unit_73e301235121, unit_f45ac231a06c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9f49952a46:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_d as unit_f45ac231a06c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9f49952a46 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_f45ac231a06c.fn____npm_cache_packages_e149b34141797f1bdf_f6ce97b26f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_f45ac231a06c.fn____npm_cache_packages_e149b34141797f1bdf_f6ce97b26f, invoke, clone, state._function_code(unit_f45ac231a06c.fn____npm_cache_packages_e149b34141797f1bdf_f6ce97b26f), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:5473", "_base64", 2.0, "function _base64(Class, params) {\n    return new Class({\n        type: \"string\",\n        format: \"base64\",\n        check: \"string_format\",\n        abort: false,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_df9de96628 = False
def fn____npm_cache_packages_e149b34141797f1bdf_df9de96628(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_df9de96628"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_df9de96628, unit_73e301235121, unit_997d38d68e54
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_df9de96628:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_c as unit_997d38d68e54
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_df9de96628 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_fe1ea7e1d9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_fe1ea7e1d9, invoke, clone, state._function_code(unit_997d38d68e54.fn____npm_cache_packages_e149b34141797f1bdf_fe1ea7e1d9), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:6695", "_jwt", 2.0, "function _jwt(Class, params) {\n    return new Class({\n        type: \"string\",\n        format: \"jwt\",\n        check: \"string_format\",\n        abort: false,\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_139566e1fc = False
def fn____npm_cache_packages_e149b34141797f1bdf_139566e1fc(state, local_t2p_l1743_be3afb5a83_0, local_t2p_l1744_8831f91762_1, local_t2p_l1745_aac493346b_2, local_t2p_l1746_0f8e5d6a4a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_139566e1fc"
    if not _by_value:
        local_t2p_l1743_be3afb5a83_0 = local_t2p_l1743_be3afb5a83_0._value if not local_t2p_l1743_be3afb5a83_0._state else local_t2p_l1743_be3afb5a83_0.get()
        local_t2p_l1744_8831f91762_1 = local_t2p_l1744_8831f91762_1._value if not local_t2p_l1744_8831f91762_1._state else local_t2p_l1744_8831f91762_1.get()
        local_t2p_l1746_0f8e5d6a4a_3 = local_t2p_l1746_0f8e5d6a4a_3._value if not local_t2p_l1746_0f8e5d6a4a_3._state else local_t2p_l1746_0f8e5d6a4a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_139566e1fc, unit_51fda80c043a, unit_c28a3c58d23a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_139566e1fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_a as unit_c28a3c58d23a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_139566e1fc = True
    try:
        value_5 = local_t2p_l1744_8831f91762_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1746_0f8e5d6a4a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1743_be3afb5a83_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1746_0f8e5d6a4a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1746_0f8e5d6a4a_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_c28a3c58d23a.fn____npm_cache_packages_e149b34141797f1bdf_128071a12e(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7fd4f03be2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7fd4f03be2(state, local_t2p_l1771_dbf24c329b_0, local_t2p_l1772_72bdba7adb_1, local_t2p_l1773_d2f56b3abe_2, local_t2p_l1774_3bfeff7585_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7fd4f03be2"
    if not _by_value:
        local_t2p_l1771_dbf24c329b_0 = local_t2p_l1771_dbf24c329b_0._value if not local_t2p_l1771_dbf24c329b_0._state else local_t2p_l1771_dbf24c329b_0.get()
        local_t2p_l1772_72bdba7adb_1 = local_t2p_l1772_72bdba7adb_1._value if not local_t2p_l1772_72bdba7adb_1._state else local_t2p_l1772_72bdba7adb_1.get()
        local_t2p_l1774_3bfeff7585_3 = local_t2p_l1774_3bfeff7585_3._value if not local_t2p_l1774_3bfeff7585_3._state else local_t2p_l1774_3bfeff7585_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7fd4f03be2, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7fd4f03be2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7fd4f03be2 = True
    try:
        value_5 = local_t2p_l1772_72bdba7adb_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1774_3bfeff7585_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1771_dbf24c329b_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1774_3bfeff7585_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1774_3bfeff7585_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = fn____npm_cache_packages_e149b34141797f1bdf_7dba43059a(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_76a649e23c = False
def fn____npm_cache_packages_e149b34141797f1bdf_76a649e23c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_76a649e23c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_76a649e23c, unit_0cabd0e8d364, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_76a649e23c:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_0 as unit_0cabd0e8d364
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_76a649e23c = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_5f48e6c56d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_5f48e6c56d, invoke, clone, state._function_code(unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_5f48e6c56d), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:11693", "_void", 2.0, "function _void(Class, params) {\n    return new Class({\n        type: \"void\",\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_da0736f20e = False
def fn____npm_cache_packages_e149b34141797f1bdf_da0736f20e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_da0736f20e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_da0736f20e, unit_0cabd0e8d364, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_da0736f20e:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_0 as unit_0cabd0e8d364
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_da0736f20e = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_7ab8ac6c35(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_7ab8ac6c35, invoke, clone, state._function_code(unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_7ab8ac6c35), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:12871", "_gt", 2.0, "function _gt(value, params) {\n    return new checks.$ZodCheckGreaterThan({\n        check: \"greater_than\",\n        ...util.normalizeParams(params),\n        value,\n        inclusive: false,\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_55733141b0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_55733141b0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_55733141b0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_55733141b0, unit_5f2b0be46afa, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_55733141b0:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_7 as unit_5f2b0be46afa
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_55733141b0 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_69b23d7b47(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_69b23d7b47, invoke, clone, state._function_code(unit_5f2b0be46afa.fn____npm_cache_packages_e149b34141797f1bdf_69b23d7b47), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:13499", "_negative", 1.0, "function _negative(params) {\n    return _lt(0, params);\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_96893b427d = False
def fn____npm_cache_packages_e149b34141797f1bdf_96893b427d(state, local_t2p_l1879_d1454baf46_0, local_t2p_l1880_657ac10569_1, local_t2p_l1881_7b0c7ba553_2, local_t2p_l1882_24408d83c1_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_96893b427d"
    if not _by_value:
        local_t2p_l1879_d1454baf46_0 = local_t2p_l1879_d1454baf46_0._value if not local_t2p_l1879_d1454baf46_0._state else local_t2p_l1879_d1454baf46_0.get()
        local_t2p_l1880_657ac10569_1 = local_t2p_l1880_657ac10569_1._value if not local_t2p_l1880_657ac10569_1._state else local_t2p_l1880_657ac10569_1.get()
        local_t2p_l1882_24408d83c1_3 = local_t2p_l1882_24408d83c1_3._value if not local_t2p_l1882_24408d83c1_3._state else local_t2p_l1882_24408d83c1_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_96893b427d, unit_51fda80c043a, unit_a47092e9b420
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_96893b427d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_5 as unit_a47092e9b420
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_96893b427d = True
    try:
        value_5 = local_t2p_l1880_657ac10569_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1882_24408d83c1_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1879_d1454baf46_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1882_24408d83c1_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1882_24408d83c1_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_a47092e9b420.fn____npm_cache_packages_e149b34141797f1bdf_c6d1083583(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4cfb5cade9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4cfb5cade9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4cfb5cade9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4cfb5cade9, unit_73e301235121, unit_c67d7eb9eeb9
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4cfb5cade9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_f as unit_c67d7eb9eeb9
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4cfb5cade9 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c67d7eb9eeb9.fn____npm_cache_packages_e149b34141797f1bdf_5f40b9fb97(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_c67d7eb9eeb9.fn____npm_cache_packages_e149b34141797f1bdf_5f40b9fb97, invoke, clone, state._function_code(unit_c67d7eb9eeb9.fn____npm_cache_packages_e149b34141797f1bdf_5f40b9fb97), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:15718", "_uppercase", 1.0, "function _uppercase(params) {\n    return new checks.$ZodCheckUpperCase({\n        check: \"string_format\",\n        format: \"uppercase\",\n        ...util.normalizeParams(params),\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cd15159d23 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cd15159d23(state, local_t2p_l1915_3f4f0d543f_0, local_t2p_l1916_6e9684e532_1, local_t2p_l1917_77e9bf6a1a_2, local_t2p_l1918_cd59199580_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cd15159d23"
    if not _by_value:
        local_t2p_l1915_3f4f0d543f_0 = local_t2p_l1915_3f4f0d543f_0._value if not local_t2p_l1915_3f4f0d543f_0._state else local_t2p_l1915_3f4f0d543f_0.get()
        local_t2p_l1916_6e9684e532_1 = local_t2p_l1916_6e9684e532_1._value if not local_t2p_l1916_6e9684e532_1._state else local_t2p_l1916_6e9684e532_1.get()
        local_t2p_l1918_cd59199580_3 = local_t2p_l1918_cd59199580_3._value if not local_t2p_l1918_cd59199580_3._state else local_t2p_l1918_cd59199580_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd15159d23, unit_51fda80c043a, unit_cbf8e0083660
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd15159d23:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_e as unit_cbf8e0083660
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd15159d23 = True
    try:
        value_5 = local_t2p_l1916_6e9684e532_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1918_cd59199580_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1915_3f4f0d543f_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1918_cd59199580_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1918_cd59199580_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1918_cd59199580_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_cbf8e0083660.fn____npm_cache_packages_e149b34141797f1bdf_0280d9ce93(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a3cd4b70d3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a3cd4b70d3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a3cd4b70d3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3cd4b70d3, unit_73e301235121, unit_c155941f91e8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3cd4b70d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_8 as unit_c155941f91e8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3cd4b70d3 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_f77ce9fecb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_f77ce9fecb, invoke, clone, state._function_code(unit_c155941f91e8.fn____npm_cache_packages_e149b34141797f1bdf_f77ce9fecb), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:18948", "_intersection", 3.0, "function _intersection(Class, left, right) {\n    return new Class({\n        type: \"intersection\",\n        left,\n        right,\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e06f731230 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e06f731230(state, local_t2p_l1983_bde9d906fe_0, local_t2p_l1984_2b51bcf4b0_1, local_t2p_l1985_5cf8a280ac_2, local_t2p_l1986_f10bbc911d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e06f731230"
    if not _by_value:
        local_t2p_l1983_bde9d906fe_0 = local_t2p_l1983_bde9d906fe_0._value if not local_t2p_l1983_bde9d906fe_0._state else local_t2p_l1983_bde9d906fe_0.get()
        local_t2p_l1984_2b51bcf4b0_1 = local_t2p_l1984_2b51bcf4b0_1._value if not local_t2p_l1984_2b51bcf4b0_1._state else local_t2p_l1984_2b51bcf4b0_1.get()
        local_t2p_l1986_f10bbc911d_3 = local_t2p_l1986_f10bbc911d_3._value if not local_t2p_l1986_f10bbc911d_3._state else local_t2p_l1986_f10bbc911d_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e06f731230, unit_51fda80c043a, unit_d970826ea183
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e06f731230:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_9 as unit_d970826ea183
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e06f731230 = True
    try:
        value_5 = local_t2p_l1984_2b51bcf4b0_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1986_f10bbc911d_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1983_bde9d906fe_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1986_f10bbc911d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1986_f10bbc911d_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1986_f10bbc911d_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_d970826ea183.fn____npm_cache_packages_e149b34141797f1bdf_fd88eeff27(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e58a9456fc = False
def fn____npm_cache_packages_e149b34141797f1bdf_e58a9456fc(state, local_t2p_l1987_b6d538e9cc_0, local_t2p_l1988_484bf9175f_1, local_t2p_l1989_b097d7e915_2, local_t2p_l1990_3d7817d003_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e58a9456fc"
    if not _by_value:
        local_t2p_l1987_b6d538e9cc_0 = local_t2p_l1987_b6d538e9cc_0._value if not local_t2p_l1987_b6d538e9cc_0._state else local_t2p_l1987_b6d538e9cc_0.get()
        local_t2p_l1988_484bf9175f_1 = local_t2p_l1988_484bf9175f_1._value if not local_t2p_l1988_484bf9175f_1._state else local_t2p_l1988_484bf9175f_1.get()
        local_t2p_l1990_3d7817d003_3 = local_t2p_l1990_3d7817d003_3._value if not local_t2p_l1990_3d7817d003_3._state else local_t2p_l1990_3d7817d003_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e58a9456fc, unit_51fda80c043a, unit_a47092e9b420
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e58a9456fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_5 as unit_a47092e9b420
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e58a9456fc = True
    try:
        value_5 = local_t2p_l1988_484bf9175f_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1990_3d7817d003_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1987_b6d538e9cc_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1990_3d7817d003_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1990_3d7817d003_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l1990_3d7817d003_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_a47092e9b420.fn____npm_cache_packages_e149b34141797f1bdf_f45b92cdff(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_82889a3e99 = False
def fn____npm_cache_packages_e149b34141797f1bdf_82889a3e99(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_82889a3e99"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_82889a3e99, unit_0cabd0e8d364, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_82889a3e99:
        from pcc_npm_zod.units.v4.core.api_34f12ea972.functions import part_0 as unit_0cabd0e8d364
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_82889a3e99 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_9bbce1585b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_9bbce1585b, invoke, clone, state._function_code(unit_0cabd0e8d364.fn____npm_cache_packages_e149b34141797f1bdf_9bbce1585b), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_api_js:23108", "_readonly", 2.0, "function _readonly(Class, innerType) {\n    return new Class({\n        type: \"readonly\",\n        innerType,\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
