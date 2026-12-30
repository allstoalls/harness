# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ev_bef2df98cf = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_ev_bef2df98cf(state) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_ev_bef2df98cf"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ev_bef2df98cf, unit_5f1acd6a945c, unit_adc6ddd27694, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ev_bef2df98cf:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_ev_bef2df98cf = True
    try:
        value_1 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_vendor_cordis_src_fiber_ts_t2p_module_re_f7771feba9
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18057__f90eae88fc = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_18057__f90eae88fc(state, local_t2p_l647_f7fab69391_0, local_t2p_l648_ad779565a6_1, local_t2p_l649_05842a0753_2, local_t2p_l650_18d74559bc_3, local_t2p_l651_34cfb1359f_4, local_t2p_l652_5894f26a25_5, local_t2p_l653_07b27e793e_6, local_t2p_l654_678a640f03_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_18057__f90eae88fc"
    if not _by_value:
        local_t2p_l648_ad779565a6_1 = local_t2p_l648_ad779565a6_1._value if not local_t2p_l648_ad779565a6_1._state else local_t2p_l648_ad779565a6_1.get()
        local_t2p_l649_05842a0753_2 = local_t2p_l649_05842a0753_2._value if not local_t2p_l649_05842a0753_2._state else local_t2p_l649_05842a0753_2.get()
        local_t2p_l650_18d74559bc_3 = local_t2p_l650_18d74559bc_3._value if not local_t2p_l650_18d74559bc_3._state else local_t2p_l650_18d74559bc_3.get()
        local_t2p_l654_678a640f03_7 = local_t2p_l654_678a640f03_7._value if not local_t2p_l654_678a640f03_7._state else local_t2p_l654_678a640f03_7.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18057__f90eae88fc, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18057__f90eae88fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18057__f90eae88fc = True
    try:
        value_9 = local_t2p_l649_05842a0753_2
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9, True)
        local_t2p_l655_353af15445_10 = value_10
        value_12 = local_t2p_l655_353af15445_10
        value_13 = "push"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_12, value_14, True)
        local_t2p_l656_cd98ff9fb5_15 = value_15
        value_17 = local_t2p_l655_353af15445_10
        value_18 = local_t2p_l656_cd98ff9fb5_15
        value_19 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_17, value_18, True)
        local_t2p_l657_7d4f4a1a81_19 = value_19
        value_21 = local_t2p_l657_7d4f4a1a81_19
        value_22 = local_t2p_l655_353af15445_10
        value_23 = local_t2p_l656_cd98ff9fb5_15
        value_24 = local_t2p_l654_678a640f03_7
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_25], 1)
        local_t2p_l658_63d3135f75_26 = _Cell(value_26)
        value_28 = local_t2p_l658_63d3135f75_26
        value_29 = value_28
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_21, value_22, value_23, value_29, True)
        value_31 = value_30
        value_32 = local_t2p_l648_ad779565a6_1
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_32, "_disposables", True)
        local_t2p_l659_baca5b472a_33 = value_33
        value_35 = local_t2p_l659_baca5b472a_33
        value_36 = "delete"
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
        value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_35, value_37, True)
        local_t2p_l660_4f8a1c8e3f_38 = value_38
        value_40 = local_t2p_l659_baca5b472a_33
        value_41 = local_t2p_l660_4f8a1c8e3f_38
        value_42 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_40, value_41, True)
        local_t2p_l661_e945fede9b_42 = value_42
        value_44 = local_t2p_l661_e945fede9b_42
        value_45 = local_t2p_l659_baca5b472a_33
        value_46 = local_t2p_l660_4f8a1c8e3f_38
        value_47 = local_t2p_l654_678a640f03_7
        value_48 = _Cell(value_47)
        value_49 = _Vector([value_48], 1)
        local_t2p_l662_a458eb8ed8_49 = _Cell(value_49)
        value_51 = local_t2p_l662_a458eb8ed8_49
        value_52 = value_51
        value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_44, value_45, value_46, value_52, True)
        value_54 = value_53
        value_55 = local_t2p_l654_678a640f03_7
        value_56 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_56 = value_56._value if not value_56._state else value_56.get()
        value_57 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_56, "symbols", "symbols", True)
        value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_57, "effect", True)
        value_59 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_55, value_58, True)
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59, True)
        if value_60:
            value_61 = local_t2p_l650_18d74559bc_3
            value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61, True)
            value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_62, "children", True)
            local_t2p_l663_97fcd78a94_63 = value_63
            value_65 = local_t2p_l663_97fcd78a94_63
            value_66 = "push"
            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
            value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_65, value_67, True)
            local_t2p_l664_0e5f0726fa_68 = value_68
            value_70 = local_t2p_l663_97fcd78a94_63
            value_71 = local_t2p_l664_0e5f0726fa_68
            value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_70, value_71, True)
            local_t2p_l665_f03452befc_72 = value_72
            value_74 = local_t2p_l665_f03452befc_72
            value_75 = local_t2p_l663_97fcd78a94_63
            value_76 = local_t2p_l664_0e5f0726fa_68
            value_77 = local_t2p_l654_678a640f03_7
            value_78 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
            value_78 = value_78._value if not value_78._state else value_78.get()
            value_79 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_78, "symbols", "symbols", True)
            value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_79, "effect", True)
            value_81 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_77, value_80, True)
            value_82 = _Cell(value_81)
            value_83 = _Vector([value_82], 1)
            local_t2p_l666_e16dd55cc3_83 = _Cell(value_83)
            value_85 = local_t2p_l666_e16dd55cc3_83
            value_86 = value_85
            value_87 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_74, value_75, value_76, value_86, True)
            value_88 = value_87
        else:
            pass
        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_89
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18652__6e1557bfc7 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_18652__6e1557bfc7(state, local_t2p_l701_5f794eb7c4_0, local_t2p_l702_aeca9e656a_1, local_t2p_l703_80f3c30de0_2, local_t2p_l704_98633b8250_3, local_t2p_l705_e7f5534963_4, local_t2p_l706_09657225a7_5, local_t2p_l707_808941561b_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_18652__6e1557bfc7"
    if not _by_value:
        local_t2p_l701_5f794eb7c4_0 = local_t2p_l701_5f794eb7c4_0._value if not local_t2p_l701_5f794eb7c4_0._state else local_t2p_l701_5f794eb7c4_0.get()
        local_t2p_l702_aeca9e656a_1 = local_t2p_l702_aeca9e656a_1._value if not local_t2p_l702_aeca9e656a_1._state else local_t2p_l702_aeca9e656a_1.get()
        local_t2p_l703_80f3c30de0_2 = local_t2p_l703_80f3c30de0_2._value if not local_t2p_l703_80f3c30de0_2._state else local_t2p_l703_80f3c30de0_2.get()
        local_t2p_l704_98633b8250_3 = local_t2p_l704_98633b8250_3._value if not local_t2p_l704_98633b8250_3._state else local_t2p_l704_98633b8250_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18652__6e1557bfc7, unit_73e301235121, unit_9cf40e83cb9a, unit_a0a667bbea49, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18652__6e1557bfc7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_d as unit_a0a667bbea49
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_18652__6e1557bfc7 = True
    try:
        value_8 = local_t2p_l704_98633b8250_3
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_8, "setupBarrier", True)
        local_t2p_l708_5e30f2c0b4_9 = value_9
        value_11 = local_t2p_l708_5e30f2c0b4_9
        value_12 = value_11.tag
        value_13 = value_12 == 0
        value_14 = value_13
        if not value_13:
            value_15 = local_t2p_l708_5e30f2c0b4_9
            value_16 = value_15.tag
            value_17 = value_16 == 1
            value_14 = value_17
        if value_14:
            value_19 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
            value_20 = local_t2p_l701_5f794eb7c4_0
            value_21 = _Cell(value_20)
            value_22 = local_t2p_l702_aeca9e656a_1
            value_23 = _Cell(value_22)
            value_24 = local_t2p_l703_80f3c30de0_2
            value_25 = _Cell(value_24)
            def value_26(capture0, capture1, capture2):
                def invoke(argument3, argument4, argument5, argument6):
                    return unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_1870_edd168017c(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                def clone():
                    value_27 = capture0._value if not capture0._state else capture0.get()
                    value_28 = _Cell(value_27)
                    value_29 = capture1._value if not capture1._state else capture1.get()
                    value_30 = _Cell(value_29)
                    value_31 = capture2._value if not capture2._state else capture2.get()
                    value_32 = _Cell(value_31)
                    return value_26(value_28, value_30, value_32)
                return _Function(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_1870_edd168017c, invoke, clone, state._function_code(unit_a0a667bbea49.fn_vendor_cordis_src_fiber_ts_t2p_call_1870_edd168017c), (state, capture0, capture1, capture2,))
            value_33 = value_26(value_21, value_23, value_25)
            value_34 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 2.0, "", False, True, value_33, True)
            value_35 = _Cell(value_34)
            value_36 = _Vector([value_35], 1)
            local_t2p_l709_b1faa52625_36 = _Cell(value_36)
            value_38 = local_t2p_l709_b1faa52625_36
            value_39 = value_38
            value_40 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_19, value_39, True)
            local_t2p_l710_4392852b6a_40 = value_40
            value_42 = local_t2p_l704_98633b8250_3
            value_43 = local_t2p_l710_4392852b6a_40
            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_42, value_43, True)
            value_45 = local_t2p_l710_4392852b6a_40
            value_46 = value_45
            value_18 = value_46
        else:
            value_47 = local_t2p_l708_5e30f2c0b4_9
            value_18 = value_47
        value_48 = value_18
        value_49 = value_48
        value_50 = local_t2p_l704_98633b8250_3
        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50, True)
        return value_51
        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_52
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_417bdbb82c = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_189_417bdbb82c(state, local_t2p_l737_ae3796d40f_0, local_t2p_l738_fd51c84d26_1, local_t2p_l739_4aee615c49_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_189_417bdbb82c"
    if not _by_value:
        local_t2p_l737_ae3796d40f_0 = local_t2p_l737_ae3796d40f_0._value if not local_t2p_l737_ae3796d40f_0._state else local_t2p_l737_ae3796d40f_0.get()
        local_t2p_l738_fd51c84d26_1 = local_t2p_l738_fd51c84d26_1._value if not local_t2p_l738_fd51c84d26_1._state else local_t2p_l738_fd51c84d26_1.get()
        local_t2p_l739_4aee615c49_2 = local_t2p_l739_4aee615c49_2._value if not local_t2p_l739_4aee615c49_2._state else local_t2p_l739_4aee615c49_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_417bdbb82c, unit_60fbd6d9aa40, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_417bdbb82c:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_417bdbb82c = True
    try:
        value_4 = local_t2p_l739_4aee615c49_2
        value_5 = local_t2p_l739_4aee615c49_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, "reason_18965", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_6, True)
        value_8 = local_t2p_l739_4aee615c49_2
        value_9 = local_t2p_l737_ae3796d40f_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l738_fd51c84d26_1
        value_12 = _Cell(value_11)
        def value_13(capture0, capture1):
            def invoke(argument2):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_189_8521aa9fd2(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_14 = capture0._value if not capture0._state else capture0.get()
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _Cell(value_16)
                return value_13(value_15, value_17)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_189_8521aa9fd2, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_189_8521aa9fd2), (state, capture0, capture1,))
        value_18 = value_13(value_10, value_12)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_65c70ef696 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_189_65c70ef696(state, local_t2p_l743_aba8945b7f_0, local_t2p_l744_2ee26dfba0_1, local_t2p_l745_f8b0d923a9_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_189_65c70ef696"
    if not _by_value:
        local_t2p_l743_aba8945b7f_0 = local_t2p_l743_aba8945b7f_0._value if not local_t2p_l743_aba8945b7f_0._state else local_t2p_l743_aba8945b7f_0.get()
        local_t2p_l744_2ee26dfba0_1 = local_t2p_l744_2ee26dfba0_1._value if not local_t2p_l744_2ee26dfba0_1._state else local_t2p_l744_2ee26dfba0_1.get()
        local_t2p_l745_f8b0d923a9_2 = local_t2p_l745_f8b0d923a9_2._value if not local_t2p_l745_f8b0d923a9_2._state else local_t2p_l745_f8b0d923a9_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_65c70ef696, unit_4d00454b338b, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_65c70ef696:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_65c70ef696 = True
    try:
        value_4 = local_t2p_l745_f8b0d923a9_2
        value_5 = local_t2p_l743_aba8945b7f_0
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_5, True)
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = _Vector([], 0)
        local_t2p_l746_59fb67cb5d_8 = _Cell(value_8)
        value_10 = local_t2p_l746_59fb67cb5d_8
        value_11 = value_10
        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_6, value_7, value_11, "dispose", True, True)
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_12, True)
        value_14 = local_t2p_l745_f8b0d923a9_2
        value_15 = local_t2p_l743_aba8945b7f_0
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l744_2ee26dfba0_1
        value_18 = _Cell(value_17)
        def value_19(capture0, capture1):
            def invoke(argument2):
                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_189_902ff92814(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_20 = capture0._value if not capture0._state else capture0.get()
                value_21 = _Cell(value_20)
                value_22 = capture1._value if not capture1._state else capture1.get()
                value_23 = _Cell(value_22)
                return value_19(value_21, value_23)
            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_189_902ff92814, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_189_902ff92814), (state, capture0, capture1,))
        value_24 = value_19(value_16, value_18)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21185__9b71e40f67 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_21185__9b71e40f67(state, local_t2p_l912_0f23a44815_0, local_t2p_l913_fad8ad5d81_1, local_t2p_l914_cc39e8f058_2, local_t2p_l915_8f4ac80bf9_3, local_t2p_l916_39a91f0ae6_4, local_t2p_l917_2f1829726b_5, local_t2p_l918_0317907e44_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_21185__9b71e40f67"
    if not _by_value:
        local_t2p_l913_fad8ad5d81_1 = local_t2p_l913_fad8ad5d81_1._value if not local_t2p_l913_fad8ad5d81_1._state else local_t2p_l913_fad8ad5d81_1.get()
        local_t2p_l914_cc39e8f058_2 = local_t2p_l914_cc39e8f058_2._value if not local_t2p_l914_cc39e8f058_2._state else local_t2p_l914_cc39e8f058_2.get()
        local_t2p_l915_8f4ac80bf9_3 = local_t2p_l915_8f4ac80bf9_3._value if not local_t2p_l915_8f4ac80bf9_3._state else local_t2p_l915_8f4ac80bf9_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21185__9b71e40f67, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21185__9b71e40f67:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21185__9b71e40f67 = True
    try:
        value_8 = local_t2p_l914_cc39e8f058_2
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8, True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "epoch", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_10, True)
        value_12 = not (value_11)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
        if value_15:
            value_16 = local_t2p_l913_fad8ad5d81_1
            value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16, True)
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_19 = _Vector([], 0)
            local_t2p_l919_656cf0cafa_19 = _Cell(value_19)
            value_21 = local_t2p_l919_656cf0cafa_19
            value_22 = value_21
            value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_17, value_18, value_22, "dispose", True, True)
            return value_23
        else:
            pass
        value_24 = local_t2p_l915_8f4ac80bf9_3
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_24, True)
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_27 = local_t2p_l913_fad8ad5d81_1
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27, True)
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_29], 1)
        local_t2p_l920_69fd72e8f7_30 = _Cell(value_30)
        value_32 = local_t2p_l920_69fd72e8f7_30
        value_33 = value_32
        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_25, value_26, value_33, "finalizeDisposal", True, True)
        return value_34
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_35
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_d19c00422e = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_214_d19c00422e(state, local_t2p_l983_a39571ced0_0, local_t2p_l984_4cbc439eff_1, local_t2p_l985_b7ab385b8e_2, local_t2p_l986_7abf4359b2_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_214_d19c00422e"
    if not _by_value:
        local_t2p_l983_a39571ced0_0 = local_t2p_l983_a39571ced0_0._value if not local_t2p_l983_a39571ced0_0._state else local_t2p_l983_a39571ced0_0.get()
        local_t2p_l984_4cbc439eff_1 = local_t2p_l984_4cbc439eff_1._value if not local_t2p_l984_4cbc439eff_1._state else local_t2p_l984_4cbc439eff_1.get()
        local_t2p_l985_b7ab385b8e_2 = local_t2p_l985_b7ab385b8e_2._value if not local_t2p_l985_b7ab385b8e_2._state else local_t2p_l985_b7ab385b8e_2.get()
        local_t2p_l986_7abf4359b2_3 = local_t2p_l986_7abf4359b2_3._value if not local_t2p_l986_7abf4359b2_3._state else local_t2p_l986_7abf4359b2_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_d19c00422e, unit_4d00454b338b, unit_514c3ba0a3be, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_d19c00422e:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_d19c00422e = True
    try:
        value_5 = local_t2p_l986_7abf4359b2_3
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        local_t2p_l987_128bf4d0e4_6 = value_6
        value_8 = local_t2p_l987_128bf4d0e4_6
        value_9 = "resolve"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l988_22dce53925_11 = value_11
        value_13 = local_t2p_l987_128bf4d0e4_6
        value_14 = local_t2p_l988_22dce53925_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l989_7163d6439f_15 = value_15
        value_17 = local_t2p_l989_7163d6439f_15
        value_18 = local_t2p_l987_128bf4d0e4_6
        value_19 = local_t2p_l988_22dce53925_11
        value_20 = local_t2p_l983_a39571ced0_0
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = _Cell(value_21)
        value_23 = _Vector([value_22], 1)
        local_t2p_l990_71e5d6f3a1_23 = _Cell(value_23)
        value_25 = local_t2p_l990_71e5d6f3a1_23
        value_26 = value_25
        value_27 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_26, True)
        value_28 = value_27
        local_t2p_l991_c63456b38a_28 = value_28
        value_30 = local_t2p_l991_c63456b38a_28
        value_31 = "then"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_30, value_32, True)
        local_t2p_l992_84ffb169fd_33 = value_33
        value_35 = local_t2p_l991_c63456b38a_28
        value_36 = local_t2p_l992_84ffb169fd_33
        value_37 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_35, value_36, True)
        local_t2p_l993_41c02d6681_37 = value_37
        value_39 = local_t2p_l993_41c02d6681_37
        value_40 = local_t2p_l991_c63456b38a_28
        value_41 = local_t2p_l992_84ffb169fd_33
        value_42 = local_t2p_l985_b7ab385b8e_2
        value_43 = _Cell(value_42)
        value_44 = local_t2p_l984_4cbc439eff_1
        value_45 = _Cell(value_44)
        def value_46(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_2157_6abd692481(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_47 = capture0._value if not capture0._state else capture0.get()
                value_48 = _Cell(value_47)
                value_49 = capture1._value if not capture1._state else capture1.get()
                value_50 = _Cell(value_49)
                return value_46(value_48, value_50)
            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_2157_6abd692481, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_call_2157_6abd692481), (state, capture0, capture1,))
        value_51 = value_46(value_43, value_45)
        value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_51, True)
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_53], 1)
        local_t2p_l994_e408dcbc06_54 = _Cell(value_54)
        value_56 = local_t2p_l994_e408dcbc06_54
        value_57 = value_56
        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_39, value_40, value_41, value_57, True)
        value_59 = value_58
        local_t2p_l995_e0740b51c7_59 = value_59
        value_61 = local_t2p_l995_e0740b51c7_59
        value_62 = "then"
        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
        value_64 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_61, value_63, True)
        local_t2p_l996_fe74c5e2ac_64 = value_64
        value_66 = local_t2p_l995_e0740b51c7_59
        value_67 = local_t2p_l996_fe74c5e2ac_64
        value_68 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_66, value_67, True)
        local_t2p_l997_2b492acdb8_68 = value_68
        value_70 = local_t2p_l997_2b492acdb8_68
        value_71 = local_t2p_l995_e0740b51c7_59
        value_72 = local_t2p_l996_fe74c5e2ac_64
        value_73 = local_t2p_l986_7abf4359b2_3
        value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_73, "onFulfilled_21492", True)
        value_75 = _Cell(value_74)
        value_76 = local_t2p_l986_7abf4359b2_3
        value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_76, "onRejected_21505", True)
        value_78 = _Cell(value_77)
        value_79 = _Vector([value_75, value_78], 2)
        local_t2p_l998_cf72a4614e_79 = _Cell(value_79)
        value_81 = local_t2p_l998_cf72a4614e_79
        value_82 = value_81
        value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_70, value_71, value_72, value_82, True)
        value_84 = value_83
        value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_84, True)
        value_86 = local_t2p_l986_7abf4359b2_3
        value_87 = local_t2p_l983_a39571ced0_0
        value_88 = _Cell(value_87)
        value_89 = local_t2p_l984_4cbc439eff_1
        value_90 = _Cell(value_89)
        value_91 = local_t2p_l985_b7ab385b8e_2
        value_92 = _Cell(value_91)
        def value_93(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_214_30cb41282b(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_94 = capture0._value if not capture0._state else capture0.get()
                value_95 = _Cell(value_94)
                value_96 = capture1._value if not capture1._state else capture1.get()
                value_97 = _Cell(value_96)
                value_98 = capture2._value if not capture2._state else capture2.get()
                value_99 = _Cell(value_98)
                return value_93(value_95, value_97, value_99)
            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_214_30cb41282b, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_async_214_30cb41282b), (state, capture0, capture1, capture2,))
        value_100 = value_93(value_88, value_90, value_92)
        value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_86, value_100, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_17_da0ef8bf59 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_17_da0ef8bf59(state, local_t2p_l1026_e9986fd524_0, local_t2p_l1027_13f322c0dc_1, local_t2p_l1028_479a90378c_2, local_t2p_l1029_2426763fb3_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_17_da0ef8bf59"
    if not _by_value:
        local_t2p_l1026_e9986fd524_0 = local_t2p_l1026_e9986fd524_0._value if not local_t2p_l1026_e9986fd524_0._state else local_t2p_l1026_e9986fd524_0.get()
        local_t2p_l1027_13f322c0dc_1 = local_t2p_l1027_13f322c0dc_1._value if not local_t2p_l1027_13f322c0dc_1._state else local_t2p_l1027_13f322c0dc_1.get()
        local_t2p_l1028_479a90378c_2 = local_t2p_l1028_479a90378c_2._value if not local_t2p_l1028_479a90378c_2._state else local_t2p_l1028_479a90378c_2.get()
        local_t2p_l1029_2426763fb3_3 = local_t2p_l1029_2426763fb3_3._value if not local_t2p_l1029_2426763fb3_3._state else local_t2p_l1029_2426763fb3_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_17_da0ef8bf59, unit_11ed6c08da3e, unit_232313f05355, unit_46d50e75275d, unit_4d89f1d7a209, unit_514c3ba0a3be, unit_51fda80c043a, unit_5b13a77dc822, unit_5bbac5f8a3a6, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_60fbd6d9aa40, unit_7b3fe7ddb961, unit_7d0fb497d195, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_adc6ddd27694, unit_ce1b27041777, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_17_da0ef8bf59:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_b as unit_11ed6c08da3e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_17_da0ef8bf59 = True
    try:
        value_5 = local_t2p_l1029_2426763fb3_3
        local_t2p_l1030_27ce635381_5 = value_5
        value_7 = local_t2p_l1030_27ce635381_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = _storage._equal_e18b50ad06c684(value_7, value_8)
        if value_9:
            value_11 = "anonymous"
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
            value_10 = value_12
        else:
            value_13 = local_t2p_l1030_27ce635381_5
            value_10 = value_13
        value_14 = value_10
        local_t2p_l1031_6529ea265b_14 = value_14
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "disposables", False, True)
        local_t2p_l1032_ef2c76b35d_16 = value_16
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "disposing", True, True)
        local_t2p_l1033_2226c52d3e_18 = value_18
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "disposalTask", True, True)
        local_t2p_l1034_89709077ed_20 = value_20
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "dispose", False, True)
        local_t2p_l1035_96afe2a29e_22 = value_22
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "meta", False, True)
        local_t2p_l1036_fc230e2556_24 = value_24
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "runner", False, True)
        local_t2p_l1037_810c09e7d3_26 = value_26
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "task", True, True)
        local_t2p_l1038_e517f62b16_28 = value_28
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "executing", True, True)
        local_t2p_l1039_1785849b0e_30 = value_30
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "resolveSetup", True, True)
        local_t2p_l1040_4a3a623d6b_32 = value_32
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "rejectSetup", True, True)
        local_t2p_l1041_ac7d1b4b58_34 = value_34
        value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "setupBarrier", True, True)
        local_t2p_l1042_a61ab5391d_36 = value_36
        value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "setupFailed", True, True)
        local_t2p_l1043_5ebca06a31_38 = value_38
        value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "inFlight", True, True)
        local_t2p_l1044_8a09be45bd_40 = value_40
        value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "removeWrapper", True, True)
        local_t2p_l1045_ab2d5a769b_42 = value_42
        value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "waitForSetup", False, True)
        local_t2p_l1046_8a5979f102_44 = value_44
        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "disposeAfter", False, True)
        local_t2p_l1047_ebda1aa032_46 = value_46
        value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "finalizeDisposal", False, True)
        local_t2p_l1048_766e164b27_48 = value_48
        value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "wrapper", False, True)
        local_t2p_l1049_1a0bc7ea77_50 = value_50
        value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "disposeAsync", False, True)
        local_t2p_l1050_c6e972a369_52 = value_52
        value_54 = local_t2p_l1027_13f322c0dc_1
        local_t2p_l1051_c275c7fbfe_54 = value_54
        value_56 = local_t2p_l1051_c275c7fbfe_54
        value_57 = "assertLive"
        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
        value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_56, value_58, True)
        local_t2p_l1052_78b45c0cec_59 = value_59
        value_61 = local_t2p_l1051_c275c7fbfe_54
        value_62 = local_t2p_l1052_78b45c0cec_59
        value_63 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_61, value_62, True)
        local_t2p_l1053_2918442e62_63 = value_63
        value_65 = local_t2p_l1053_2918442e62_63
        value_66 = local_t2p_l1051_c275c7fbfe_54
        value_67 = local_t2p_l1052_78b45c0cec_59
        value_68 = _Vector([], 0)
        local_t2p_l1054_6d22659b4b_68 = _Cell(value_68)
        value_70 = local_t2p_l1054_6d22659b4b_68
        value_71 = value_70
        value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_65, value_66, value_67, value_71, True)
        value_73 = value_72
        value_74 = local_t2p_l1032_ef2c76b35d_16
        value_75 = _Vector([], 0)
        local_t2p_l1055_c754651b30_75 = _Cell(value_75)
        value_77 = local_t2p_l1055_c754651b30_75
        value_78 = value_77
        value_79 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_78, True)
        value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_74, value_79, True)
        value_81 = local_t2p_l1033_2226c52d3e_18
        value_82 = False
        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_82,))
        value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_81, value_83, True)
        value_85 = local_t2p_l1034_89709077ed_20
        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_85, value_86, True)
        value_88 = local_t2p_l1035_96afe2a29e_22
        value_89 = local_t2p_l1026_e9986fd524_0
        value_90 = _Cell(value_89)
        value_91 = local_t2p_l1032_ef2c76b35d_16
        value_92 = _Cell(value_91)
        value_93 = local_t2p_l1033_2226c52d3e_18
        value_94 = _Cell(value_93)
        value_95 = local_t2p_l1034_89709077ed_20
        value_96 = _Cell(value_95)
        def value_97(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1743_a0af116b3a(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_98 = capture0._value if not capture0._state else capture0.get()
                value_99 = _Cell(value_98)
                value_100 = capture1._value if not capture1._state else capture1.get()
                value_101 = _Cell(value_100)
                value_102 = capture2._value if not capture2._state else capture2.get()
                value_103 = _Cell(value_102)
                value_104 = capture3._value if not capture3._state else capture3.get()
                value_105 = _Cell(value_104)
                return value_97(value_99, value_101, value_103, value_105)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1743_a0af116b3a, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1743_a0af116b3a), (state, capture0, capture1, capture2, capture3,))
        value_106 = value_97(value_90, value_92, value_94, value_96)
        value_107 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "dispose", 0.0, "", False, True, value_106, True)
        value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_88, value_107, True)
        value_109 = local_t2p_l1036_fc230e2556_24
        value_110 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1056_07a6cac437_110 = value_110
        value_112 = local_t2p_l1056_07a6cac437_110
        value_113 = local_t2p_l1031_6529ea265b_14
        value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_112, "label", value_113, True)
        value_115 = local_t2p_l1056_07a6cac437_110
        value_116 = _Vector([], 0)
        local_t2p_l1057_38a370793d_116 = _Cell(value_116)
        value_118 = local_t2p_l1057_38a370793d_116
        value_119 = value_118
        value_120 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_119, True)
        value_121 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_115, "children", value_120, True)
        value_122 = local_t2p_l1056_07a6cac437_110
        value_123 = value_122
        value_124 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_109, value_123, True)
        value_125 = local_t2p_l1037_810c09e7d3_26
        value_126 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1058_45c2ad1b1e_126 = value_126
        value_128 = local_t2p_l1058_45c2ad1b1e_126
        value_129 = local_t2p_l1028_479a90378c_2
        value_130 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_128, "execute", value_129, True)
        value_131 = local_t2p_l1058_45c2ad1b1e_126
        value_132 = True
        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_132,))
        value_134 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_131, "epoch", value_133, True)
        value_135 = local_t2p_l1058_45c2ad1b1e_126
        value_136 = local_t2p_l1026_e9986fd524_0
        value_137 = _Cell(value_136)
        value_138 = local_t2p_l1027_13f322c0dc_1
        value_139 = _Cell(value_138)
        value_140 = local_t2p_l1032_ef2c76b35d_16
        value_141 = _Cell(value_140)
        value_142 = local_t2p_l1036_fc230e2556_24
        value_143 = _Cell(value_142)
        def value_144(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1805_34ecf90f4a(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_145 = capture0._value if not capture0._state else capture0.get()
                value_146 = _Cell(value_145)
                value_147 = capture1._value if not capture1._state else capture1.get()
                value_148 = _storage._copy_e18b50ad06c684(value_147, True)
                value_149 = _Cell(value_148)
                value_150 = capture2._value if not capture2._state else capture2.get()
                value_151 = _Cell(value_150)
                value_152 = capture3._value if not capture3._state else capture3.get()
                value_153 = _Cell(value_152)
                return value_144(value_146, value_149, value_151, value_153)
            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1805_34ecf90f4a, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1805_34ecf90f4a), (state, capture0, capture1, capture2, capture3,))
        value_154 = value_144(value_137, value_139, value_141, value_143)
        value_155 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "collect", 1.0, "", False, True, value_154, True)
        value_156 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_135, "collect", value_155, True)
        value_157 = local_t2p_l1058_45c2ad1b1e_126
        value_158 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_158 = value_158._value if not value_158._state else value_158.get()
        value_159 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_158, "buildOuterStack", "buildOuterStack", True)
        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_161 = _Vector([], 0)
        local_t2p_l1059_28710943fe_161 = _Cell(value_161)
        value_163 = local_t2p_l1059_28710943fe_161
        value_164 = value_163
        value_165 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_159, value_160, value_164, "buildOuterStack", True, True)
        value_166 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_157, "getOuterStack", value_165, True)
        value_167 = local_t2p_l1058_45c2ad1b1e_126
        value_168 = value_167
        value_169 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_125, value_168, True)
        value_170 = local_t2p_l1038_e517f62b16_28
        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_172 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_170, value_171, True)
        value_173 = local_t2p_l1039_1785849b0e_30
        value_174 = True
        value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_174,))
        value_176 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_173, value_175, True)
        value_177 = local_t2p_l1040_4a3a623d6b_32
        value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_179 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_177, value_178, True)
        value_180 = local_t2p_l1041_ac7d1b4b58_34
        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_182 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_180, value_181, True)
        value_183 = local_t2p_l1042_a61ab5391d_36
        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_185 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_183, value_184, True)
        value_186 = local_t2p_l1043_5ebca06a31_38
        value_187 = False
        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_187,))
        value_189 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_186, value_188, True)
        value_190 = local_t2p_l1044_8a09be45bd_40
        value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_192 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_190, value_191, True)
        value_193 = local_t2p_l1045_ab2d5a769b_42
        value_194 = local_t2p_l1026_e9986fd524_0
        value_195 = _Cell(value_194)
        def value_196(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_1861_66f6c271e2(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_197 = capture0._value if not capture0._state else capture0.get()
                value_198 = _Cell(value_197)
                return value_196(value_198)
            return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_1861_66f6c271e2, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_1861_66f6c271e2), (state, capture0,))
        value_199 = value_196(value_195)
        value_200 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "removeWrapper", 0.0, "", False, True, value_199, True)
        value_201 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_193, value_200, True)
        value_202 = local_t2p_l1046_8a5979f102_44
        value_203 = local_t2p_l1026_e9986fd524_0
        value_204 = _Cell(value_203)
        value_205 = local_t2p_l1040_4a3a623d6b_32
        value_206 = _Cell(value_205)
        value_207 = local_t2p_l1041_ac7d1b4b58_34
        value_208 = _Cell(value_207)
        value_209 = local_t2p_l1042_a61ab5391d_36
        value_210 = _Cell(value_209)
        def value_211(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1865_7f86079752(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_212 = capture0._value if not capture0._state else capture0.get()
                value_213 = _Cell(value_212)
                value_214 = capture1._value if not capture1._state else capture1.get()
                value_215 = _Cell(value_214)
                value_216 = capture2._value if not capture2._state else capture2.get()
                value_217 = _Cell(value_216)
                value_218 = capture3._value if not capture3._state else capture3.get()
                value_219 = _Cell(value_218)
                return value_211(value_213, value_215, value_217, value_219)
            return _Function(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1865_7f86079752, invoke, clone, state._function_code(unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_call_1865_7f86079752), (state, capture0, capture1, capture2, capture3,))
        value_220 = value_211(value_204, value_206, value_208, value_210)
        value_221 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "waitForSetup", 0.0, "", False, True, value_220, True)
        value_222 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_202, value_221, True)
        value_223 = local_t2p_l1047_ebda1aa032_46
        value_224 = local_t2p_l1026_e9986fd524_0
        value_225 = _Cell(value_224)
        value_226 = local_t2p_l1035_96afe2a29e_22
        value_227 = _Cell(value_226)
        def value_228(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_1885_d5bc37c029(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_229 = capture0._value if not capture0._state else capture0.get()
                value_230 = _Cell(value_229)
                value_231 = capture1._value if not capture1._state else capture1.get()
                value_232 = _Cell(value_231)
                return value_228(value_230, value_232)
            return _Function(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_1885_d5bc37c029, invoke, clone, state._function_code(unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_call_1885_d5bc37c029), (state, capture0, capture1,))
        value_233 = value_228(value_225, value_227)
        value_234 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "disposeAfter", 1.0, "", False, True, value_233, True)
        value_235 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_223, value_234, True)
        value_236 = local_t2p_l1048_766e164b27_48
        value_237 = local_t2p_l1026_e9986fd524_0
        value_238 = _Cell(value_237)
        value_239 = local_t2p_l1044_8a09be45bd_40
        value_240 = _Cell(value_239)
        value_241 = local_t2p_l1045_ab2d5a769b_42
        value_242 = _Cell(value_241)
        def value_243(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1908_dae901bbba(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_244 = capture0._value if not capture0._state else capture0.get()
                value_245 = _Cell(value_244)
                value_246 = capture1._value if not capture1._state else capture1.get()
                value_247 = _Cell(value_246)
                value_248 = capture2._value if not capture2._state else capture2.get()
                value_249 = _Cell(value_248)
                return value_243(value_245, value_247, value_249)
            return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1908_dae901bbba, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_call_1908_dae901bbba), (state, capture0, capture1, capture2,))
        value_250 = value_243(value_238, value_240, value_242)
        value_251 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "finalizeDisposal", 1.0, "", False, True, value_250, True)
        value_252 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_236, value_251, True)
        value_253 = local_t2p_l1049_1a0bc7ea77_50
        value_254 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
        value_254 = value_254._value if not value_254._state else value_254.get()
        value_255 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_254, "defineProperty", "defineProperty", True)
        value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_257 = local_t2p_l1026_e9986fd524_0
        value_258 = _Cell(value_257)
        value_259 = local_t2p_l1035_96afe2a29e_22
        value_260 = _Cell(value_259)
        value_261 = local_t2p_l1037_810c09e7d3_26
        value_262 = _Cell(value_261)
        value_263 = local_t2p_l1038_e517f62b16_28
        value_264 = _Cell(value_263)
        value_265 = local_t2p_l1039_1785849b0e_30
        value_266 = _Cell(value_265)
        value_267 = local_t2p_l1043_5ebca06a31_38
        value_268 = _Cell(value_267)
        value_269 = local_t2p_l1044_8a09be45bd_40
        value_270 = _Cell(value_269)
        value_271 = local_t2p_l1046_8a5979f102_44
        value_272 = _Cell(value_271)
        value_273 = local_t2p_l1047_ebda1aa032_46
        value_274 = _Cell(value_273)
        value_275 = local_t2p_l1048_766e164b27_48
        value_276 = _Cell(value_275)
        def value_277(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9):
            def invoke(argument10, argument11, argument12, argument13):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1961_f9a509123d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, _Cell(argument10), _Cell(argument11), _Cell(argument12), _Cell(argument13))
            def clone():
                value_278 = capture0._value if not capture0._state else capture0.get()
                value_279 = _Cell(value_278)
                value_280 = capture1._value if not capture1._state else capture1.get()
                value_281 = _Cell(value_280)
                value_282 = capture2._value if not capture2._state else capture2.get()
                value_283 = _Cell(value_282)
                value_284 = capture3._value if not capture3._state else capture3.get()
                value_285 = _Cell(value_284)
                value_286 = capture4._value if not capture4._state else capture4.get()
                value_287 = _Cell(value_286)
                value_288 = capture5._value if not capture5._state else capture5.get()
                value_289 = _Cell(value_288)
                value_290 = capture6._value if not capture6._state else capture6.get()
                value_291 = _Cell(value_290)
                value_292 = capture7._value if not capture7._state else capture7.get()
                value_293 = _Cell(value_292)
                value_294 = capture8._value if not capture8._state else capture8.get()
                value_295 = _Cell(value_294)
                value_296 = capture9._value if not capture9._state else capture9.get()
                value_297 = _Cell(value_296)
                return value_277(value_279, value_281, value_283, value_285, value_287, value_289, value_291, value_293, value_295, value_297)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1961_f9a509123d, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_1961_f9a509123d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9,))
        value_298 = value_277(value_258, value_260, value_262, value_264, value_266, value_268, value_270, value_272, value_274, value_276)
        value_299 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_298, True)
        value_300 = _Cell(value_299)
        value_301 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_301 = value_301._value if not value_301._state else value_301.get()
        value_302 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_301, "symbols", "symbols", True)
        value_303 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_302, "effect", True)
        value_304 = _Cell(value_303)
        value_305 = local_t2p_l1036_fc230e2556_24
        value_306 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_305, True)
        value_307 = _Cell(value_306)
        value_308 = _Vector([value_300, value_304, value_307], 3)
        local_t2p_l1060_b52a25be5c_308 = _Cell(value_308)
        value_310 = local_t2p_l1060_b52a25be5c_308
        value_311 = value_310
        value_312 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_255, value_256, value_311, "defineProperty", True, True)
        value_313 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_253, value_312, True)
        value_314 = state.global_vendor_cordis_src_fiber_ts_effectInertia_15fe4518b4
        value_314 = value_314._value if not value_314._state else value_314.get()
        value_315 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_314, "effectInertia", True)
        local_t2p_l1061_5e89641294_315 = value_315
        value_317 = local_t2p_l1061_5e89641294_315
        value_318 = "set"
        value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_318,))
        value_320 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_317, value_319, True)
        local_t2p_l1062_6b4fc901c6_320 = value_320
        value_322 = local_t2p_l1061_5e89641294_315
        value_323 = local_t2p_l1062_6b4fc901c6_320
        value_324 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_322, value_323, True)
        local_t2p_l1063_0832bcb60b_324 = value_324
        value_326 = local_t2p_l1063_0832bcb60b_324
        value_327 = local_t2p_l1061_5e89641294_315
        value_328 = local_t2p_l1062_6b4fc901c6_320
        value_329 = local_t2p_l1049_1a0bc7ea77_50
        value_330 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_329, True)
        value_331 = _Cell(value_330)
        value_332 = local_t2p_l1026_e9986fd524_0
        value_333 = _Cell(value_332)
        value_334 = local_t2p_l1044_8a09be45bd_40
        value_335 = _Cell(value_334)
        def value_336(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_call_2018_b35a28abbe(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_337 = capture0._value if not capture0._state else capture0.get()
                value_338 = _Cell(value_337)
                value_339 = capture1._value if not capture1._state else capture1.get()
                value_340 = _Cell(value_339)
                return value_336(value_338, value_340)
            return _Function(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_call_2018_b35a28abbe, invoke, clone, state._function_code(unit_11ed6c08da3e.fn_vendor_cordis_src_fiber_ts_t2p_call_2018_b35a28abbe), (state, capture0, capture1,))
        value_341 = value_336(value_333, value_335)
        value_342 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_341, True)
        value_343 = _Cell(value_342)
        value_344 = _Vector([value_331, value_343], 2)
        local_t2p_l1064_86bb99a3f7_344 = _Cell(value_344)
        value_346 = local_t2p_l1064_86bb99a3f7_344
        value_347 = value_346
        value_348 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_326, value_327, value_328, value_347, True)
        value_349 = value_348
        value_350 = local_t2p_l1027_13f322c0dc_1
        value_351 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_350, "_disposables", True)
        local_t2p_l1065_b6437e2bdf_351 = value_351
        value_353 = local_t2p_l1065_b6437e2bdf_351
        value_354 = "push"
        value_355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_354,))
        value_356 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_353, value_355, True)
        local_t2p_l1066_a9cef2f0ee_356 = value_356
        value_358 = local_t2p_l1065_b6437e2bdf_351
        value_359 = local_t2p_l1066_a9cef2f0ee_356
        value_360 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_358, value_359, True)
        local_t2p_l1067_c3e4b71e2a_360 = value_360
        value_362 = local_t2p_l1067_c3e4b71e2a_360
        value_363 = local_t2p_l1065_b6437e2bdf_351
        value_364 = local_t2p_l1066_a9cef2f0ee_356
        value_365 = local_t2p_l1049_1a0bc7ea77_50
        value_366 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_365, True)
        value_367 = _Cell(value_366)
        value_368 = _Vector([value_367], 1)
        local_t2p_l1068_9c6f4a6a20_368 = _Cell(value_368)
        value_370 = local_t2p_l1068_9c6f4a6a20_368
        value_371 = value_370
        value_372 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_362, value_363, value_364, value_371, True)
        value_373 = value_372
        local_t2p_l1069_35e641afb9_373 = value_373
        value_375 = local_t2p_l1045_ab2d5a769b_42
        value_376 = local_t2p_l1069_35e641afb9_373
        value_377 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_375, value_376, True)
        value_378 = local_t2p_l1069_35e641afb9_373
        value_379 = value_378
        value_380 = value_379
        value_381 = None
        try:
            try:
                def value_383():
                    nonlocal local_t2p_l1026_e9986fd524_0, local_t2p_l1027_13f322c0dc_1, local_t2p_l1028_479a90378c_2, local_t2p_l1029_2426763fb3_3
                    value_384 = local_t2p_l1027_13f322c0dc_1
                    local_t2p_l1070_222e61ecf2_384 = value_384
                    value_386 = local_t2p_l1070_222e61ecf2_384
                    value_387 = "_execute"
                    value_388 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_387,))
                    value_389 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_386, value_388, True)
                    local_t2p_l1071_f0f9021633_389 = value_389
                    value_391 = local_t2p_l1070_222e61ecf2_384
                    value_392 = local_t2p_l1071_f0f9021633_389
                    value_393 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_391, value_392, True)
                    local_t2p_l1072_381d99d455_393 = value_393
                    value_395 = local_t2p_l1072_381d99d455_393
                    value_396 = local_t2p_l1070_222e61ecf2_384
                    value_397 = local_t2p_l1071_f0f9021633_389
                    value_398 = local_t2p_l1037_810c09e7d3_26
                    value_399 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_398, True)
                    value_400 = _Cell(value_399)
                    value_401 = _Vector([value_400], 1)
                    local_t2p_l1073_d3f4cd62d8_401 = _Cell(value_401)
                    value_403 = local_t2p_l1073_d3f4cd62d8_401
                    value_404 = value_403
                    value_405 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_395, value_396, value_397, value_404, True)
                    value_406 = value_405
                    return value_406
                value_407 = value_383()
                local_t2p_l1074_a84142884e_407 = value_407
                value_409 = local_t2p_l1038_e517f62b16_28
                value_410 = local_t2p_l1074_a84142884e_407
                value_411 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_409, value_410, True)
                value_412 = local_t2p_l1074_a84142884e_407
                value_413 = value_412
                value_414 = value_413
            except _Thrown as value_382:
                if value_382.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1075_ffeb29e619_414 = _Cell(value_382.value)
                    value_416 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "cleanup", True, True)
                    local_t2p_l1076_f52cbb6b74_416 = value_416
                    def value_418():
                        nonlocal local_t2p_l1026_e9986fd524_0, local_t2p_l1027_13f322c0dc_1, local_t2p_l1028_479a90378c_2, local_t2p_l1029_2426763fb3_3
                        value_419 = False
                        value_420 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_419,))
                        local_t2p_l1077_62f6da52b6_420 = value_420
                        value_422 = local_t2p_l1039_1785849b0e_30
                        value_423 = local_t2p_l1077_62f6da52b6_420
                        value_424 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_422, value_423, True)
                        value_425 = local_t2p_l1077_62f6da52b6_420
                        value_426 = value_425
                        return value_426
                    value_427 = value_418()
                    value_428 = value_427
                    def value_429():
                        nonlocal local_t2p_l1026_e9986fd524_0, local_t2p_l1027_13f322c0dc_1, local_t2p_l1028_479a90378c_2, local_t2p_l1029_2426763fb3_3
                        value_430 = True
                        value_431 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_430,))
                        local_t2p_l1078_67d9741ce8_431 = value_431
                        value_433 = local_t2p_l1043_5ebca06a31_38
                        value_434 = local_t2p_l1078_67d9741ce8_431
                        value_435 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_433, value_434, True)
                        value_436 = local_t2p_l1078_67d9741ce8_431
                        value_437 = value_436
                        return value_437
                    value_438 = value_429()
                    value_439 = value_438
                    value_440 = local_t2p_l1037_810c09e7d3_26
                    value_441 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_440, True)
                    local_t2p_l1079_9cc8432b89_441 = value_441
                    value_443 = "epoch"
                    value_444 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_443,))
                    local_t2p_l1080_1e6d6bb388_444 = value_444
                    def value_446():
                        nonlocal local_t2p_l1026_e9986fd524_0, local_t2p_l1027_13f322c0dc_1, local_t2p_l1028_479a90378c_2, local_t2p_l1029_2426763fb3_3
                        value_447 = False
                        value_448 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_447,))
                        local_t2p_l1081_3a73078b19_448 = value_448
                        value_450 = local_t2p_l1079_9cc8432b89_441
                        value_451 = local_t2p_l1080_1e6d6bb388_444
                        value_452 = local_t2p_l1081_3a73078b19_448
                        value_453 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_450, value_451, value_452, True, True)
                        value_454 = local_t2p_l1081_3a73078b19_448
                        value_455 = value_454
                        return value_455
                    value_456 = value_446()
                    value_457 = value_456
                    value_458 = local_t2p_l1076_f52cbb6b74_416
                    value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_460 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_458, value_459, True)
                    value_461 = None
                    try:
                        try:
                            def value_463():
                                nonlocal local_t2p_l1026_e9986fd524_0, local_t2p_l1027_13f322c0dc_1, local_t2p_l1028_479a90378c_2, local_t2p_l1029_2426763fb3_3
                                value_464 = local_t2p_l1048_766e164b27_48
                                value_465 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_464, True)
                                value_466 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                value_467 = local_t2p_l1035_96afe2a29e_22
                                value_468 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_467, True)
                                value_469 = _Cell(value_468)
                                value_470 = _Vector([value_469], 1)
                                local_t2p_l1082_f5e6d694dc_470 = _Cell(value_470)
                                value_472 = local_t2p_l1082_f5e6d694dc_470
                                value_473 = value_472
                                value_474 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_465, value_466, value_473, "finalizeDisposal", True, True)
                                local_t2p_l1083_5432959034_474 = value_474
                                value_476 = local_t2p_l1076_f52cbb6b74_416
                                value_477 = local_t2p_l1083_5432959034_474
                                value_478 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_476, value_477, True)
                                value_479 = local_t2p_l1083_5432959034_474
                                value_480 = value_479
                                value_481 = value_480
                            value_463()
                        except _Thrown as value_462:
                            raise
                    except BaseException as value_462:
                        value_461 = value_462
                    if not isinstance(value_461, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_461):
                                def value_482():
                                    nonlocal local_t2p_l1026_e9986fd524_0, local_t2p_l1027_13f322c0dc_1, local_t2p_l1028_479a90378c_2, local_t2p_l1029_2426763fb3_3
                                    value_483 = local_t2p_l1041_ac7d1b4b58_34
                                    value_484 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_483, True)
                                    local_t2p_l1084_e30b5e190e_484 = value_484
                                    value_486 = local_t2p_l1084_e30b5e190e_484
                                    value_487 = value_486.tag
                                    value_488 = value_487 == 0
                                    value_489 = value_488
                                    if not value_488:
                                        value_490 = local_t2p_l1084_e30b5e190e_484
                                        value_491 = value_490.tag
                                        value_492 = value_491 == 1
                                        value_489 = value_492
                                    if value_489:
                                        value_494 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_493 = value_494
                                    else:
                                        value_495 = local_t2p_l1084_e30b5e190e_484
                                        value_496 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        value_497 = local_t2p_l1075_ffeb29e619_414._value if not local_t2p_l1075_ffeb29e619_414._state else local_t2p_l1075_ffeb29e619_414.get()
                                        value_498 = _Cell(value_497)
                                        value_499 = _Vector([value_498], 1)
                                        local_t2p_l1085_1218bcd9c5_499 = _Cell(value_499)
                                        value_501 = local_t2p_l1085_1218bcd9c5_499
                                        value_502 = value_501
                                        value_503 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_495, value_496, value_502, "rejectSetup", True, True)
                                        value_493 = value_503
                                    value_504 = value_493
                                value_482()
                        except BaseException as value_462:
                            value_461 = value_462
                    if value_461 is not None:
                        raise value_461
                    value_505 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
                    value_505 = value_505._value if not value_505._state else value_505.get()
                    value_506 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_505, "isObject", "isObject", True)
                    value_507 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    def value_508():
                        nonlocal local_t2p_l1026_e9986fd524_0, local_t2p_l1027_13f322c0dc_1, local_t2p_l1028_479a90378c_2, local_t2p_l1029_2426763fb3_3
                        value_509 = local_t2p_l1076_f52cbb6b74_416
                        value_510 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_509, True)
                        value_511 = _Cell(value_510)
                        value_512 = _Vector([value_511], 1)
                        local_t2p_l1086_57a3be4a1d_512 = _Cell(value_512)
                        value_514 = local_t2p_l1086_57a3be4a1d_512
                        value_515 = value_514
                        return value_515
                    value_516 = value_508()
                    value_517 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_506, value_507, value_516, "isObject", True, True)
                    local_t2p_l1087_3316335c97_517 = value_517
                    value_519 = local_t2p_l1087_3316335c97_517
                    value_520 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_519, True)
                    if value_520:
                        value_522 = local_t2p_l1076_f52cbb6b74_416
                        value_523 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_522, True)
                        value_524 = "then"
                        value_525 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_524,))
                        value_526 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_523, value_525, True)
                        value_527 = value_526
                        value_528 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_527,))
                        value_521 = value_528
                    else:
                        value_529 = local_t2p_l1087_3316335c97_517
                        value_521 = value_529
                    value_530 = value_521
                    value_531 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_530, True)
                    if value_531:
                        def value_532():
                            nonlocal local_t2p_l1026_e9986fd524_0, local_t2p_l1027_13f322c0dc_1, local_t2p_l1028_479a90378c_2, local_t2p_l1029_2426763fb3_3
                            value_533 = local_t2p_l1076_f52cbb6b74_416
                            value_534 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_533, True)
                            local_t2p_l1088_6ec90a5108_534 = value_534
                            value_536 = local_t2p_l1088_6ec90a5108_534
                            value_537 = "catch"
                            value_538 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_537,))
                            value_539 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_536, value_538, True)
                            local_t2p_l1089_a8052eb324_539 = value_539
                            value_541 = local_t2p_l1088_6ec90a5108_534
                            value_542 = local_t2p_l1089_a8052eb324_539
                            value_543 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_541, value_542, True)
                            local_t2p_l1090_04032e6ced_543 = value_543
                            value_545 = local_t2p_l1090_04032e6ced_543
                            value_546 = local_t2p_l1088_6ec90a5108_534
                            value_547 = local_t2p_l1089_a8052eb324_539
                            value_548 = local_t2p_l1026_e9986fd524_0
                            value_549 = _Cell(value_548)
                            value_550 = local_t2p_l1027_13f322c0dc_1
                            value_551 = _Cell(value_550)
                            def value_552(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_2085_a0e4a887c2(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_553 = capture0._value if not capture0._state else capture0.get()
                                    value_554 = _Cell(value_553)
                                    value_555 = capture1._value if not capture1._state else capture1.get()
                                    value_556 = _storage._copy_e18b50ad06c684(value_555, True)
                                    value_557 = _Cell(value_556)
                                    return value_552(value_554, value_557)
                                return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_2085_a0e4a887c2, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_call_2085_a0e4a887c2), (state, capture0, capture1,))
                            value_558 = value_552(value_549, value_551)
                            value_559 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_558, True)
                            value_560 = _Cell(value_559)
                            value_561 = _Vector([value_560], 1)
                            local_t2p_l1091_b2f5ec971b_561 = _Cell(value_561)
                            value_563 = local_t2p_l1091_b2f5ec971b_561
                            value_564 = value_563
                            value_565 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_545, value_546, value_547, value_564, True)
                            value_566 = value_565
                        value_532()
                    else:
                        pass
                    value_567 = local_t2p_l1075_ffeb29e619_414._value if not local_t2p_l1075_ffeb29e619_414._state else local_t2p_l1075_ffeb29e619_414.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_567, True)
                else:
                    raise
        except BaseException as value_382:
            value_381 = value_382
        if not isinstance(value_381, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_381):
                    pass
            except BaseException as value_382:
                value_381 = value_382
        if value_381 is not None:
            raise value_381
        value_568 = False
        value_569 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_568,))
        local_t2p_l1092_b1d9b8ff39_569 = value_569
        value_571 = local_t2p_l1039_1785849b0e_30
        value_572 = local_t2p_l1092_b1d9b8ff39_569
        value_573 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_571, value_572, True)
        value_574 = local_t2p_l1092_b1d9b8ff39_569
        value_575 = value_574
        value_576 = value_575
        value_577 = local_t2p_l1042_a61ab5391d_36
        value_578 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_577, True)
        value_579 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_578, True)
        if value_579:
            value_580 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
            local_t2p_l1093_c475a4fb51_580 = value_580
            value_582 = local_t2p_l1093_c475a4fb51_580
            value_583 = "resolve"
            value_584 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_583,))
            value_585 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_582, value_584, True)
            local_t2p_l1094_94c0690383_585 = value_585
            value_587 = local_t2p_l1093_c475a4fb51_580
            value_588 = local_t2p_l1094_94c0690383_585
            value_589 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_587, value_588, True)
            local_t2p_l1095_baf5403672_589 = value_589
            value_591 = local_t2p_l1095_baf5403672_589
            value_592 = local_t2p_l1093_c475a4fb51_580
            value_593 = local_t2p_l1094_94c0690383_585
            value_594 = local_t2p_l1038_e517f62b16_28
            value_595 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_594, True)
            value_596 = _Cell(value_595)
            value_597 = _Vector([value_596], 1)
            local_t2p_l1096_5d05e007d6_597 = _Cell(value_597)
            value_599 = local_t2p_l1096_5d05e007d6_597
            value_600 = value_599
            value_601 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_591, value_592, value_593, value_600, True)
            value_602 = value_601
            local_t2p_l1097_e0f447ecb2_602 = value_602
            value_604 = local_t2p_l1097_e0f447ecb2_602
            value_605 = "then"
            value_606 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_605,))
            value_607 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_604, value_606, True)
            local_t2p_l1098_5d247c8d0c_607 = value_607
            value_609 = local_t2p_l1097_e0f447ecb2_602
            value_610 = local_t2p_l1098_5d247c8d0c_607
            value_611 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_609, value_610, True)
            local_t2p_l1099_8ad209721c_611 = value_611
            value_613 = local_t2p_l1099_8ad209721c_611
            value_614 = local_t2p_l1097_e0f447ecb2_602
            value_615 = local_t2p_l1098_5d247c8d0c_607
            value_616 = local_t2p_l1040_4a3a623d6b_32
            value_617 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_616, True)
            value_618 = _Cell(value_617)
            value_619 = local_t2p_l1041_ac7d1b4b58_34
            value_620 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_619, True)
            value_621 = _Cell(value_620)
            value_622 = _Vector([value_618, value_621], 2)
            local_t2p_l1100_f951e1fb31_622 = _Cell(value_622)
            value_624 = local_t2p_l1100_f951e1fb31_622
            value_625 = value_624
            value_626 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_613, value_614, value_615, value_625, True)
            value_627 = value_626
        else:
            pass
        value_628 = local_t2p_l1038_e517f62b16_28
        value_629 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_628, True)
        local_t2p_l1101_34f40f1705_629 = value_629
        value_631 = local_t2p_l1101_34f40f1705_629
        value_632 = value_631.tag
        value_633 = value_632 == 0
        value_634 = value_633
        if not value_633:
            value_635 = local_t2p_l1101_34f40f1705_629
            value_636 = value_635.tag
            value_637 = value_636 == 1
            value_634 = value_637
        if value_634:
            value_639 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_638 = value_639
        else:
            value_640 = local_t2p_l1101_34f40f1705_629
            local_t2p_l1102_f3c56e2d52_640 = value_640
            value_642 = local_t2p_l1102_f3c56e2d52_640
            value_643 = "catch"
            value_644 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_643,))
            value_645 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_642, value_644, True)
            local_t2p_l1103_a74c1398dc_645 = value_645
            value_647 = local_t2p_l1102_f3c56e2d52_640
            value_648 = local_t2p_l1103_a74c1398dc_645
            value_649 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_647, value_648, True)
            local_t2p_l1104_b2e9ccb814_649 = value_649
            value_651 = local_t2p_l1104_b2e9ccb814_649
            value_652 = local_t2p_l1102_f3c56e2d52_640
            value_653 = local_t2p_l1103_a74c1398dc_645
            value_654 = local_t2p_l1026_e9986fd524_0
            value_655 = _Cell(value_654)
            value_656 = local_t2p_l1035_96afe2a29e_22
            value_657 = _Cell(value_656)
            value_658 = local_t2p_l1037_810c09e7d3_26
            value_659 = _Cell(value_658)
            value_660 = local_t2p_l1048_766e164b27_48
            value_661 = _Cell(value_660)
            def value_662(capture0, capture1, capture2, capture3):
                def invoke(argument4, argument5, argument6, argument7):
                    return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2118_39620ef86a(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                def clone():
                    value_663 = capture0._value if not capture0._state else capture0.get()
                    value_664 = _Cell(value_663)
                    value_665 = capture1._value if not capture1._state else capture1.get()
                    value_666 = _Cell(value_665)
                    value_667 = capture2._value if not capture2._state else capture2.get()
                    value_668 = _Cell(value_667)
                    value_669 = capture3._value if not capture3._state else capture3.get()
                    value_670 = _Cell(value_669)
                    return value_662(value_664, value_666, value_668, value_670)
                return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2118_39620ef86a, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2118_39620ef86a), (state, capture0, capture1, capture2, capture3,))
            value_671 = value_662(value_655, value_657, value_659, value_661)
            value_672 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_671, True)
            value_673 = _Cell(value_672)
            value_674 = _Vector([value_673], 1)
            local_t2p_l1105_9b84fb5548_674 = _Cell(value_674)
            value_676 = local_t2p_l1105_9b84fb5548_674
            value_677 = value_676
            value_678 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_651, value_652, value_653, value_677, True)
            value_679 = value_678
            local_t2p_l1106_9c8d00aa3c_679 = value_679
            value_681 = local_t2p_l1106_9c8d00aa3c_679
            value_682 = "catch"
            value_683 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_682,))
            value_684 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_681, value_683, True)
            local_t2p_l1107_9cec19b6df_684 = value_684
            value_686 = local_t2p_l1106_9c8d00aa3c_679
            value_687 = local_t2p_l1107_9cec19b6df_684
            value_688 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_686, value_687, True)
            local_t2p_l1108_afe448de57_688 = value_688
            value_690 = local_t2p_l1108_afe448de57_688
            value_691 = local_t2p_l1106_9c8d00aa3c_679
            value_692 = local_t2p_l1107_9cec19b6df_684
            value_693 = local_t2p_l1026_e9986fd524_0
            value_694 = _Cell(value_693)
            value_695 = local_t2p_l1027_13f322c0dc_1
            value_696 = _Cell(value_695)
            def value_697(capture0, capture1):
                def invoke(argument2, argument3, argument4, argument5):
                    return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2128_36162ed1e4(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                def clone():
                    value_698 = capture0._value if not capture0._state else capture0.get()
                    value_699 = _Cell(value_698)
                    value_700 = capture1._value if not capture1._state else capture1.get()
                    value_701 = _storage._copy_e18b50ad06c684(value_700, True)
                    value_702 = _Cell(value_701)
                    return value_697(value_699, value_702)
                return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2128_36162ed1e4, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_2128_36162ed1e4), (state, capture0, capture1,))
            value_703 = value_697(value_694, value_696)
            value_704 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_703, True)
            value_705 = _Cell(value_704)
            value_706 = _Vector([value_705], 1)
            local_t2p_l1109_d7d3661532_706 = _Cell(value_706)
            value_708 = local_t2p_l1109_d7d3661532_706
            value_709 = value_708
            value_710 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_690, value_691, value_692, value_709, True)
            value_711 = value_710
            value_638 = value_711
        value_712 = value_638
        value_713 = local_t2p_l1050_c6e972a369_52
        value_714 = local_t2p_l1026_e9986fd524_0
        value_715 = _Cell(value_714)
        value_716 = local_t2p_l1035_96afe2a29e_22
        value_717 = _Cell(value_716)
        value_718 = local_t2p_l1037_810c09e7d3_26
        value_719 = _Cell(value_718)
        value_720 = local_t2p_l1048_766e164b27_48
        value_721 = _Cell(value_720)
        def value_722(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6, argument7):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_2135_ded897a062(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
            def clone():
                value_723 = capture0._value if not capture0._state else capture0.get()
                value_724 = _Cell(value_723)
                value_725 = capture1._value if not capture1._state else capture1.get()
                value_726 = _Cell(value_725)
                value_727 = capture2._value if not capture2._state else capture2.get()
                value_728 = _Cell(value_727)
                value_729 = capture3._value if not capture3._state else capture3.get()
                value_730 = _Cell(value_729)
                return value_722(value_724, value_726, value_728, value_730)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_2135_ded897a062, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_2135_ded897a062), (state, capture0, capture1, capture2, capture3,))
        value_731 = value_722(value_715, value_717, value_719, value_721)
        value_732 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "disposeAsync", 0.0, "", False, True, value_731, True)
        value_733 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_713, value_732, True)
        value_734 = local_t2p_l1049_1a0bc7ea77_50
        value_735 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_734, True)
        local_t2p_l1110_fb1984120f_735 = value_735
        value_737 = "then"
        value_738 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_737,))
        local_t2p_l1111_d7942d751b_738 = value_738
        value_740 = local_t2p_l1038_e517f62b16_28
        value_741 = _Cell(value_740)
        value_742 = local_t2p_l1050_c6e972a369_52
        value_743 = _Cell(value_742)
        value_744 = local_t2p_l1026_e9986fd524_0
        value_745 = _Cell(value_744)
        def value_746(capture0, capture1, capture2):
            def invoke(argument3, argument4):
                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_415935e249(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
            def clone():
                value_747 = capture0._value if not capture0._state else capture0.get()
                value_748 = _Cell(value_747)
                value_749 = capture1._value if not capture1._state else capture1.get()
                value_750 = _Cell(value_749)
                value_751 = capture2._value if not capture2._state else capture2.get()
                value_752 = _Cell(value_751)
                return value_746(value_748, value_750, value_752)
            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_415935e249, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_arr_415935e249), (state, capture0, capture1, capture2,))
        value_753 = value_746(value_741, value_743, value_745)
        value_754 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsAsyncFunction_72852____aaff5219f2(state, "", 2.0, value_753, True)
        local_t2p_l1112_37cf3d75dc_754 = value_754
        value_756 = local_t2p_l1110_fb1984120f_735
        value_757 = local_t2p_l1111_d7942d751b_738
        value_758 = local_t2p_l1112_37cf3d75dc_754
        value_759 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_756, value_757, value_758, True, True)
        value_760 = local_t2p_l1112_37cf3d75dc_754
        value_761 = value_760
        value_762 = value_761
        value_763 = local_t2p_l1049_1a0bc7ea77_50
        value_764 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_763, True)
        raise _Return(value_764)
        value_765 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_765)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_fc42b5a678 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_21_fc42b5a678(state, local_t2p_l1126_0bb08889cf_0, local_t2p_l1127_4f25995696_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_21_fc42b5a678"
    if not _by_value:
        local_t2p_l1126_0bb08889cf_0 = local_t2p_l1126_0bb08889cf_0._value if not local_t2p_l1126_0bb08889cf_0._state else local_t2p_l1126_0bb08889cf_0.get()
        local_t2p_l1127_4f25995696_1 = local_t2p_l1127_4f25995696_1._value if not local_t2p_l1127_4f25995696_1._state else local_t2p_l1127_4f25995696_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_fc42b5a678, unit_51fda80c043a, unit_60fbd6d9aa40, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_fc42b5a678:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_21_fc42b5a678 = True
    try:
        value_3 = _Vector([], 0)
        local_t2p_l1128_a1f5f07b7e_3 = _Cell(value_3)
        value_5 = local_t2p_l1128_a1f5f07b7e_3
        value_6 = local_t2p_l1127_4f25995696_1
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "_disposables", True)
        value_8 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_5, value_7, True)
        value_9 = local_t2p_l1128_a1f5f07b7e_3
        value_10 = value_9
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_10, True)
        local_t2p_l1129_24b8944fa4_11 = value_11
        value_13 = local_t2p_l1129_24b8944fa4_11
        value_14 = "map"
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
        value_16 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_13, value_15, True)
        local_t2p_l1130_1245eab668_16 = value_16
        value_18 = local_t2p_l1129_24b8944fa4_11
        value_19 = local_t2p_l1130_1245eab668_16
        value_20 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_18, value_19, True)
        local_t2p_l1131_ecf8788dfa_20 = value_20
        value_22 = local_t2p_l1131_ecf8788dfa_20
        value_23 = local_t2p_l1129_24b8944fa4_11
        value_24 = local_t2p_l1130_1245eab668_16
        value_25 = local_t2p_l1126_0bb08889cf_0
        value_26 = _Cell(value_25)
        def value_27(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_2187_85bde0d77c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_28 = capture0._value if not capture0._state else capture0.get()
                value_29 = _Cell(value_28)
                return value_27(value_29)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_2187_85bde0d77c, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_call_2187_85bde0d77c), (state, capture0,))
        value_30 = value_27(value_26)
        value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "", False, True, value_30, True)
        value_32 = _Cell(value_31)
        value_33 = _Vector([value_32], 1)
        local_t2p_l1132_4570ac54ee_33 = _Cell(value_33)
        value_35 = local_t2p_l1132_4570ac54ee_33
        value_36 = value_35
        value_37 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_22, value_23, value_24, value_36, True)
        value_38 = value_37
        local_t2p_l1133_0ef4a9882e_38 = value_38
        value_40 = local_t2p_l1133_0ef4a9882e_38
        value_41 = "filter"
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
        value_43 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_40, value_42, True)
        local_t2p_l1134_0760a10d62_43 = value_43
        value_45 = local_t2p_l1133_0ef4a9882e_38
        value_46 = local_t2p_l1134_0760a10d62_43
        value_47 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_45, value_46, True)
        local_t2p_l1135_2adecf0759_47 = value_47
        value_49 = local_t2p_l1135_2adecf0759_47
        value_50 = local_t2p_l1133_0ef4a9882e_38
        value_51 = local_t2p_l1134_0760a10d62_43
        value_52 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Boolean", True, True)
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_53], 1)
        local_t2p_l1136_47c7ec5d96_54 = _Cell(value_54)
        value_56 = local_t2p_l1136_47c7ec5d96_54
        value_57 = value_56
        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_49, value_50, value_51, value_57, True)
        value_59 = value_58
        return value_59
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_60
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2335_9b11cd7efd = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2335_9b11cd7efd(state, local_t2p_l1236_b2972e2f1a_0, local_t2p_l1237_51684aa8a9_1, local_t2p_l1238_cfe46f1cdd_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2335_9b11cd7efd"
    if not _by_value:
        local_t2p_l1236_b2972e2f1a_0 = local_t2p_l1236_b2972e2f1a_0._value if not local_t2p_l1236_b2972e2f1a_0._state else local_t2p_l1236_b2972e2f1a_0.get()
        local_t2p_l1237_51684aa8a9_1 = local_t2p_l1237_51684aa8a9_1._value if not local_t2p_l1237_51684aa8a9_1._state else local_t2p_l1237_51684aa8a9_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2335_9b11cd7efd, unit_60fbd6d9aa40
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2335_9b11cd7efd:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2335_9b11cd7efd = True
    try:
        value_4 = local_t2p_l1236_b2972e2f1a_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l1237_51684aa8a9_1
        value_7 = unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_method_23_6f0da398e6(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_24_838dd93614 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_24_838dd93614(state, local_t2p_l1301_92099740ff_0, local_t2p_l1302_fa0bc6be84_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_24_838dd93614"
    if not _by_value:
        local_t2p_l1302_fa0bc6be84_1 = local_t2p_l1302_fa0bc6be84_1._value if not local_t2p_l1302_fa0bc6be84_1._state else local_t2p_l1302_fa0bc6be84_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_24_838dd93614, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_24_838dd93614:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_24_838dd93614 = True
    try:
        value_3 = local_t2p_l1302_fa0bc6be84_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "ctx", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "fiber", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "_effectiveConfig", True)
        return value_6
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_c5f53aec27 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_c5f53aec27(state, local_t2p_l1647_caa9f391ae_0, local_t2p_l1648_8c5590b543_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_c5f53aec27"
    if not _by_value:
        local_t2p_l1647_caa9f391ae_0 = local_t2p_l1647_caa9f391ae_0._value if not local_t2p_l1647_caa9f391ae_0._state else local_t2p_l1647_caa9f391ae_0.get()
        local_t2p_l1648_8c5590b543_1 = local_t2p_l1648_8c5590b543_1._value if not local_t2p_l1648_8c5590b543_1._state else local_t2p_l1648_8c5590b543_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_c5f53aec27, unit_4d00454b338b, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_c5f53aec27:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_c5f53aec27 = True
    try:
        value_3 = local_t2p_l1648_8c5590b543_1
        value_4 = local_t2p_l1648_8c5590b543_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l1647_caa9f391ae_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_84d06c6338(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_84d06c6338, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_84d06c6338), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_f58f98bf89 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_285_f58f98bf89(state, local_t2p_l1751_5e65aafe8c_0, local_t2p_l1752_a379a55461_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_285_f58f98bf89"
    if not _by_value:
        local_t2p_l1751_5e65aafe8c_0 = local_t2p_l1751_5e65aafe8c_0._value if not local_t2p_l1751_5e65aafe8c_0._state else local_t2p_l1751_5e65aafe8c_0.get()
        local_t2p_l1752_a379a55461_1 = local_t2p_l1752_a379a55461_1._value if not local_t2p_l1752_a379a55461_1._state else local_t2p_l1752_a379a55461_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_f58f98bf89, unit_4d00454b338b, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_f58f98bf89:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_285_f58f98bf89 = True
    try:
        value_3 = local_t2p_l1752_a379a55461_1
        value_4 = local_t2p_l1752_a379a55461_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "inertia", True)
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_6, True)
        value_8 = local_t2p_l1752_a379a55461_1
        value_9 = local_t2p_l1751_5e65aafe8c_0
        value_10 = _Cell(value_9)
        def value_11(capture0):
            def invoke(argument1):
                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_285_50ef77d6e6(state, capture0, _Cell(argument1))
            def clone():
                value_12 = capture0._value if not capture0._state else capture0.get()
                value_13 = _Cell(value_12)
                return value_11(value_13)
            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_285_50ef77d6e6, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_285_50ef77d6e6), (state, capture0,))
        value_14 = value_11(value_10)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_b363de78dc = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_288_b363de78dc(state, local_t2p_l1780_ea4bdc3f08_0, local_t2p_l1781_1b4cc8ff69_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_288_b363de78dc"
    if not _by_value:
        local_t2p_l1780_ea4bdc3f08_0 = local_t2p_l1780_ea4bdc3f08_0._value if not local_t2p_l1780_ea4bdc3f08_0._state else local_t2p_l1780_ea4bdc3f08_0.get()
        local_t2p_l1781_1b4cc8ff69_1 = local_t2p_l1781_1b4cc8ff69_1._value if not local_t2p_l1781_1b4cc8ff69_1._state else local_t2p_l1781_1b4cc8ff69_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_b363de78dc, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5bbac5f8a3a6, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_b363de78dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_a as unit_5bbac5f8a3a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_288_b363de78dc = True
    try:
        value_3 = local_t2p_l1781_1b4cc8ff69_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "fiber_28889", True)
        local_t2p_l1782_c3dc9bbc4e_4 = value_4
        value_6 = "_revision"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        local_t2p_l1783_c846255eaf_7 = value_7
        value_9 = local_t2p_l1782_c3dc9bbc4e_4
        value_10 = local_t2p_l1783_c846255eaf_7
        value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_9, value_10, True)
        value_12 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_11, True)
        local_t2p_l1784_efa9f9f464_12 = value_12
        value_14 = local_t2p_l1784_efa9f9f464_12
        value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_14, 1.0, True)
        local_t2p_l1785_f7aec42a27_15 = value_15
        value_17 = local_t2p_l1782_c3dc9bbc4e_4
        value_18 = local_t2p_l1783_c846255eaf_7
        value_19 = local_t2p_l1785_f7aec42a27_15
        value_20 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_17, value_18, value_19, True, True)
        value_21 = local_t2p_l1784_efa9f9f464_12
        value_22 = value_21
        value_23 = local_t2p_l1781_1b4cc8ff69_1
        value_24 = local_t2p_l1780_ea4bdc3f08_0
        value_25 = _Cell(value_24)
        def value_26(capture0):
            def invoke(argument1):
                return unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_288_293342920d(state, capture0, _Cell(argument1))
            def clone():
                value_27 = capture0._value if not capture0._state else capture0.get()
                value_28 = _Cell(value_27)
                return value_26(value_28)
            return _Function(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_288_293342920d, invoke, clone, state._function_code(unit_5bbac5f8a3a6.fn_vendor_cordis_src_fiber_ts_t2p_async_288_293342920d), (state, capture0,))
        value_29 = value_26(value_25)
        value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_29, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_76b2703e35 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_76b2703e35(state, local_t2p_l2009_f670b30780_0, local_t2p_l2010_212b194a15_1, local_t2p_l2011_a12269e2a2_2, local_t2p_l2012_bae27620fb_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_76b2703e35"
    if not _by_value:
        local_t2p_l2009_f670b30780_0 = local_t2p_l2009_f670b30780_0._value if not local_t2p_l2009_f670b30780_0._state else local_t2p_l2009_f670b30780_0.get()
        local_t2p_l2010_212b194a15_1 = local_t2p_l2010_212b194a15_1._value if not local_t2p_l2010_212b194a15_1._state else local_t2p_l2010_212b194a15_1.get()
        local_t2p_l2011_a12269e2a2_2 = local_t2p_l2011_a12269e2a2_2._value if not local_t2p_l2011_a12269e2a2_2._state else local_t2p_l2011_a12269e2a2_2.get()
        local_t2p_l2012_bae27620fb_3 = local_t2p_l2012_bae27620fb_3._value if not local_t2p_l2012_bae27620fb_3._state else local_t2p_l2012_bae27620fb_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_76b2703e35, unit_a28d0c353178, unit_a3f5c78ce292, unit_ce1b27041777, unit_dcd72f028c34
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_76b2703e35:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_76b2703e35 = True
    try:
        value_5 = local_t2p_l2012_bae27620fb_3
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_5, True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        if value_7:
            value_8 = local_t2p_l2012_bae27620fb_3
            value_9 = local_t2p_l2009_f670b30780_0
            value_10 = _Cell(value_9)
            value_11 = local_t2p_l2010_212b194a15_1
            value_12 = _Cell(value_11)
            value_13 = local_t2p_l2011_a12269e2a2_2
            value_14 = _Cell(value_13)
            def value_15(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_103_3cd9336386(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_16 = capture0._value if not capture0._state else capture0.get()
                    value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                    value_18 = _Cell(value_17)
                    value_19 = capture1._value if not capture1._state else capture1.get()
                    value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                    value_21 = _Cell(value_20)
                    value_22 = capture2._value if not capture2._state else capture2.get()
                    value_23 = _Cell(value_22)
                    return value_15(value_18, value_21, value_23)
                return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_103_3cd9336386, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_103_3cd9336386), (state, capture0, capture1, capture2,))
            value_24 = value_15(value_10, value_12, value_14)
            value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_8, value_24, True)
        else:
            value_26 = local_t2p_l2012_bae27620fb_3
            value_27 = local_t2p_l2009_f670b30780_0
            value_28 = _Cell(value_27)
            value_29 = local_t2p_l2010_212b194a15_1
            value_30 = _Cell(value_29)
            value_31 = local_t2p_l2011_a12269e2a2_2
            value_32 = _Cell(value_31)
            def value_33(capture0, capture1, capture2):
                def invoke(argument3):
                    return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_103_9c3ee4b6d4(state, capture0, capture1, capture2, _Cell(argument3))
                def clone():
                    value_34 = capture0._value if not capture0._state else capture0.get()
                    value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                    value_36 = _Cell(value_35)
                    value_37 = capture1._value if not capture1._state else capture1.get()
                    value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                    value_39 = _Cell(value_38)
                    value_40 = capture2._value if not capture2._state else capture2.get()
                    value_41 = _Cell(value_40)
                    return value_33(value_36, value_39, value_41)
                return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_103_9c3ee4b6d4, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_103_9c3ee4b6d4), (state, capture0, capture1, capture2,))
            value_42 = value_33(value_28, value_30, value_32)
            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_42, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_4d9acab961 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_103_4d9acab961(state, local_t2p_l2070_dfad6d69bb_0, local_t2p_l2071_b6da5a1728_1, local_t2p_l2072_1a51a01082_2, local_t2p_l2073_d9ae32f1cd_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_103_4d9acab961"
    if not _by_value:
        local_t2p_l2070_dfad6d69bb_0 = local_t2p_l2070_dfad6d69bb_0._value if not local_t2p_l2070_dfad6d69bb_0._state else local_t2p_l2070_dfad6d69bb_0.get()
        local_t2p_l2071_b6da5a1728_1 = local_t2p_l2071_b6da5a1728_1._value if not local_t2p_l2071_b6da5a1728_1._state else local_t2p_l2071_b6da5a1728_1.get()
        local_t2p_l2072_1a51a01082_2 = local_t2p_l2072_1a51a01082_2._value if not local_t2p_l2072_1a51a01082_2._state else local_t2p_l2072_1a51a01082_2.get()
        local_t2p_l2073_d9ae32f1cd_3 = local_t2p_l2073_d9ae32f1cd_3._value if not local_t2p_l2073_d9ae32f1cd_3._state else local_t2p_l2073_d9ae32f1cd_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_4d9acab961, unit_60fbd6d9aa40, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_4d9acab961:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_103_4d9acab961 = True
    try:
        value_5 = local_t2p_l2073_d9ae32f1cd_3
        value_6 = local_t2p_l2070_dfad6d69bb_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l2071_b6da5a1728_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l2072_1a51a01082_2
        value_11 = _Cell(value_10)
        def value_12(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_103_ba553cbd78(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _storage._copy_e18b50ad06c684(value_13, True)
                value_15 = _Cell(value_14)
                value_16 = capture1._value if not capture1._state else capture1.get()
                value_17 = _storage._copy_e18b50ad06c684(value_16, True)
                value_18 = _Cell(value_17)
                value_19 = capture2._value if not capture2._state else capture2.get()
                value_20 = _Cell(value_19)
                return value_12(value_15, value_18, value_20)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_103_ba553cbd78, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_103_ba553cbd78), (state, capture0, capture1, capture2,))
        value_21 = value_12(value_7, value_9, value_11)
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_21, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d = False
def fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d, unit_adc6ddd27694
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d:
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_f622ef1a1d = True
    _leaf_result = None
    value_1 = state.global_vendor_cordis_src_fiber_ts_ValidationErr_64ec992c04
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result
