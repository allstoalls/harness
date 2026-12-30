# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9 = False
def fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9(state):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9, unit_5eff9a3dc39c
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9:
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_module__643a62b2f9 = True
    _leaf_result = None
    value_1 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_a6a6ea32cd = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_ve_a6a6ea32cd(state, local_t2p_l163_2b47db7f96_0, local_t2p_l164_eedf7b2887_1, local_t2p_l165_e9f40e69ab_2, local_t2p_l166_17780fbaaa_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_ve_a6a6ea32cd"
    if not _by_value:
        local_t2p_l163_2b47db7f96_0 = local_t2p_l163_2b47db7f96_0._value if not local_t2p_l163_2b47db7f96_0._state else local_t2p_l163_2b47db7f96_0.get()
        local_t2p_l164_eedf7b2887_1 = local_t2p_l164_eedf7b2887_1._value if not local_t2p_l164_eedf7b2887_1._state else local_t2p_l164_eedf7b2887_1.get()
        local_t2p_l166_17780fbaaa_3 = local_t2p_l166_17780fbaaa_3._value if not local_t2p_l166_17780fbaaa_3._state else local_t2p_l166_17780fbaaa_3.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_a6a6ea32cd, unit_1e1d5992a89a, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_a6a6ea32cd:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_8 as unit_1e1d5992a89a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_ve_a6a6ea32cd = True
    try:
        value_5 = local_t2p_l164_eedf7b2887_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l166_17780fbaaa_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l163_2b47db7f96_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l166_17780fbaaa_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l166_17780fbaaa_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = _Cell(value_14)
        value_16 = unit_1e1d5992a89a.fn_vendor_cordis_src_reflect_ts_locate_7473_f934700934(state, value_6, value_8, value_10, value_12, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1861_c3598b6e0c = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1861_c3598b6e0c(state, local_t2p_l753_373fe7cb50_0, local_t2p_l754_13cbea76dc_1, local_t2p_l755_ee96717f92_2, local_t2p_l756_af3588b420_3, local_t2p_l757_7ae637eae5_4, local_t2p_l758_dbb6fcd482_5, local_t2p_l759_cb36c8a1f3_6, local_t2p_l760_affd952862_7, local_t2p_l761_f1fa3d661f_8, local_t2p_l762_958dc011ef_9, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1861_c3598b6e0c"
    if not _by_value:
        local_t2p_l754_13cbea76dc_1 = local_t2p_l754_13cbea76dc_1._value if not local_t2p_l754_13cbea76dc_1._state else local_t2p_l754_13cbea76dc_1.get()
        local_t2p_l755_ee96717f92_2 = local_t2p_l755_ee96717f92_2._value if not local_t2p_l755_ee96717f92_2._state else local_t2p_l755_ee96717f92_2.get()
        local_t2p_l759_cb36c8a1f3_6 = local_t2p_l759_cb36c8a1f3_6._value if not local_t2p_l759_cb36c8a1f3_6._state else local_t2p_l759_cb36c8a1f3_6.get()
        local_t2p_l760_affd952862_7 = local_t2p_l760_affd952862_7._value if not local_t2p_l760_affd952862_7._state else local_t2p_l760_affd952862_7.get()
        local_t2p_l761_f1fa3d661f_8 = local_t2p_l761_f1fa3d661f_8._value if not local_t2p_l761_f1fa3d661f_8._state else local_t2p_l761_f1fa3d661f_8.get()
        local_t2p_l762_958dc011ef_9 = local_t2p_l762_958dc011ef_9._value if not local_t2p_l762_958dc011ef_9._state else local_t2p_l762_958dc011ef_9.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1861_c3598b6e0c, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1861_c3598b6e0c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1861_c3598b6e0c = True
    try:
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "service", False, True)
        local_t2p_l763_8a8c0ae1d2_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "mixin", False, True)
        local_t2p_l764_cc48d4c60a_13 = value_13
        value_15 = local_t2p_l763_8a8c0ae1d2_11
        value_16 = local_t2p_l754_13cbea76dc_1
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_19 = local_t2p_l759_cb36c8a1f3_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l762_958dc011ef_9
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_20, value_22], 2)
        local_t2p_l765_375e29e749_23 = _Cell(value_23)
        value_25 = local_t2p_l765_375e29e749_23
        value_26 = value_25
        value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_17, value_18, value_26, "getTarget", True, True)
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_27, True)
        value_29 = local_t2p_l764_cc48d4c60a_13
        value_30 = local_t2p_l761_f1fa3d661f_8
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_30, True)
        if value_31:
            value_33 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
            value_33 = value_33._value if not value_33._state else value_33.get()
            value_34 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_33, "withProps", "withProps", True)
            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_36 = local_t2p_l761_f1fa3d661f_8
            value_37 = _Cell(value_36)
            value_38 = local_t2p_l763_8a8c0ae1d2_11
            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38, True)
            value_40 = _Cell(value_39)
            value_41 = _Vector([value_37, value_40], 2)
            local_t2p_l766_b9767ceb6a_41 = _Cell(value_41)
            value_43 = local_t2p_l766_b9767ceb6a_41
            value_44 = value_43
            value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_34, value_35, value_44, "withProps", True, True)
            value_32 = value_45
        else:
            value_46 = local_t2p_l763_8a8c0ae1d2_11
            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46, True)
            value_32 = value_47
        value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_32, True)
        value_49 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
        local_t2p_l767_4e0b331f2b_49 = value_49
        value_51 = local_t2p_l767_4e0b331f2b_49
        value_52 = "set"
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        value_54 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_51, value_53, True)
        local_t2p_l768_78a200b398_54 = value_54
        value_56 = local_t2p_l767_4e0b331f2b_49
        value_57 = local_t2p_l768_78a200b398_54
        value_58 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_56, value_57, True)
        local_t2p_l769_9461ad846f_58 = value_58
        value_60 = local_t2p_l769_9461ad846f_58
        value_61 = local_t2p_l767_4e0b331f2b_49
        value_62 = local_t2p_l768_78a200b398_54
        value_63 = local_t2p_l763_8a8c0ae1d2_11
        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
        value_65 = _Cell(value_64)
        value_66 = local_t2p_l755_ee96717f92_2
        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
        value_68 = _Cell(value_67)
        value_69 = local_t2p_l760_affd952862_7
        value_70 = _Cell(value_69)
        value_71 = local_t2p_l764_cc48d4c60a_13
        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71, True)
        value_73 = _Cell(value_72)
        value_74 = _Vector([value_65, value_68, value_70, value_73], 4)
        local_t2p_l770_844ab64cac_74 = _Cell(value_74)
        value_76 = local_t2p_l770_844ab64cac_74
        value_77 = value_76
        value_78 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_60, value_61, value_62, value_77, True)
        value_79 = value_78
        return value_79
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_80
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_2d02e27340 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_2d02e27340(state, local_t2p_l828_23cbb029ff_0, local_t2p_l829_99e41982d7_1, local_t2p_l830_503ec3ddf1_2, local_t2p_l831_ccd751c3fb_3, local_t2p_l832_11000a4a39_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_2d02e27340"
    if not _by_value:
        local_t2p_l828_23cbb029ff_0 = local_t2p_l828_23cbb029ff_0._value if not local_t2p_l828_23cbb029ff_0._state else local_t2p_l828_23cbb029ff_0.get()
        local_t2p_l829_99e41982d7_1 = local_t2p_l829_99e41982d7_1._value if not local_t2p_l829_99e41982d7_1._state else local_t2p_l829_99e41982d7_1.get()
        local_t2p_l830_503ec3ddf1_2 = local_t2p_l830_503ec3ddf1_2._value if not local_t2p_l830_503ec3ddf1_2._state else local_t2p_l830_503ec3ddf1_2.get()
        local_t2p_l831_ccd751c3fb_3 = local_t2p_l831_ccd751c3fb_3._value if not local_t2p_l831_ccd751c3fb_3._state else local_t2p_l831_ccd751c3fb_3.get()
        local_t2p_l832_11000a4a39_4 = local_t2p_l832_11000a4a39_4._value if not local_t2p_l832_11000a4a39_4._state else local_t2p_l832_11000a4a39_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_2d02e27340, unit_633a2436f9b6, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_2d02e27340:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_b as unit_633a2436f9b6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_2d02e27340 = True
    try:
        value_6 = local_t2p_l832_11000a4a39_4
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_6, "key_18152", "key", False, True)
        value_8 = local_t2p_l832_11000a4a39_4
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_8, "value_18157", "value", False, True)
        value_10 = local_t2p_l832_11000a4a39_4
        value_11 = local_t2p_l828_23cbb029ff_0
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l829_99e41982d7_1
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l830_503ec3ddf1_2
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l831_ccd751c3fb_3
        value_18 = _Cell(value_17)
        def value_19(capture0, capture1, capture2, capture3):
            def invoke(argument4):
                return unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_generat_2b22911fe2(state, capture0, capture1, capture2, capture3, _Cell(argument4))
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
            return _Function(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_generat_2b22911fe2, invoke, clone, state._function_code(unit_633a2436f9b6.fn_vendor_cordis_src_reflect_ts_t2p_generat_2b22911fe2), (state, capture0, capture1, capture2, capture3,))
        value_30 = value_19(value_12, value_14, value_16, value_18)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_a28989c88a = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_a28989c88a(state, local_t2p_l833_1647a4a6e9_0, local_t2p_l834_20f6b72b5c_1, local_t2p_l835_11a38ffe53_2, local_t2p_l836_70b0063153_3, local_t2p_l837_b176fe1916_4, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_a28989c88a"
    if not _by_value:
        local_t2p_l833_1647a4a6e9_0 = local_t2p_l833_1647a4a6e9_0._value if not local_t2p_l833_1647a4a6e9_0._state else local_t2p_l833_1647a4a6e9_0.get()
        local_t2p_l834_20f6b72b5c_1 = local_t2p_l834_20f6b72b5c_1._value if not local_t2p_l834_20f6b72b5c_1._state else local_t2p_l834_20f6b72b5c_1.get()
        local_t2p_l835_11a38ffe53_2 = local_t2p_l835_11a38ffe53_2._value if not local_t2p_l835_11a38ffe53_2._state else local_t2p_l835_11a38ffe53_2.get()
        local_t2p_l836_70b0063153_3 = local_t2p_l836_70b0063153_3._value if not local_t2p_l836_70b0063153_3._state else local_t2p_l836_70b0063153_3.get()
        local_t2p_l837_b176fe1916_4 = local_t2p_l837_b176fe1916_4._value if not local_t2p_l837_b176fe1916_4._state else local_t2p_l837_b176fe1916_4.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_a28989c88a, unit_a28d0c353178, unit_c99dae8318a7
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_a28989c88a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_f as unit_c99dae8318a7
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_a28989c88a = True
    try:
        value_6 = local_t2p_l837_b176fe1916_4
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextForOf_17823___6432ac7f3d(state, value_6, True)
        if value_7:
            value_8 = local_t2p_l837_b176fe1916_4
            value_9 = local_t2p_l833_1647a4a6e9_0
            value_10 = _Cell(value_9)
            value_11 = local_t2p_l834_20f6b72b5c_1
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l835_11a38ffe53_2
            value_14 = _Cell(value_13)
            value_15 = local_t2p_l836_70b0063153_3
            value_16 = _Cell(value_15)
            def value_17(capture0, capture1, capture2, capture3):
                def invoke(argument4):
                    return fn_vendor_cordis_src_reflect_ts_t2p_generat_2d02e27340(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                    value_20 = _Cell(value_19)
                    value_21 = capture1._value if not capture1._state else capture1.get()
                    value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                    value_23 = _Cell(value_22)
                    value_24 = capture2._value if not capture2._state else capture2.get()
                    value_25 = _Cell(value_24)
                    value_26 = capture3._value if not capture3._state else capture3.get()
                    value_27 = _Cell(value_26)
                    return value_17(value_20, value_23, value_25, value_27)
                return _Function(fn_vendor_cordis_src_reflect_ts_t2p_generat_2d02e27340, invoke, clone, state._function_code(fn_vendor_cordis_src_reflect_ts_t2p_generat_2d02e27340), (state, capture0, capture1, capture2, capture3,))
            value_28 = value_17(value_10, value_12, value_14, value_16)
            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_28, True)
        else:
            value_30 = local_t2p_l837_b176fe1916_4
            value_31 = local_t2p_l833_1647a4a6e9_0
            value_32 = _Cell(value_31)
            value_33 = local_t2p_l834_20f6b72b5c_1
            value_34 = _Cell(value_33)
            value_35 = local_t2p_l835_11a38ffe53_2
            value_36 = _Cell(value_35)
            value_37 = local_t2p_l836_70b0063153_3
            value_38 = _Cell(value_37)
            def value_39(capture0, capture1, capture2, capture3):
                def invoke(argument4):
                    return unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_generat_76784732a9(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                def clone():
                    value_40 = capture0._value if not capture0._state else capture0.get()
                    value_41 = _storage._copy_e18b50ad06c684(value_40, True)
                    value_42 = _Cell(value_41)
                    value_43 = capture1._value if not capture1._state else capture1.get()
                    value_44 = _storage._copy_e18b50ad06c684(value_43, True)
                    value_45 = _Cell(value_44)
                    value_46 = capture2._value if not capture2._state else capture2.get()
                    value_47 = _Cell(value_46)
                    value_48 = capture3._value if not capture3._state else capture3.get()
                    value_49 = _Cell(value_48)
                    return value_39(value_42, value_45, value_47, value_49)
                return _Function(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_generat_76784732a9, invoke, clone, state._function_code(unit_c99dae8318a7.fn_vendor_cordis_src_reflect_ts_t2p_generat_76784732a9), (state, capture0, capture1, capture2, capture3,))
            value_50 = value_39(value_32, value_34, value_36, value_38)
            value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_50, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_f0b7a158c1 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_17_f0b7a158c1(state, local_t2p_l934_aad8be63d6_0, local_t2p_l935_a115a2bb49_1, local_t2p_l936_06c9f58fca_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_17_f0b7a158c1"
    if not _by_value:
        local_t2p_l934_aad8be63d6_0 = local_t2p_l934_aad8be63d6_0._value if not local_t2p_l934_aad8be63d6_0._state else local_t2p_l934_aad8be63d6_0.get()
        local_t2p_l935_a115a2bb49_1 = local_t2p_l935_a115a2bb49_1._value if not local_t2p_l935_a115a2bb49_1._state else local_t2p_l935_a115a2bb49_1.get()
        local_t2p_l936_06c9f58fca_2 = local_t2p_l936_06c9f58fca_2._value if not local_t2p_l936_06c9f58fca_2._state else local_t2p_l936_06c9f58fca_2.get()
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_f0b7a158c1, unit_22cf4059b657, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_f0b7a158c1:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_d as unit_22cf4059b657
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_17_f0b7a158c1 = True
    try:
        value_4 = local_t2p_l934_aad8be63d6_0
        value_5 = local_t2p_l935_a115a2bb49_1
        value_6 = local_t2p_l936_06c9f58fca_2
        value_7 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_6, 0.0, True)
        value_8 = local_t2p_l936_06c9f58fca_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 1.0, True)
        value_10 = unit_22cf4059b657.fn_vendor_cordis_src_reflect_ts_t2p_method__2767247523(state, value_4, value_5, value_7, value_9, True)
        return value_10
        return None
    except _Return as returned:
        return returned.value
