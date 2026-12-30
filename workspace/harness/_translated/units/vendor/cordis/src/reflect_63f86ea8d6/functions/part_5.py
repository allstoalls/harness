# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501(state, local_t2p_l101_11840e347f_0, local_t2p_l102_cfdbf1cea5_1, local_t2p_l103_c6600a5705_2, local_t2p_l104_7e36effbcb_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501"
    if not _by_value:
        local_t2p_l101_11840e347f_0 = local_t2p_l101_11840e347f_0._value if not local_t2p_l101_11840e347f_0._state else local_t2p_l101_11840e347f_0.get()
        local_t2p_l102_cfdbf1cea5_1 = local_t2p_l102_cfdbf1cea5_1._value if not local_t2p_l102_cfdbf1cea5_1._state else local_t2p_l102_cfdbf1cea5_1.get()
        local_t2p_l104_7e36effbcb_3 = local_t2p_l104_7e36effbcb_3._value if not local_t2p_l104_7e36effbcb_3._state else local_t2p_l104_7e36effbcb_3.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501, unit_17c2fe8cd71e, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_2 as unit_17c2fe8cd71e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501 = True
    try:
        value_5 = local_t2p_l102_cfdbf1cea5_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l104_7e36effbcb_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l101_11840e347f_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l104_7e36effbcb_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_isSpecialPr_2cc7020516(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_ctor_44_efdd75a353 = False
def fn_vendor_cordis_src_reflect_ts_t2p_ctor_44_efdd75a353(state, local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, local_t2p_l154_d6377fcd0c_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_ctor_44_efdd75a353"
    if not _by_value:
        local_t2p_l151_9fc4f6207a_1 = local_t2p_l151_9fc4f6207a_1._value if not local_t2p_l151_9fc4f6207a_1._state else local_t2p_l151_9fc4f6207a_1.get()
        local_t2p_l152_3241db987f_2 = local_t2p_l152_3241db987f_2._value if not local_t2p_l152_3241db987f_2._state else local_t2p_l152_3241db987f_2.get()
        local_t2p_l153_32630c5be0_3 = local_t2p_l153_32630c5be0_3._value if not local_t2p_l153_32630c5be0_3._state else local_t2p_l153_32630c5be0_3.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_ctor_44_efdd75a353, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_ctor_44_efdd75a353:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_ctor_44_efdd75a353 = True
    try:
        value_6 = local_t2p_l151_9fc4f6207a_1
        value_7 = local_t2p_l152_3241db987f_2
        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_6, "ctx", value_7, True)
        value_9 = local_t2p_l151_9fc4f6207a_1
        value_10 = local_t2p_l153_32630c5be0_3
        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_9, "prefix", value_10, True)
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__1ac6fdf9a5 = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__1ac6fdf9a5(state, local_t2p_l337_e2a8cb9c5b_0, local_t2p_l338_73e917c1d2_1, local_t2p_l339_697156627f_2, local_t2p_l340_8671252379_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__1ac6fdf9a5"
    if not _by_value:
        local_t2p_l338_73e917c1d2_1 = local_t2p_l338_73e917c1d2_1._value if not local_t2p_l338_73e917c1d2_1._state else local_t2p_l338_73e917c1d2_1.get()
        local_t2p_l340_8671252379_3 = local_t2p_l340_8671252379_3._value if not local_t2p_l340_8671252379_3._state else local_t2p_l340_8671252379_3.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__1ac6fdf9a5, unit_3d0c4d3b503e, unit_5b13a77dc822, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__1ac6fdf9a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__1ac6fdf9a5 = True
    try:
        value_5 = local_t2p_l340_8671252379_3
        local_t2p_l341_e05c5baa67_5 = value_5
        value_7 = local_t2p_l341_e05c5baa67_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = _storage._equal_e18b50ad06c684(value_7, value_8)
        if value_9:
            value_11 = True
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
            value_10 = value_12
        else:
            value_13 = local_t2p_l341_e05c5baa67_5
            value_10 = value_13
        value_14 = value_10
        local_t2p_l342_b343c6b969_14 = value_14
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "key", False, True)
        local_t2p_l343_a5205c3b57_16 = value_16
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "impl", False, True)
        local_t2p_l344_14dfc5db96_18 = value_18
        value_20 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_20, "normalizeServiceName", "normalizeServiceName", True)
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_23 = local_t2p_l339_697156627f_2._value if not local_t2p_l339_697156627f_2._state else local_t2p_l339_697156627f_2.get()
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l345_3f7dd99a61_25 = _Cell(value_25)
        value_27 = local_t2p_l345_3f7dd99a61_25
        value_28 = value_27
        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_22, value_28, "normalizeServiceName", True, True)
        local_t2p_l346_6915abd1f2_29 = value_29
        value_31 = local_t2p_l346_6915abd1f2_29
        local_t2p_l339_697156627f_2._value = value_31
        local_t2p_l339_697156627f_2._state = 0
        value_32 = local_t2p_l346_6915abd1f2_29
        value_33 = value_32
        value_34 = value_33
        value_35 = local_t2p_l343_a5205c3b57_16
        value_36 = local_t2p_l338_73e917c1d2_1
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "ctx", True)
        value_38 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_38 = value_38._value if not value_38._state else value_38.get()
        value_39 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_38, "symbols", "symbols", True)
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "isolate", True)
        value_41 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_37, value_40, True)
        value_42 = local_t2p_l339_697156627f_2._value if not local_t2p_l339_697156627f_2._state else local_t2p_l339_697156627f_2.get()
        value_43 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_41, value_42, True)
        value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_43, True)
        value_45 = local_t2p_l344_14dfc5db96_18
        value_46 = local_t2p_l343_a5205c3b57_16
        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
        local_t2p_l347_8684e3be51_47 = value_47
        value_49 = local_t2p_l347_8684e3be51_47
        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_49, True)
        if value_50:
            value_52 = local_t2p_l338_73e917c1d2_1
            value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "store", True)
            value_54 = local_t2p_l343_a5205c3b57_16
            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
            value_56 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_53, value_55, True)
            value_51 = value_56
        else:
            value_57 = local_t2p_l347_8684e3be51_47
            value_51 = value_57
        value_58 = value_51
        value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_45, value_58, True)
        value_60 = local_t2p_l344_14dfc5db96_18
        value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60, True)
        value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_61, True)
        value_63 = not (value_62)
        value_64 = value_63
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_64,))
        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_65, True)
        if value_66:
            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_67
        else:
            pass
        value_68 = local_t2p_l342_b343c6b969_14
        local_t2p_l348_5ae7dcd2e8_68 = value_68
        value_70 = local_t2p_l348_5ae7dcd2e8_68
        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_70, True)
        if value_71:
            value_73 = local_t2p_l344_14dfc5db96_18
            value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73, True)
            value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_74, "ctx", True)
            value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_75, "fiber", True)
            value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_76, "isReady", True)
            value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_77, True)
            value_79 = not (value_78)
            value_80 = value_79
            value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_80,))
            value_72 = value_81
        else:
            value_82 = local_t2p_l348_5ae7dcd2e8_68
            value_72 = value_82
        value_83 = value_72
        value_84 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_83, True)
        if value_84:
            value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_85
        else:
            pass
        value_86 = local_t2p_l344_14dfc5db96_18
        value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86, True)
        return value_87
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_88
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__a797c827cb = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__a797c827cb(state, local_t2p_l658_63d3135f75_0, local_t2p_l659_baca5b472a_1, local_t2p_l660_4f8a1c8e3f_2, local_t2p_l661_e945fede9b_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__a797c827cb"
    if not _by_value:
        local_t2p_l658_63d3135f75_0 = local_t2p_l658_63d3135f75_0._value if not local_t2p_l658_63d3135f75_0._state else local_t2p_l658_63d3135f75_0.get()
        local_t2p_l659_baca5b472a_1 = local_t2p_l659_baca5b472a_1._value if not local_t2p_l659_baca5b472a_1._state else local_t2p_l659_baca5b472a_1.get()
        local_t2p_l661_e945fede9b_3 = local_t2p_l661_e945fede9b_3._value if not local_t2p_l661_e945fede9b_3._state else local_t2p_l661_e945fede9b_3.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__a797c827cb, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_633a2436f9b6, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__a797c827cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_b as unit_633a2436f9b6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__a797c827cb = True
    try:
        value_5 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_5, "normalizeServiceName", "normalizeServiceName", True)
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = local_t2p_l660_4f8a1c8e3f_2._value if not local_t2p_l660_4f8a1c8e3f_2._state else local_t2p_l660_4f8a1c8e3f_2.get()
        value_9 = _Cell(value_8)
        value_10 = _Vector([value_9], 1)
        local_t2p_l662_a458eb8ed8_10 = _Cell(value_10)
        value_12 = local_t2p_l662_a458eb8ed8_10
        value_13 = value_12
        value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_6, value_7, value_13, "normalizeServiceName", True, True)
        local_t2p_l663_97fcd78a94_14 = value_14
        value_16 = local_t2p_l663_97fcd78a94_14
        local_t2p_l660_4f8a1c8e3f_2._value = value_16
        local_t2p_l660_4f8a1c8e3f_2._state = 0
        value_17 = local_t2p_l663_97fcd78a94_14
        value_18 = value_17
        value_19 = value_18
        value_20 = local_t2p_l659_baca5b472a_1
        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "ctx", True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "fiber", True)
        local_t2p_l664_0e5f0726fa_22 = value_22
        value_24 = local_t2p_l664_0e5f0726fa_22
        value_25 = "effect"
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_24, value_26, True)
        local_t2p_l665_f03452befc_27 = value_27
        value_29 = local_t2p_l664_0e5f0726fa_22
        value_30 = local_t2p_l665_f03452befc_27
        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_29, value_30, True)
        local_t2p_l666_e16dd55cc3_31 = value_31
        value_33 = local_t2p_l666_e16dd55cc3_31
        value_34 = local_t2p_l664_0e5f0726fa_22
        value_35 = local_t2p_l665_f03452befc_27
        value_36 = local_t2p_l658_63d3135f75_0
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l659_baca5b472a_1
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l660_4f8a1c8e3f_2
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l661_e945fede9b_3
        value_43 = _Cell(value_42)
        def value_44(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_16_4f06ed4069(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_45 = capture0._value if not capture0._state else capture0.get()
                value_46 = _Cell(value_45)
                value_47 = capture1._value if not capture1._state else capture1.get()
                value_48 = _storage._copy_e18b50ad06c684(value_47, True)
                value_49 = _Cell(value_48)
                value_50 = capture2._value if not capture2._state else capture2.get()
                value_51 = _Cell(value_50)
                value_52 = capture3._value if not capture3._state else capture3.get()
                value_53 = _storage._copy_e18b50ad06c684(value_52, True)
                value_54 = _Cell(value_53)
                return value_44(value_46, value_49, value_51, value_54)
            return _Function(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_16_4f06ed4069, invoke, clone, state._function_code(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_call_16_4f06ed4069), (state, capture0, capture1, capture2, capture3,))
        value_55 = value_44(value_37, value_39, value_41, value_43)
        value_56 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_55, True)
        value_57 = _Cell(value_56)
        value_58 = "ctx.accessor("
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
        value_60 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
        local_t2p_l667_78a377b956_60 = value_60
        value_62 = local_t2p_l667_78a377b956_60
        value_63 = "stringify"
        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
        value_65 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_62, value_64, True)
        local_t2p_l668_105b601752_65 = value_65
        value_67 = local_t2p_l667_78a377b956_60
        value_68 = local_t2p_l668_105b601752_65
        value_69 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_67, value_68, True)
        local_t2p_l669_b5eb9cb06d_69 = value_69
        value_71 = local_t2p_l669_b5eb9cb06d_69
        value_72 = local_t2p_l667_78a377b956_60
        value_73 = local_t2p_l668_105b601752_65
        value_74 = local_t2p_l660_4f8a1c8e3f_2._value if not local_t2p_l660_4f8a1c8e3f_2._state else local_t2p_l660_4f8a1c8e3f_2.get()
        value_75 = _Cell(value_74)
        value_76 = _Vector([value_75], 1)
        local_t2p_l670_82db0306ec_76 = _Cell(value_76)
        value_78 = local_t2p_l670_82db0306ec_76
        value_79 = value_78
        value_80 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_71, value_72, value_73, value_79, True)
        value_81 = value_80
        value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_81, True)
        value_83 = ")"
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
        value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_82, value_84, True)
        value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_59, value_85, True)
        value_87 = _Cell(value_86)
        value_88 = _Vector([value_57, value_87], 2)
        local_t2p_l671_de96e09137_88 = _Cell(value_88)
        value_90 = local_t2p_l671_de96e09137_88
        value_91 = value_90
        value_92 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_33, value_34, value_35, value_91, True)
        value_93 = value_92
        return value_93
        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_94
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_method__d08948fc2a = False
def fn_vendor_cordis_src_reflect_ts_t2p_method__d08948fc2a(state, local_t2p_l691_23161ab220_0, local_t2p_l692_134db50d7d_1, local_t2p_l693_291882e2f9_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_method__d08948fc2a"
    if not _by_value:
        local_t2p_l691_23161ab220_0 = local_t2p_l691_23161ab220_0._value if not local_t2p_l691_23161ab220_0._state else local_t2p_l691_23161ab220_0.get()
        local_t2p_l692_134db50d7d_1 = local_t2p_l692_134db50d7d_1._value if not local_t2p_l692_134db50d7d_1._state else local_t2p_l692_134db50d7d_1.get()
        local_t2p_l693_291882e2f9_2 = local_t2p_l693_291882e2f9_2._value if not local_t2p_l693_291882e2f9_2._state else local_t2p_l693_291882e2f9_2.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__d08948fc2a, unit_1e10c5c55ee0, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__d08948fc2a:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_9 as unit_1e10c5c55ee0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_method__d08948fc2a = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "target", False, True)
        local_t2p_l694_4663863b8a_4 = value_4
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "prefix", False, True)
        local_t2p_l695_c036deef79_6 = value_6
        value_8 = local_t2p_l694_4663863b8a_4
        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l696_cdc11a75b6_9 = value_9
        value_11 = local_t2p_l696_cdc11a75b6_9
        value_12 = "freeze"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l697_7c5a81d2ed_14 = value_14
        value_16 = local_t2p_l696_cdc11a75b6_9
        value_17 = local_t2p_l697_7c5a81d2ed_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l698_842daee19c_18 = value_18
        value_20 = local_t2p_l698_842daee19c_18
        value_21 = local_t2p_l696_cdc11a75b6_9
        value_22 = local_t2p_l697_7c5a81d2ed_14
        value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l699_7be156771c_23 = value_23
        value_25 = local_t2p_l699_7be156771c_23
        value_26 = "create"
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
        value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_25, value_27, True)
        local_t2p_l700_7aaa304b72_28 = value_28
        value_30 = local_t2p_l699_7be156771c_23
        value_31 = local_t2p_l700_7aaa304b72_28
        value_32 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_30, value_31, True)
        local_t2p_l701_5f794eb7c4_32 = value_32
        value_34 = local_t2p_l701_5f794eb7c4_32
        value_35 = local_t2p_l699_7be156771c_23
        value_36 = local_t2p_l700_7aaa304b72_28
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_38 = _Cell(value_37)
        value_39 = _Vector([value_38], 1)
        local_t2p_l702_aeca9e656a_39 = _Cell(value_39)
        value_41 = local_t2p_l702_aeca9e656a_39
        value_42 = value_41
        value_43 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_34, value_35, value_36, value_42, True)
        value_44 = value_43
        value_45 = _Cell(value_44)
        value_46 = _Vector([value_45], 1)
        local_t2p_l703_80f3c30de0_46 = _Cell(value_46)
        value_48 = local_t2p_l703_80f3c30de0_46
        value_49 = value_48
        value_50 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_49, True)
        value_51 = value_50
        value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_51, True)
        value_53 = local_t2p_l695_c036deef79_6
        value_54 = local_t2p_l693_291882e2f9_2
        value_55 = ":"
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
        value_57 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_54, value_56, True)
        value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_53, value_57, True)
        value_59 = local_t2p_l692_134db50d7d_1
        local_t2p_l704_98633b8250_59 = value_59
        value_61 = local_t2p_l704_98633b8250_59
        value_62 = "accessor"
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
        value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_61, value_63, True)
        local_t2p_l705_e7f5534963_64 = value_64
        value_66 = local_t2p_l704_98633b8250_59
        value_67 = local_t2p_l705_e7f5534963_64
        value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_66, value_67, True)
        local_t2p_l706_09657225a7_68 = value_68
        value_70 = local_t2p_l706_09657225a7_68
        value_71 = local_t2p_l704_98633b8250_59
        value_72 = local_t2p_l705_e7f5534963_64
        value_73 = local_t2p_l693_291882e2f9_2
        value_74 = _Cell(value_73)
        value_75 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l707_808941561b_75 = value_75
        value_77 = local_t2p_l707_808941561b_75
        value_78 = local_t2p_l691_23161ab220_0
        value_79 = _Cell(value_78)
        value_80 = local_t2p_l694_4663863b8a_4
        value_81 = _Cell(value_80)
        value_82 = local_t2p_l695_c036deef79_6
        value_83 = _Cell(value_82)
        def value_84(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_1e10c5c55ee0.fn_vendor_cordis_src_reflect_ts_t2p_call_17_ce0152d508(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_85 = capture0._value if not capture0._state else capture0.get()
                value_86 = _Cell(value_85)
                value_87 = capture1._value if not capture1._state else capture1.get()
                value_88 = _Cell(value_87)
                value_89 = capture2._value if not capture2._state else capture2.get()
                value_90 = _Cell(value_89)
                return value_84(value_86, value_88, value_90)
            return _Function(unit_1e10c5c55ee0.fn_vendor_cordis_src_reflect_ts_t2p_call_17_ce0152d508, invoke, clone, state._function_code(unit_1e10c5c55ee0.fn_vendor_cordis_src_reflect_ts_t2p_call_17_ce0152d508), (state, capture0, capture1, capture2,))
        value_91 = value_84(value_79, value_81, value_83)
        value_92 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "get", 0.0, "", False, True, value_91, True)
        value_93 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_77, "get", value_92, True)
        value_94 = local_t2p_l707_808941561b_75
        value_95 = value_94
        value_96 = _Cell(value_95)
        value_97 = _Vector([value_74, value_96], 2)
        local_t2p_l708_5e30f2c0b4_97 = _Cell(value_97)
        value_99 = local_t2p_l708_5e30f2c0b4_97
        value_100 = value_99
        value_101 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_70, value_71, value_72, value_100, True)
        value_102 = value_101
        return value_102
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_103
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_58e145eb4f = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_58e145eb4f(state, local_t2p_l808_fcfd6368a8_0, local_t2p_l809_89e6ac0d34_1, local_t2p_l810_81e3dd0f30_2, local_t2p_l811_dbc73851c1_3, local_t2p_l812_8be75d12a9_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_58e145eb4f"
    if not _by_value:
        local_t2p_l808_fcfd6368a8_0 = local_t2p_l808_fcfd6368a8_0._value if not local_t2p_l808_fcfd6368a8_0._state else local_t2p_l808_fcfd6368a8_0.get()
        local_t2p_l809_89e6ac0d34_1 = local_t2p_l809_89e6ac0d34_1._value if not local_t2p_l809_89e6ac0d34_1._state else local_t2p_l809_89e6ac0d34_1.get()
        local_t2p_l810_81e3dd0f30_2 = local_t2p_l810_81e3dd0f30_2._value if not local_t2p_l810_81e3dd0f30_2._state else local_t2p_l810_81e3dd0f30_2.get()
        local_t2p_l811_dbc73851c1_3 = local_t2p_l811_dbc73851c1_3._value if not local_t2p_l811_dbc73851c1_3._state else local_t2p_l811_dbc73851c1_3.get()
        local_t2p_l812_8be75d12a9_4 = local_t2p_l812_8be75d12a9_4._value if not local_t2p_l812_8be75d12a9_4._state else local_t2p_l812_8be75d12a9_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_58e145eb4f, unit_486a33170457, unit_a28d0c353178, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_58e145eb4f:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_6 as unit_486a33170457
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_58e145eb4f = True
    try:
        value_6 = local_t2p_l812_8be75d12a9_4
        value_7 = local_t2p_l812_8be75d12a9_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "@t2:async:18151:18163:arrayPattern", True)
        value_9 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_8, 0.0, True)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_9, True)
        value_11 = local_t2p_l812_8be75d12a9_4
        value_12 = local_t2p_l808_fcfd6368a8_0
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l809_89e6ac0d34_1
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l810_81e3dd0f30_2
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l811_dbc73851c1_3
        value_19 = _Cell(value_18)
        def value_20(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_generat_8de2148aa9(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_21 = capture0._value if not capture0._state else capture0.get()
                value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                value_23 = _Cell(value_22)
                value_24 = capture1._value if not capture1._state else capture1.get()
                value_25 = _storage._copy_e18b50ad06c684(value_24, True)
                value_26 = _Cell(value_25)
                value_27 = capture2._value if not capture2._state else capture2.get()
                value_28 = _Cell(value_27)
                value_29 = capture3._value if not capture3._state else capture3.get()
                value_30 = _Cell(value_29)
                return value_20(value_23, value_26, value_28, value_30)
            return _Function(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_generat_8de2148aa9, invoke, clone, state._function_code(unit_486a33170457.fn_vendor_cordis_src_reflect_ts_t2p_generat_8de2148aa9), (state, capture0, capture1, capture2, capture3,))
        value_31 = value_20(value_13, value_15, value_17, value_19)
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_31, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_30af10107b = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_30af10107b(state, local_t2p_l843_fa5e63dcb0_0, local_t2p_l844_629c53ca5e_1, local_t2p_l845_203952d32f_2, local_t2p_l846_4f06959680_3, local_t2p_l847_6e7a22aa7c_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_30af10107b"
    if not _by_value:
        local_t2p_l843_fa5e63dcb0_0 = local_t2p_l843_fa5e63dcb0_0._value if not local_t2p_l843_fa5e63dcb0_0._state else local_t2p_l843_fa5e63dcb0_0.get()
        local_t2p_l844_629c53ca5e_1 = local_t2p_l844_629c53ca5e_1._value if not local_t2p_l844_629c53ca5e_1._state else local_t2p_l844_629c53ca5e_1.get()
        local_t2p_l845_203952d32f_2 = local_t2p_l845_203952d32f_2._value if not local_t2p_l845_203952d32f_2._state else local_t2p_l845_203952d32f_2.get()
        local_t2p_l846_4f06959680_3 = local_t2p_l846_4f06959680_3._value if not local_t2p_l846_4f06959680_3._state else local_t2p_l846_4f06959680_3.get()
        local_t2p_l847_6e7a22aa7c_4 = local_t2p_l847_6e7a22aa7c_4._value if not local_t2p_l847_6e7a22aa7c_4._state else local_t2p_l847_6e7a22aa7c_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_30af10107b, unit_621a3ceec29a, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_30af10107b:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_0 as unit_621a3ceec29a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_30af10107b = True
    try:
        value_6 = local_t2p_l847_6e7a22aa7c_4
        value_7 = local_t2p_l847_6e7a22aa7c_4
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "entries_17914", True)
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_8, True)
        value_10 = local_t2p_l847_6e7a22aa7c_4
        value_11 = local_t2p_l843_fa5e63dcb0_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l844_629c53ca5e_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l845_203952d32f_2
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l846_4f06959680_3
        value_18 = _Cell(value_17)
        def value_19(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_generat_c5b7841528(state, capture0, capture1, capture2, capture3, _Cell(argument4))
            def clone():
                value_20 = capture0._value if not capture0._state else capture0.get()
                value_21 = _storage._copy_e18b50ad06c684(value_20, True)
                value_22 = _Cell(value_21)
                value_23 = capture1._value if not capture1._state else capture1.get()
                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                value_25 = _Cell(value_24)
                value_26 = capture2._value if not capture2._state else capture2.get()
                value_27 = _Cell(value_26)
                value_28 = capture3._value if not capture3._state else capture3.get()
                value_29 = _Cell(value_28)
                return value_19(value_22, value_25, value_27, value_29)
            return _Function(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_generat_c5b7841528, invoke, clone, state._function_code(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_generat_c5b7841528), (state, capture0, capture1, capture2, capture3,))
        value_30 = value_19(value_12, value_14, value_16, value_18)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_a2aa47be3a = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_17_a2aa47be3a(state, local_t2p_l887_cde8f3ad78_0, local_t2p_l888_2e85d73c00_1, local_t2p_l889_49782b2e23_2, local_t2p_l890_81eec5714b_3, local_t2p_l891_d1382abcb2_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_17_a2aa47be3a"
    if not _by_value:
        local_t2p_l887_cde8f3ad78_0 = local_t2p_l887_cde8f3ad78_0._value if not local_t2p_l887_cde8f3ad78_0._state else local_t2p_l887_cde8f3ad78_0.get()
        local_t2p_l888_2e85d73c00_1 = local_t2p_l888_2e85d73c00_1._value if not local_t2p_l888_2e85d73c00_1._state else local_t2p_l888_2e85d73c00_1.get()
        local_t2p_l889_49782b2e23_2 = local_t2p_l889_49782b2e23_2._value if not local_t2p_l889_49782b2e23_2._state else local_t2p_l889_49782b2e23_2.get()
        local_t2p_l891_d1382abcb2_4 = local_t2p_l891_d1382abcb2_4._value if not local_t2p_l891_d1382abcb2_4._state else local_t2p_l891_d1382abcb2_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_a2aa47be3a, unit_51fda80c043a, unit_e52c2eb7c37a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_a2aa47be3a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_3 as unit_e52c2eb7c37a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_a2aa47be3a = True
    try:
        value_6 = local_t2p_l887_cde8f3ad78_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l891_d1382abcb2_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l888_2e85d73c00_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l889_49782b2e23_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l891_d1382abcb2_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_e52c2eb7c37a.fn_vendor_cordis_src_reflect_ts_t2p_fn_1795_5dbb413dc9(state, value_7, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_ctor_84_6079f6635e = False
def fn_vendor_cordis_src_reflect_ts_t2p_ctor_84_6079f6635e(state, local_t2p_l1032_ef2c76b35d_0, local_t2p_l1033_2226c52d3e_1, local_t2p_l1034_89709077ed_2, local_t2p_l1035_96afe2a29e_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_ctor_84_6079f6635e"
    if not _by_value:
        local_t2p_l1033_2226c52d3e_1 = local_t2p_l1033_2226c52d3e_1._value if not local_t2p_l1033_2226c52d3e_1._state else local_t2p_l1033_2226c52d3e_1.get()
        local_t2p_l1034_89709077ed_2 = local_t2p_l1034_89709077ed_2._value if not local_t2p_l1034_89709077ed_2._state else local_t2p_l1034_89709077ed_2.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_ctor_84_6079f6635e, unit_232313f05355, unit_51fda80c043a, unit_5b13a77dc822, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_ctor_84_6079f6635e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_ctor_84_6079f6635e = True
    try:
        value_5 = local_t2p_l1033_2226c52d3e_1
        value_6 = local_t2p_l1034_89709077ed_2
        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_5, "ctx", value_6, True)
        value_8 = local_t2p_l1033_2226c52d3e_1
        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l1036_fc230e2556_9 = value_9
        value_11 = local_t2p_l1036_fc230e2556_9
        value_12 = "create"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l1037_810c09e7d3_14 = value_14
        value_16 = local_t2p_l1036_fc230e2556_9
        value_17 = local_t2p_l1037_810c09e7d3_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l1038_e517f62b16_18 = value_18
        value_20 = local_t2p_l1038_e517f62b16_18
        value_21 = local_t2p_l1036_fc230e2556_9
        value_22 = local_t2p_l1037_810c09e7d3_14
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l1039_1785849b0e_25 = _Cell(value_25)
        value_27 = local_t2p_l1039_1785849b0e_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_28, True)
        value_30 = value_29
        value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_8, "store", value_30, True)
        value_32 = local_t2p_l1033_2226c52d3e_1
        value_33 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l1040_4a3a623d6b_33 = value_33
        value_35 = local_t2p_l1040_4a3a623d6b_33
        value_36 = "create"
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_35, value_37, True)
        local_t2p_l1041_ac7d1b4b58_38 = value_38
        value_40 = local_t2p_l1040_4a3a623d6b_33
        value_41 = local_t2p_l1041_ac7d1b4b58_38
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_40, value_41, True)
        local_t2p_l1042_a61ab5391d_42 = value_42
        value_44 = local_t2p_l1042_a61ab5391d_42
        value_45 = local_t2p_l1040_4a3a623d6b_33
        value_46 = local_t2p_l1041_ac7d1b4b58_38
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_48 = _Cell(value_47)
        value_49 = _Vector([value_48], 1)
        local_t2p_l1043_5ebca06a31_49 = _Cell(value_49)
        value_51 = local_t2p_l1043_5ebca06a31_49
        value_52 = value_51
        value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_44, value_45, value_46, value_52, True)
        value_54 = value_53
        value_55 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_32, "props", value_54, True)
        value_56 = local_t2p_l1033_2226c52d3e_1
        value_57 = 0.0
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_57,))
        value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDefineClassField_36923__14090ffac0(state, value_56, "_implCounter", value_58, True)
        value_60 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_60 = value_60._value if not value_60._state else value_60.get()
        value_61 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_60, "defineProperty", "defineProperty", True)
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_63 = local_t2p_l1033_2226c52d3e_1
        value_64 = _Cell(value_63)
        value_65 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_65 = value_65._value if not value_65._state else value_65.get()
        value_66 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_65, "symbols", "symbols", True)
        value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_66, "tracker", True)
        value_68 = _Cell(value_67)
        value_69 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1044_8a09be45bd_69 = value_69
        value_71 = local_t2p_l1044_8a09be45bd_69
        value_72 = "ctx"
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
        value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_71, "property", value_73, True)
        value_75 = local_t2p_l1044_8a09be45bd_69
        value_76 = True
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_76,))
        value_78 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_75, "noShadow", value_77, True)
        value_79 = local_t2p_l1044_8a09be45bd_69
        value_80 = value_79
        value_81 = _Cell(value_80)
        value_82 = _Vector([value_64, value_68, value_81], 3)
        local_t2p_l1045_ab2d5a769b_82 = _Cell(value_82)
        value_84 = local_t2p_l1045_ab2d5a769b_82
        value_85 = value_84
        value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_61, value_62, value_85, "defineProperty", True, True)
        value_87 = local_t2p_l1033_2226c52d3e_1
        local_t2p_l1046_8a5979f102_87 = value_87
        value_89 = local_t2p_l1046_8a5979f102_87
        value_90 = "mixin"
        value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
        value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_89, value_91, True)
        local_t2p_l1047_ebda1aa032_92 = value_92
        value_94 = local_t2p_l1046_8a5979f102_87
        value_95 = local_t2p_l1047_ebda1aa032_92
        value_96 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_94, value_95, True)
        local_t2p_l1048_766e164b27_96 = value_96
        value_98 = local_t2p_l1048_766e164b27_96
        value_99 = local_t2p_l1046_8a5979f102_87
        value_100 = local_t2p_l1047_ebda1aa032_92
        value_101 = "reflect"
        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
        value_103 = _Cell(value_102)
        value_104 = "get"
        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
        value_106 = _Cell(value_105)
        value_107 = "set"
        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
        value_109 = _Cell(value_108)
        value_110 = "provide"
        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
        value_112 = _Cell(value_111)
        value_113 = "accessor"
        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
        value_115 = _Cell(value_114)
        value_116 = "mixin"
        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
        value_118 = _Cell(value_117)
        value_119 = _Vector([value_106, value_109, value_112, value_115, value_118], 5)
        local_t2p_l1049_1a0bc7ea77_119 = _Cell(value_119)
        value_121 = local_t2p_l1049_1a0bc7ea77_119
        value_122 = value_121
        value_123 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_122, True)
        value_124 = _Cell(value_123)
        value_125 = _Vector([value_103, value_124], 2)
        local_t2p_l1050_c6e972a369_125 = _Cell(value_125)
        value_127 = local_t2p_l1050_c6e972a369_125
        value_128 = value_127
        value_129 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_98, value_99, value_100, value_128, True)
        value_130 = value_129
        value_131 = local_t2p_l1033_2226c52d3e_1
        local_t2p_l1051_c275c7fbfe_131 = value_131
        value_133 = local_t2p_l1051_c275c7fbfe_131
        value_134 = "mixin"
        value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
        value_136 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_133, value_135, True)
        local_t2p_l1052_78b45c0cec_136 = value_136
        value_138 = local_t2p_l1051_c275c7fbfe_131
        value_139 = local_t2p_l1052_78b45c0cec_136
        value_140 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_138, value_139, True)
        local_t2p_l1053_2918442e62_140 = value_140
        value_142 = local_t2p_l1053_2918442e62_140
        value_143 = local_t2p_l1051_c275c7fbfe_131
        value_144 = local_t2p_l1052_78b45c0cec_136
        value_145 = "fiber"
        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_145,))
        value_147 = _Cell(value_146)
        value_148 = "runtime"
        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
        value_150 = _Cell(value_149)
        value_151 = "effect"
        value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
        value_153 = _Cell(value_152)
        value_154 = _Vector([value_150, value_153], 2)
        local_t2p_l1054_6d22659b4b_154 = _Cell(value_154)
        value_156 = local_t2p_l1054_6d22659b4b_154
        value_157 = value_156
        value_158 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_157, True)
        value_159 = _Cell(value_158)
        value_160 = _Vector([value_147, value_159], 2)
        local_t2p_l1055_c754651b30_160 = _Cell(value_160)
        value_162 = local_t2p_l1055_c754651b30_160
        value_163 = value_162
        value_164 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_142, value_143, value_144, value_163, True)
        value_165 = value_164
        value_166 = local_t2p_l1033_2226c52d3e_1
        local_t2p_l1056_07a6cac437_166 = value_166
        value_168 = local_t2p_l1056_07a6cac437_166
        value_169 = "mixin"
        value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_169,))
        value_171 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_168, value_170, True)
        local_t2p_l1057_38a370793d_171 = value_171
        value_173 = local_t2p_l1056_07a6cac437_166
        value_174 = local_t2p_l1057_38a370793d_171
        value_175 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_173, value_174, True)
        local_t2p_l1058_45c2ad1b1e_175 = value_175
        value_177 = local_t2p_l1058_45c2ad1b1e_175
        value_178 = local_t2p_l1056_07a6cac437_166
        value_179 = local_t2p_l1057_38a370793d_171
        value_180 = "registry"
        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
        value_182 = _Cell(value_181)
        value_183 = "inject"
        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_183,))
        value_185 = _Cell(value_184)
        value_186 = "use"
        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
        value_188 = _Cell(value_187)
        value_189 = "plugin"
        value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_189,))
        value_191 = _Cell(value_190)
        value_192 = _Vector([value_185, value_188, value_191], 3)
        local_t2p_l1059_28710943fe_192 = _Cell(value_192)
        value_194 = local_t2p_l1059_28710943fe_192
        value_195 = value_194
        value_196 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_195, True)
        value_197 = _Cell(value_196)
        value_198 = _Vector([value_182, value_197], 2)
        local_t2p_l1060_b52a25be5c_198 = _Cell(value_198)
        value_200 = local_t2p_l1060_b52a25be5c_198
        value_201 = value_200
        value_202 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_177, value_178, value_179, value_201, True)
        value_203 = value_202
        value_204 = local_t2p_l1033_2226c52d3e_1
        local_t2p_l1061_5e89641294_204 = value_204
        value_206 = local_t2p_l1061_5e89641294_204
        value_207 = "mixin"
        value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
        value_209 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_206, value_208, True)
        local_t2p_l1062_6b4fc901c6_209 = value_209
        value_211 = local_t2p_l1061_5e89641294_204
        value_212 = local_t2p_l1062_6b4fc901c6_209
        value_213 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_211, value_212, True)
        local_t2p_l1063_0832bcb60b_213 = value_213
        value_215 = local_t2p_l1063_0832bcb60b_213
        value_216 = local_t2p_l1061_5e89641294_204
        value_217 = local_t2p_l1062_6b4fc901c6_209
        value_218 = "events"
        value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_218,))
        value_220 = _Cell(value_219)
        value_221 = "on"
        value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_221,))
        value_223 = _Cell(value_222)
        value_224 = "once"
        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_224,))
        value_226 = _Cell(value_225)
        value_227 = "parallel"
        value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_227,))
        value_229 = _Cell(value_228)
        value_230 = "emit"
        value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_230,))
        value_232 = _Cell(value_231)
        value_233 = "serial"
        value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_233,))
        value_235 = _Cell(value_234)
        value_236 = "bail"
        value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_236,))
        value_238 = _Cell(value_237)
        value_239 = "waterfall"
        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
        value_241 = _Cell(value_240)
        value_242 = _Vector([value_223, value_226, value_229, value_232, value_235, value_238, value_241], 7)
        local_t2p_l1064_86bb99a3f7_242 = _Cell(value_242)
        value_244 = local_t2p_l1064_86bb99a3f7_242
        value_245 = value_244
        value_246 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_245, True)
        value_247 = _Cell(value_246)
        value_248 = _Vector([value_220, value_247], 2)
        local_t2p_l1065_b6437e2bdf_248 = _Cell(value_248)
        value_250 = local_t2p_l1065_b6437e2bdf_248
        value_251 = value_250
        value_252 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_215, value_216, value_217, value_251, True)
        value_253 = value_252
        value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_254
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_constru_359b235b24 = False
def fn_vendor_cordis_src_reflect_ts_t2p_constru_359b235b24(state, local_t2p_l1066_a9cef2f0ee_0, local_t2p_l1067_c3e4b71e2a_1, local_t2p_l1068_9c6f4a6a20_2, local_t2p_l1069_35e641afb9_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_constru_359b235b24"
    if not _by_value:
        local_t2p_l1066_a9cef2f0ee_0 = local_t2p_l1066_a9cef2f0ee_0._value if not local_t2p_l1066_a9cef2f0ee_0._state else local_t2p_l1066_a9cef2f0ee_0.get()
        local_t2p_l1067_c3e4b71e2a_1 = local_t2p_l1067_c3e4b71e2a_1._value if not local_t2p_l1067_c3e4b71e2a_1._state else local_t2p_l1067_c3e4b71e2a_1.get()
        local_t2p_l1068_9c6f4a6a20_2 = local_t2p_l1068_9c6f4a6a20_2._value if not local_t2p_l1068_9c6f4a6a20_2._state else local_t2p_l1068_9c6f4a6a20_2.get()
        local_t2p_l1069_35e641afb9_3 = local_t2p_l1069_35e641afb9_3._value if not local_t2p_l1069_35e641afb9_3._state else local_t2p_l1069_35e641afb9_3.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_constru_359b235b24, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_constru_359b235b24:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_constru_359b235b24 = True
    try:
        value_5 = local_t2p_l1066_a9cef2f0ee_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1067_c3e4b71e2a_1
        value_8 = local_t2p_l1068_9c6f4a6a20_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        value_10 = local_t2p_l1069_35e641afb9_3
        value_11 = _Cell(value_10)
        value_12 = fn_vendor_cordis_src_reflect_ts_t2p_ctor_84_6079f6635e(state, value_6, value_7, value_9, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value
