# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c07ddd0e55 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c07ddd0e55(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c07ddd0e55"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
        local_t2p_l5_b0cb50bf84_4 = local_t2p_l5_b0cb50bf84_4._value if not local_t2p_l5_b0cb50bf84_4._state else local_t2p_l5_b0cb50bf84_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c07ddd0e55, unit_014911dcc996, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c07ddd0e55:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c07ddd0e55 = True
    try:
        value_6 = state.global____npm_cache_packages_77ff974cddf37ce0f2_c16c6dda3f
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "NODE_ENV", True)
        value_8 = "production"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_7, value_9, True)
        value_11 = not (value_10)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "e", False, True)
            local_t2p_l6_67104717c4_15 = value_15
            value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "msg", False, True)
            local_t2p_l7_cf2c831fd4_17 = value_17
            value_19 = local_t2p_l6_67104717c4_15
            value_20 = state.global____npm_cache_packages_77ff974cddf37ce0f2_a478fc89a0
            value_20 = value_20._value if not value_20._state else value_20.get()
            value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_20, "errors", True)
            value_22 = local_t2p_l4_683efe3e44_3
            value_23 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_21, value_22, True)
            value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_23, True)
            value_25 = local_t2p_l7_cf2c831fd4_17
            value_26 = local_t2p_l6_67104717c4_15
            value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
            value_28 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_27, True)
            value_29 = value_28
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
            value_31 = "function"
            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
            value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_30, value_32, True)
            value_34 = value_33
            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
            value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
            if value_36:
                value_38 = local_t2p_l6_67104717c4_15
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38, True)
                local_t2p_l8_73d7c64049_39 = value_39
                value_41 = local_t2p_l8_73d7c64049_39
                value_42 = "apply"
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_41, value_43, True)
                local_t2p_l9_48b1474cb7_44 = value_44
                value_46 = local_t2p_l8_73d7c64049_39
                value_47 = local_t2p_l9_48b1474cb7_44
                value_48 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_46, value_47, True)
                local_t2p_l10_bfb1783f2d_48 = value_48
                value_50 = local_t2p_l10_bfb1783f2d_48
                value_51 = local_t2p_l8_73d7c64049_39
                value_52 = local_t2p_l9_48b1474cb7_44
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                value_54 = _Cell(value_53)
                value_55 = local_t2p_l5_b0cb50bf84_4
                value_56 = _Cell(value_55)
                value_57 = _Vector([value_54, value_56], 2)
                local_t2p_l11_3de17e38ad_57 = _Cell(value_57)
                value_59 = local_t2p_l11_3de17e38ad_57
                value_60 = value_59
                value_61 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_50, value_51, value_52, value_60, True)
                value_62 = value_61
                value_37 = value_62
            else:
                value_63 = local_t2p_l6_67104717c4_15
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63, True)
                value_37 = value_64
            value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_37, True)
            value_66 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
            value_67 = "[Immer] "
            value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
            value_69 = local_t2p_l7_cf2c831fd4_17
            value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69, True)
            value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_70, True)
            value_72 = ""
            value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
            value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_71, value_73, True)
            value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_68, value_74, True)
            value_76 = _Cell(value_75)
            value_77 = _Vector([value_76], 1)
            local_t2p_l12_ce5cecb714_77 = _Cell(value_77)
            value_79 = local_t2p_l12_ce5cecb714_77
            value_80 = value_79
            value_81 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_66, value_80, True)
            raise _Thrown("_exception_e18b50ad06c684", value_81, True)
        else:
            pass
        value_82 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Error", True, True)
        value_83 = "[Immer] minified error nr: "
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
        value_85 = local_t2p_l4_683efe3e44_3
        value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_85, True)
        value_87 = ". Full error at: https://bit.ly/3cXEKWf"
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
        value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_86, value_88, True)
        value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_84, value_89, True)
        value_91 = _Cell(value_90)
        value_92 = _Vector([value_91], 1)
        local_t2p_l13_7c5e0b83ce_92 = _Cell(value_92)
        value_94 = local_t2p_l13_7c5e0b83ce_92
        value_95 = value_94
        value_96 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_82, value_95, True)
        raise _Thrown("_exception_e18b50ad06c684", value_96, True)
        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_97)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_023a1d7aba = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_023a1d7aba(state, local_t2p_l282_eccd916f33_0, local_t2p_l283_a60f7df81f_1, local_t2p_l284_dfa7d30a39_2, local_t2p_l285_2425caa580_3, local_t2p_l286_8dc26dbca8_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_023a1d7aba"
    if not _by_value:
        local_t2p_l285_2425caa580_3 = local_t2p_l285_2425caa580_3._value if not local_t2p_l285_2425caa580_3._state else local_t2p_l285_2425caa580_3.get()
        local_t2p_l286_8dc26dbca8_4 = local_t2p_l286_8dc26dbca8_4._value if not local_t2p_l286_8dc26dbca8_4._state else local_t2p_l286_8dc26dbca8_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_023a1d7aba, unit_014911dcc996, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_023a1d7aba:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_023a1d7aba = True
    try:
        value_6 = state.global____npm_cache_packages_77ff974cddf37ce0f2_0ceb060b8a
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "plugins", True)
        value_8 = local_t2p_l285_2425caa580_3
        value_9 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_7, value_8, True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_9, True)
        value_11 = not (value_10)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_15 = state.global____npm_cache_packages_77ff974cddf37ce0f2_0ceb060b8a
            value_15 = value_15._value if not value_15._state else value_15.get()
            value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_15, "plugins", True)
            local_t2p_l287_01dde00aec_16 = value_16
            value_18 = local_t2p_l285_2425caa580_3
            local_t2p_l288_8122bdc4d3_18 = value_18
            value_20 = local_t2p_l286_8dc26dbca8_4
            local_t2p_l289_4cb4af9464_20 = value_20
            value_22 = local_t2p_l287_01dde00aec_16
            value_23 = local_t2p_l288_8122bdc4d3_18
            value_24 = local_t2p_l289_4cb4af9464_20
            value_25 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_22, value_23, value_24, True, True)
            value_26 = local_t2p_l289_4cb4af9464_20
            value_27 = value_26
            value_28 = value_27
        else:
            pass
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_29
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4085f5bf3d = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_4085f5bf3d(state, local_t2p_l334_b526001ead_0, local_t2p_l335_a902c26e78_1, local_t2p_l336_38fbb941ca_2, local_t2p_l337_e2a8cb9c5b_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_4085f5bf3d"
    if not _by_value:
        local_t2p_l337_e2a8cb9c5b_3 = local_t2p_l337_e2a8cb9c5b_3._value if not local_t2p_l337_e2a8cb9c5b_3._state else local_t2p_l337_e2a8cb9c5b_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4085f5bf3d, unit_014911dcc996, unit_27d69b177c91, unit_73e301235121, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4085f5bf3d:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_d as unit_27d69b177c91
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4085f5bf3d = True
    try:
        def value_5():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_17354b0594(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_5()
            return _Function(unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_17354b0594, invoke, clone, state._function_code(unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_17354b0594), (state, ))
        value_6 = value_5()
        value_7 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6996", "createScope", 2.0, "", True, True, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = state.global____npm_cache_packages_77ff974cddf37ce0f2_025b7389d6
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_9, "currentScope", True)
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l337_e2a8cb9c5b_3
        value_13 = _Cell(value_12)
        value_14 = _Vector([value_11, value_13], 2)
        local_t2p_l338_73e917c1d2_14 = _Cell(value_14)
        value_16 = local_t2p_l338_73e917c1d2_14
        value_17 = value_16
        value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_17, "createScope", True, True)
        local_t2p_l339_697156627f_18 = value_18
        value_20 = state.global____npm_cache_packages_77ff974cddf37ce0f2_025b7389d6
        value_20 = value_20._value if not value_20._state else value_20.get()
        value_21 = local_t2p_l339_697156627f_18
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090(state, value_20, value_21, False, True)
        value_23 = local_t2p_l339_697156627f_18
        value_24 = value_23
        value_25 = value_24
        return value_25
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_26
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f8a5f3f332 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_f8a5f3f332(state, local_t2p_l340_8671252379_0, local_t2p_l341_e05c5baa67_1, local_t2p_l342_b343c6b969_2, local_t2p_l343_a5205c3b57_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f8a5f3f332"
    if not _by_value:
        local_t2p_l343_a5205c3b57_3 = local_t2p_l343_a5205c3b57_3._value if not local_t2p_l343_a5205c3b57_3._state else local_t2p_l343_a5205c3b57_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f8a5f3f332, unit_014911dcc996, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f8a5f3f332:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f8a5f3f332 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l344_14dfc5db96_5 = value_5
        value_7 = local_t2p_l344_14dfc5db96_5
        value_8 = local_t2p_l343_a5205c3b57_3
        value_9 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_9, "DRAFT_STATE", True)
        value_11 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_8, value_10, True)
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_11, True)
        value_13 = local_t2p_l344_14dfc5db96_5
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13, True)
        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "type_", True)
        value_16 = 0.0
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
        value_18 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_15, value_17, True)
        value_19 = value_18
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
        local_t2p_l345_3f7dd99a61_20 = value_20
        value_22 = local_t2p_l345_3f7dd99a61_20
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_22, True)
        if value_23:
            value_25 = local_t2p_l345_3f7dd99a61_20
            value_24 = value_25
        else:
            value_26 = local_t2p_l344_14dfc5db96_5
            value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_26, True)
            value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "type_", True)
            value_29 = 1.0
            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_29,))
            value_31 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_28, value_30, True)
            value_32 = value_31
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
            value_24 = value_33
        value_34 = value_24
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
        if value_35:
            value_36 = local_t2p_l344_14dfc5db96_5
            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36, True)
            local_t2p_l346_6915abd1f2_37 = value_37
            value_39 = local_t2p_l346_6915abd1f2_37
            value_40 = "revoke_"
            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
            value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_39, value_41, True)
            local_t2p_l347_8684e3be51_42 = value_42
            value_44 = local_t2p_l346_6915abd1f2_37
            value_45 = local_t2p_l347_8684e3be51_42
            value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_44, value_45, True)
            local_t2p_l348_5ae7dcd2e8_46 = value_46
            value_48 = local_t2p_l348_5ae7dcd2e8_46
            value_49 = local_t2p_l346_6915abd1f2_37
            value_50 = local_t2p_l347_8684e3be51_42
            value_51 = _Vector([], 0)
            local_t2p_l349_5e2d6d5316_51 = _Cell(value_51)
            value_53 = local_t2p_l349_5e2d6d5316_51
            value_54 = value_53
            value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_48, value_49, value_50, value_54, True)
            value_56 = value_55
        else:
            value_57 = local_t2p_l344_14dfc5db96_5
            value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57, True)
            local_t2p_l350_8dda48208b_58 = value_58
            value_60 = "revoked_"
            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
            local_t2p_l351_b2d5fd1391_61 = value_61
            value_63 = True
            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_63,))
            local_t2p_l352_a99d0414e6_64 = value_64
            value_66 = local_t2p_l350_8dda48208b_58
            value_67 = local_t2p_l351_b2d5fd1391_61
            value_68 = local_t2p_l352_a99d0414e6_64
            value_69 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_66, value_67, value_68, True, True)
            value_70 = local_t2p_l352_a99d0414e6_64
            value_71 = value_70
            value_72 = value_71
        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_73
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1f96f9006d = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_1f96f9006d(state, local_t2p_l353_e7ab0aad91_0, local_t2p_l354_3cc7795cc5_1, local_t2p_l355_f589554cb5_2, local_t2p_l356_bd67c8ae33_3, local_t2p_l357_942e417ea2_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_1f96f9006d"
    if not _by_value:
        local_t2p_l357_942e417ea2_4 = local_t2p_l357_942e417ea2_4._value if not local_t2p_l357_942e417ea2_4._state else local_t2p_l357_942e417ea2_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1f96f9006d, unit_014911dcc996, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c3722fe670d9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f240a93cc29d, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1f96f9006d:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_1f96f9006d = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "baseDraft", False, True)
        local_t2p_l358_0a0b7adb78_6 = value_6
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "isReplaced", False, True)
        local_t2p_l359_4d42653e51_8 = value_8
        value_10 = local_t2p_l357_942e417ea2_4
        local_t2p_l360_0fb3d2e78f_10 = value_10
        value_12 = "unfinalizedDrafts_"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        local_t2p_l361_5f6d7b4964_13 = value_13
        value_15 = local_t2p_l357_942e417ea2_4
        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_15, "drafts_", True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "length", True)
        local_t2p_l362_879b73cb89_17 = value_17
        value_19 = local_t2p_l360_0fb3d2e78f_10
        value_20 = local_t2p_l361_5f6d7b4964_13
        value_21 = local_t2p_l362_879b73cb89_17
        value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_19, value_20, value_21, True, True)
        value_23 = local_t2p_l362_879b73cb89_17
        value_24 = value_23
        value_25 = value_24
        value_26 = local_t2p_l358_0a0b7adb78_6
        value_27 = local_t2p_l357_942e417ea2_4
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "drafts_", True)
        value_29 = 0.0
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_29,))
        value_31 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_28, value_30, True)
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_31, True)
        value_33 = local_t2p_l359_4d42653e51_8
        value_34 = local_t2p_l356_bd67c8ae33_3._value if not local_t2p_l356_bd67c8ae33_3._state else local_t2p_l356_bd67c8ae33_3.get()
        value_35 = 0.0
        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_35,))
        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_38 = value_37
        value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_34, value_38, True)
        value_40 = not (value_39)
        value_41 = value_40
        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_41,))
        local_t2p_l363_609a962c3d_42 = value_42
        value_44 = local_t2p_l363_609a962c3d_42
        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_44, True)
        if value_45:
            value_47 = local_t2p_l356_bd67c8ae33_3._value if not local_t2p_l356_bd67c8ae33_3._state else local_t2p_l356_bd67c8ae33_3.get()
            value_48 = local_t2p_l358_0a0b7adb78_6
            value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
            value_50 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_47, value_49, True)
            value_51 = not (value_50)
            value_52 = value_51
            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_52,))
            value_46 = value_53
        else:
            value_54 = local_t2p_l363_609a962c3d_42
            value_46 = value_54
        value_55 = value_46
        value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_55, True)
        value_57 = local_t2p_l359_4d42653e51_8
        value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57, True)
        value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_58, True)
        if value_59:
            value_60 = local_t2p_l358_0a0b7adb78_6
            value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60, True)
            value_62 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
            value_62 = value_62._value if not value_62._state else value_62.get()
            value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_62, "DRAFT_STATE", True)
            value_64 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_61, value_63, True)
            value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_64, "modified_", True)
            value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_65, True)
            if value_66:
                def value_67():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_67()
                    return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42), (state, ))
                value_68 = value_67()
                value_69 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:7504", "revokeScope", 1.0, "", True, True, value_68, True)
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_71 = local_t2p_l357_942e417ea2_4
                value_72 = _Cell(value_71)
                value_73 = _Vector([value_72], 1)
                local_t2p_l364_986e6144f4_73 = _Cell(value_73)
                value_75 = local_t2p_l364_986e6144f4_73
                value_76 = value_75
                value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_69, value_70, value_76, "revokeScope", True, True)
                def value_78():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_78()
                    return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
                value_79 = value_78()
                value_80 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900", "die", 1.0, "", True, True, value_79, True)
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_82 = 4.0
                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_82,))
                value_84 = _Cell(value_83)
                value_85 = _Vector([value_84], 1)
                local_t2p_l365_dc11485d25_85 = _Cell(value_85)
                value_87 = local_t2p_l365_dc11485d25_85
                value_88 = value_87
                value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_80, value_81, value_88, "die", True, True)
            else:
                pass
            def value_90():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_90()
                return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd), (state, ))
            value_91 = value_90()
            value_92 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2362", "isDraftable", 1.0, "", True, True, value_91, True)
            value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_94 = local_t2p_l356_bd67c8ae33_3._value if not local_t2p_l356_bd67c8ae33_3._state else local_t2p_l356_bd67c8ae33_3.get()
            value_95 = _Cell(value_94)
            value_96 = _Vector([value_95], 1)
            local_t2p_l366_a68c10f84e_96 = _Cell(value_96)
            value_98 = local_t2p_l366_a68c10f84e_96
            value_99 = value_98
            value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_92, value_93, value_99, "isDraftable", True, True)
            value_101 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_100, True)
            if value_101:
                def value_102():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_102()
                    return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7), (state, ))
                value_103 = value_102()
                value_104 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:8901", "finalize", 3.0, "", True, True, value_103, True)
                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_106 = local_t2p_l357_942e417ea2_4
                value_107 = _Cell(value_106)
                value_108 = local_t2p_l356_bd67c8ae33_3._value if not local_t2p_l356_bd67c8ae33_3._state else local_t2p_l356_bd67c8ae33_3.get()
                value_109 = _Cell(value_108)
                value_110 = _Vector([value_107, value_109], 2)
                local_t2p_l367_14d9630820_110 = _Cell(value_110)
                value_112 = local_t2p_l367_14d9630820_110
                value_113 = value_112
                value_114 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_104, value_105, value_113, "finalize", True, True)
                local_t2p_l368_362cc58a57_114 = value_114
                value_116 = local_t2p_l368_362cc58a57_114
                local_t2p_l356_bd67c8ae33_3._value = value_116
                local_t2p_l356_bd67c8ae33_3._state = 0
                value_117 = local_t2p_l368_362cc58a57_114
                value_118 = value_117
                value_119 = value_118
                value_120 = local_t2p_l357_942e417ea2_4
                value_121 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_120, "parent_", True)
                value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_121, True)
                value_123 = not (value_122)
                value_124 = value_123
                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_124,))
                value_126 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_125, True)
                if value_126:
                    def value_127():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_127()
                        return _Function(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0, invoke, clone, state._function_code(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_225fdbf2c0), (state, ))
                    value_128 = value_127()
                    value_129 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:11668", "maybeFreeze", 2.0, "", True, True, value_128, True)
                    value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_131 = local_t2p_l357_942e417ea2_4
                    value_132 = _Cell(value_131)
                    value_133 = local_t2p_l356_bd67c8ae33_3._value if not local_t2p_l356_bd67c8ae33_3._state else local_t2p_l356_bd67c8ae33_3.get()
                    value_134 = _Cell(value_133)
                    value_135 = _Vector([value_132, value_134], 2)
                    local_t2p_l369_94f30f14f9_135 = _Cell(value_135)
                    value_137 = local_t2p_l369_94f30f14f9_135
                    value_138 = value_137
                    value_139 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_129, value_130, value_138, "maybeFreeze", True, True)
                else:
                    pass
            else:
                pass
            value_140 = local_t2p_l357_942e417ea2_4
            value_141 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_140, "patches_", True)
            value_142 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_141, True)
            if value_142:
                def value_143():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_143()
                    return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_7ddfaa69e8), (state, ))
                value_144 = value_143()
                value_145 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6651", "getPlugin", 1.0, "", True, True, value_144, True)
                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                value_147 = "Patches"
                value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_147,))
                value_149 = _Cell(value_148)
                value_150 = _Vector([value_149], 1)
                local_t2p_l370_2b87c65c33_150 = _Cell(value_150)
                value_152 = local_t2p_l370_2b87c65c33_150
                value_153 = value_152
                value_154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_145, value_146, value_153, "getPlugin", True, True)
                local_t2p_l371_6ecd3c440e_154 = value_154
                value_156 = local_t2p_l371_6ecd3c440e_154
                value_157 = "generateReplacementPatches_"
                value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
                value_159 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_156, value_158, True)
                local_t2p_l372_e9c71ca793_159 = value_159
                value_161 = local_t2p_l371_6ecd3c440e_154
                value_162 = local_t2p_l372_e9c71ca793_159
                value_163 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_161, value_162, True)
                local_t2p_l373_fd1ef3ff75_163 = value_163
                value_165 = local_t2p_l373_fd1ef3ff75_163
                value_166 = local_t2p_l371_6ecd3c440e_154
                value_167 = local_t2p_l372_e9c71ca793_159
                value_168 = local_t2p_l358_0a0b7adb78_6
                value_169 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_168, True)
                value_170 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
                value_170 = value_170._value if not value_170._state else value_170.get()
                value_171 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_170, "DRAFT_STATE", True)
                value_172 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_169, value_171, True)
                value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_172, "base_", True)
                value_174 = _Cell(value_173)
                value_175 = local_t2p_l356_bd67c8ae33_3._value if not local_t2p_l356_bd67c8ae33_3._state else local_t2p_l356_bd67c8ae33_3.get()
                value_176 = _Cell(value_175)
                value_177 = local_t2p_l357_942e417ea2_4
                value_178 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_177, "patches_", True)
                value_179 = _Cell(value_178)
                value_180 = local_t2p_l357_942e417ea2_4
                value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_180, "inversePatches_", True)
                value_182 = _Cell(value_181)
                value_183 = _Vector([value_174, value_176, value_179, value_182], 4)
                local_t2p_l374_9ec5c4477e_183 = _Cell(value_183)
                value_185 = local_t2p_l374_9ec5c4477e_183
                value_186 = value_185
                value_187 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_165, value_166, value_167, value_186, True)
                value_188 = value_187
            else:
                pass
        else:
            def value_189():
                def invoke(argument0, argument1, argument2, argument3):
                    return fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_189()
                return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7), (state, ))
            value_190 = value_189()
            value_191 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:8901", "finalize", 3.0, "", True, True, value_190, True)
            value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_193 = local_t2p_l357_942e417ea2_4
            value_194 = _Cell(value_193)
            value_195 = local_t2p_l358_0a0b7adb78_6
            value_196 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_195, True)
            value_197 = _Cell(value_196)
            value_198 = _Vector([], 0)
            local_t2p_l375_d66d67585e_198 = _Cell(value_198)
            value_200 = local_t2p_l375_d66d67585e_198
            value_201 = value_200
            value_202 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_201, True)
            value_203 = _Cell(value_202)
            value_204 = _Vector([value_194, value_197, value_203], 3)
            local_t2p_l376_fb16f85676_204 = _Cell(value_204)
            value_206 = local_t2p_l376_fb16f85676_204
            value_207 = value_206
            value_208 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_191, value_192, value_207, "finalize", True, True)
            local_t2p_l377_3c3776ac74_208 = value_208
            value_210 = local_t2p_l377_3c3776ac74_208
            local_t2p_l356_bd67c8ae33_3._value = value_210
            local_t2p_l356_bd67c8ae33_3._state = 0
            value_211 = local_t2p_l377_3c3776ac74_208
            value_212 = value_211
            value_213 = value_212
        def value_214():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_214()
            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_f7f8252e42), (state, ))
        value_215 = value_214()
        value_216 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:7504", "revokeScope", 1.0, "", True, True, value_215, True)
        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_218 = local_t2p_l357_942e417ea2_4
        value_219 = _Cell(value_218)
        value_220 = _Vector([value_219], 1)
        local_t2p_l378_4cbf8bf8ea_220 = _Cell(value_220)
        value_222 = local_t2p_l378_4cbf8bf8ea_220
        value_223 = value_222
        value_224 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_216, value_217, value_223, "revokeScope", True, True)
        value_225 = local_t2p_l357_942e417ea2_4
        value_226 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_225, "patches_", True)
        value_227 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_226, True)
        if value_227:
            value_228 = local_t2p_l357_942e417ea2_4
            local_t2p_l379_bc5cb47596_228 = value_228
            value_230 = local_t2p_l379_bc5cb47596_228
            value_231 = "patchListener_"
            value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_231,))
            value_233 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_230, value_232, True)
            local_t2p_l380_2a14d53fa9_233 = value_233
            value_235 = local_t2p_l379_bc5cb47596_228
            value_236 = local_t2p_l380_2a14d53fa9_233
            value_237 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_235, value_236, True)
            local_t2p_l381_1f63369ed3_237 = value_237
            value_239 = local_t2p_l381_1f63369ed3_237
            value_240 = local_t2p_l379_bc5cb47596_228
            value_241 = local_t2p_l380_2a14d53fa9_233
            value_242 = local_t2p_l357_942e417ea2_4
            value_243 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_242, "patches_", True)
            value_244 = _Cell(value_243)
            value_245 = local_t2p_l357_942e417ea2_4
            value_246 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_245, "inversePatches_", True)
            value_247 = _Cell(value_246)
            value_248 = _Vector([value_244, value_247], 2)
            local_t2p_l382_eec980ca0d_248 = _Cell(value_248)
            value_250 = local_t2p_l382_eec980ca0d_248
            value_251 = value_250
            value_252 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_239, value_240, value_241, value_251, True)
            value_253 = value_252
        else:
            pass
        value_254 = local_t2p_l356_bd67c8ae33_3._value if not local_t2p_l356_bd67c8ae33_3._state else local_t2p_l356_bd67c8ae33_3.get()
        value_255 = state.global____npm_cache_packages_77ff974cddf37ce0f2_afd67f157c
        value_255 = value_255._value if not value_255._state else value_255.get()
        value_256 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_255, "NOTHING", True)
        value_257 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_254, value_256, True)
        value_258 = not (value_257)
        value_259 = value_258
        value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_259,))
        value_261 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_260, True)
        if value_261:
            value_263 = local_t2p_l356_bd67c8ae33_3._value if not local_t2p_l356_bd67c8ae33_3._state else local_t2p_l356_bd67c8ae33_3.get()
            value_262 = value_263
        else:
            value_264 = 0.0
            value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_264,))
            value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_267 = value_266
            value_262 = value_267
        return value_262
        value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_268
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_fc6ba1493b = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_fc6ba1493b(state, local_t2p_l737_ae3796d40f_0, local_t2p_l738_fd51c84d26_1, local_t2p_l739_4aee615c49_2, local_t2p_l740_230f100a43_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_fc6ba1493b"
    if not _by_value:
        local_t2p_l737_ae3796d40f_0 = local_t2p_l737_ae3796d40f_0._value if not local_t2p_l737_ae3796d40f_0._state else local_t2p_l737_ae3796d40f_0.get()
        local_t2p_l738_fd51c84d26_1 = local_t2p_l738_fd51c84d26_1._value if not local_t2p_l738_fd51c84d26_1._state else local_t2p_l738_fd51c84d26_1.get()
        local_t2p_l739_4aee615c49_2 = local_t2p_l739_4aee615c49_2._value if not local_t2p_l739_4aee615c49_2._state else local_t2p_l739_4aee615c49_2.get()
        local_t2p_l740_230f100a43_3 = local_t2p_l740_230f100a43_3._value if not local_t2p_l740_230f100a43_3._state else local_t2p_l740_230f100a43_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_fc6ba1493b, unit_51fda80c043a, unit_de913ad79b15
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_fc6ba1493b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_fc6ba1493b = True
    try:
        value_5 = local_t2p_l740_230f100a43_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l737_ae3796d40f_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l738_fd51c84d26_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l739_4aee615c49_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l740_230f100a43_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_e5c8705fae(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f08eda5522 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_f08eda5522(state, local_t2p_l768_78a200b398_0, local_t2p_l769_9461ad846f_1, local_t2p_l770_844ab64cac_2, local_t2p_l771_ef86241590_3, local_t2p_l772_01e028b4d2_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f08eda5522"
    if not _by_value:
        local_t2p_l772_01e028b4d2_4 = local_t2p_l772_01e028b4d2_4._value if not local_t2p_l772_01e028b4d2_4._state else local_t2p_l772_01e028b4d2_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f08eda5522, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f08eda5522:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f08eda5522 = True
    try:
        value_6 = "'original' expects a draft, got: "
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = local_t2p_l772_01e028b4d2_4
        value_9 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_8, True)
        value_10 = ""
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_9, value_11, True)
        value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_7, value_12, True)
        return value_13
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f1ac4cd0b4 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_f1ac4cd0b4(state, local_t2p_l808_fcfd6368a8_0, local_t2p_l809_89e6ac0d34_1, local_t2p_l810_81e3dd0f30_2, local_t2p_l811_dbc73851c1_3, local_t2p_l812_8be75d12a9_4, local_t2p_l813_c80be2be52_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_f1ac4cd0b4"
    if not _by_value:
        local_t2p_l808_fcfd6368a8_0 = local_t2p_l808_fcfd6368a8_0._value if not local_t2p_l808_fcfd6368a8_0._state else local_t2p_l808_fcfd6368a8_0.get()
        local_t2p_l809_89e6ac0d34_1 = local_t2p_l809_89e6ac0d34_1._value if not local_t2p_l809_89e6ac0d34_1._state else local_t2p_l809_89e6ac0d34_1.get()
        local_t2p_l810_81e3dd0f30_2 = local_t2p_l810_81e3dd0f30_2._value if not local_t2p_l810_81e3dd0f30_2._state else local_t2p_l810_81e3dd0f30_2.get()
        local_t2p_l811_dbc73851c1_3 = local_t2p_l811_dbc73851c1_3._value if not local_t2p_l811_dbc73851c1_3._state else local_t2p_l811_dbc73851c1_3.get()
        local_t2p_l813_c80be2be52_5 = local_t2p_l813_c80be2be52_5._value if not local_t2p_l813_c80be2be52_5._state else local_t2p_l813_c80be2be52_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f1ac4cd0b4, unit_27d69b177c91, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f1ac4cd0b4:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_d as unit_27d69b177c91
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_f1ac4cd0b4 = True
    try:
        value_7 = local_t2p_l808_fcfd6368a8_0
        value_8 = local_t2p_l809_89e6ac0d34_1
        value_9 = local_t2p_l813_c80be2be52_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l810_81e3dd0f30_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l811_dbc73851c1_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l813_c80be2be52_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_27d69b177c91.fn____npm_cache_packages_77ff974cddf37ce0f2_e13e12332e(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a4898b36a9 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a4898b36a9(state, local_t2p_l814_96e50a172b_0, local_t2p_l815_2b5c5f8886_1, local_t2p_l816_7a38bb7514_2, local_t2p_l817_3c945fe32a_3, local_t2p_l818_9c61db4393_4, local_t2p_l819_ac1b72ef0e_5, local_t2p_l820_155c17c366_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a4898b36a9"
    if not _by_value:
        local_t2p_l814_96e50a172b_0 = local_t2p_l814_96e50a172b_0._value if not local_t2p_l814_96e50a172b_0._state else local_t2p_l814_96e50a172b_0.get()
        local_t2p_l815_2b5c5f8886_1 = local_t2p_l815_2b5c5f8886_1._value if not local_t2p_l815_2b5c5f8886_1._state else local_t2p_l815_2b5c5f8886_1.get()
        local_t2p_l819_ac1b72ef0e_5 = local_t2p_l819_ac1b72ef0e_5._value if not local_t2p_l819_ac1b72ef0e_5._state else local_t2p_l819_ac1b72ef0e_5.get()
        local_t2p_l820_155c17c366_6 = local_t2p_l820_155c17c366_6._value if not local_t2p_l820_155c17c366_6._state else local_t2p_l820_155c17c366_6.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a4898b36a9, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a4898b36a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a4898b36a9 = True
    try:
        value_8 = local_t2p_l815_2b5c5f8886_1
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l820_155c17c366_6
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l819_ac1b72ef0e_5
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l814_96e50a172b_0
        value_15 = _Cell(value_14)
        value_16 = _Vector([value_11, value_13, value_15], 3)
        local_t2p_l821_1fd1a58e33_16 = _Cell(value_16)
        value_18 = local_t2p_l821_1fd1a58e33_16
        value_19 = value_18
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_19, "iter", True, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7(state, local_t2p_l873_0f0d041dcc_0, local_t2p_l874_6b05b47c9c_1, local_t2p_l875_a1e9e482e6_2, local_t2p_l876_47a0f54ff9_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7"
    if not _by_value:
        local_t2p_l873_0f0d041dcc_0 = local_t2p_l873_0f0d041dcc_0._value if not local_t2p_l873_0f0d041dcc_0._state else local_t2p_l873_0f0d041dcc_0.get()
        local_t2p_l874_6b05b47c9c_1 = local_t2p_l874_6b05b47c9c_1._value if not local_t2p_l874_6b05b47c9c_1._state else local_t2p_l874_6b05b47c9c_1.get()
        local_t2p_l876_47a0f54ff9_3 = local_t2p_l876_47a0f54ff9_3._value if not local_t2p_l876_47a0f54ff9_3._state else local_t2p_l876_47a0f54ff9_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7, unit_51fda80c043a, unit_de913ad79b15
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d1e7af75b7 = True
    try:
        value_5 = local_t2p_l874_6b05b47c9c_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l876_47a0f54ff9_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l873_0f0d041dcc_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l876_47a0f54ff9_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l876_47a0f54ff9_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l876_47a0f54ff9_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_bc6557cca7(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_07836abeb6 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_07836abeb6(state, local_t2p_l885_4a798794b6_0, local_t2p_l886_1e2d09f06c_1, local_t2p_l887_cde8f3ad78_2, local_t2p_l888_2e85d73c00_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_07836abeb6"
    if not _by_value:
        local_t2p_l885_4a798794b6_0 = local_t2p_l885_4a798794b6_0._value if not local_t2p_l885_4a798794b6_0._state else local_t2p_l885_4a798794b6_0.get()
        local_t2p_l886_1e2d09f06c_1 = local_t2p_l886_1e2d09f06c_1._value if not local_t2p_l886_1e2d09f06c_1._state else local_t2p_l886_1e2d09f06c_1.get()
        local_t2p_l888_2e85d73c00_3 = local_t2p_l888_2e85d73c00_3._value if not local_t2p_l888_2e85d73c00_3._state else local_t2p_l888_2e85d73c00_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_07836abeb6, unit_51fda80c043a, unit_609a8d483fcd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_07836abeb6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_07836abeb6 = True
    try:
        value_5 = local_t2p_l886_1e2d09f06c_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l888_2e85d73c00_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l885_4a798794b6_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l888_2e85d73c00_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l888_2e85d73c00_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l888_2e85d73c00_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = local_t2p_l888_2e85d73c00_3
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 3.0, True)
        value_19 = local_t2p_l888_2e85d73c00_3
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 4.0, True)
        value_21 = local_t2p_l888_2e85d73c00_3
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 5.0, True)
        value_23 = local_t2p_l888_2e85d73c00_3
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 6.0, True)
        value_25 = unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_9eaab9c236(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_24, True)
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0a6fab05ce = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_0a6fab05ce(state, local_t2p_l1134_0760a10d62_0, local_t2p_l1135_2adecf0759_1, local_t2p_l1136_47c7ec5d96_2, local_t2p_l1137_12b0df9f81_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_0a6fab05ce"
    if not _by_value:
        local_t2p_l1134_0760a10d62_0 = local_t2p_l1134_0760a10d62_0._value if not local_t2p_l1134_0760a10d62_0._state else local_t2p_l1134_0760a10d62_0.get()
        local_t2p_l1135_2adecf0759_1 = local_t2p_l1135_2adecf0759_1._value if not local_t2p_l1135_2adecf0759_1._state else local_t2p_l1135_2adecf0759_1.get()
        local_t2p_l1136_47c7ec5d96_2 = local_t2p_l1136_47c7ec5d96_2._value if not local_t2p_l1136_47c7ec5d96_2._state else local_t2p_l1136_47c7ec5d96_2.get()
        local_t2p_l1137_12b0df9f81_3 = local_t2p_l1137_12b0df9f81_3._value if not local_t2p_l1137_12b0df9f81_3._state else local_t2p_l1137_12b0df9f81_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0a6fab05ce, unit_f240a93cc29d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0a6fab05ce:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_0a6fab05ce = True
    try:
        value_5 = local_t2p_l1137_12b0df9f81_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1134_0760a10d62_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1135_2adecf0759_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1136_47c7ec5d96_2
        value_12 = _Cell(value_11)
        value_13 = unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_433d6d218a(state, value_6, value_8, value_10, value_12)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_44ae92973f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_44ae92973f(state, local_t2p_l1169_09211bbcc4_0, local_t2p_l1170_35fe6f9258_1, local_t2p_l1171_ea6239606a_2, local_t2p_l1172_1d2f792765_3, local_t2p_l1173_1088a66643_4, local_t2p_l1174_300cd6e339_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_44ae92973f"
    if not _by_value:
        local_t2p_l1172_1d2f792765_3 = local_t2p_l1172_1d2f792765_3._value if not local_t2p_l1172_1d2f792765_3._state else local_t2p_l1172_1d2f792765_3.get()
        local_t2p_l1173_1088a66643_4 = local_t2p_l1173_1088a66643_4._value if not local_t2p_l1173_1088a66643_4._state else local_t2p_l1173_1088a66643_4.get()
        local_t2p_l1174_300cd6e339_5 = local_t2p_l1174_300cd6e339_5._value if not local_t2p_l1174_300cd6e339_5._state else local_t2p_l1174_300cd6e339_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_44ae92973f, unit_014911dcc996, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c3722fe670d9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_44ae92973f:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_44ae92973f = True
    try:
        value_7 = state.global____npm_cache_packages_77ff974cddf37ce0f2_c16c6dda3f
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_7, "NODE_ENV", True)
        value_9 = "production"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = not (value_11)
        value_13 = value_12
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
        local_t2p_l1175_28e549dce9_14 = value_14
        value_16 = local_t2p_l1175_28e549dce9_14
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_19 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "isNaN", True, True)
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_21 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "parseInt", True, True)
            value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_23 = local_t2p_l1174_300cd6e339_5
            value_24 = _Cell(value_23)
            value_25 = _Vector([value_24], 1)
            local_t2p_l1176_0132ea759c_25 = _Cell(value_25)
            value_27 = local_t2p_l1176_0132ea759c_25
            value_28 = value_27
            value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_21, value_22, value_28, "parseInt", True, True)
            value_30 = _Cell(value_29)
            value_31 = _Vector([value_30], 1)
            local_t2p_l1177_430b8f22ad_31 = _Cell(value_31)
            value_33 = local_t2p_l1177_430b8f22ad_31
            value_34 = value_33
            value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_19, value_20, value_34, "isNaN", True, True)
            value_18 = value_35
        else:
            value_36 = local_t2p_l1175_28e549dce9_14
            value_18 = value_36
        value_37 = value_18
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_37, True)
        if value_38:
            def value_39():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_39()
                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
            value_40 = value_39()
            value_41 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900", "die", 1.0, "", True, True, value_40, True)
            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_43 = 13.0
            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_43,))
            value_45 = _Cell(value_44)
            value_46 = _Vector([value_45], 1)
            local_t2p_l1178_c094519707_46 = _Cell(value_46)
            value_48 = local_t2p_l1178_c094519707_46
            value_49 = value_48
            value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_41, value_42, value_49, "die", True, True)
        else:
            pass
        value_51 = state.global____npm_cache_packages_77ff974cddf37ce0f2_8402dd4b5d
        value_51 = value_51._value if not value_51._state else value_51.get()
        value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_51, "arrayTraps", True)
        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_52, "set", True)
        local_t2p_l1179_e093c216ba_53 = value_53
        value_55 = local_t2p_l1179_e093c216ba_53
        value_56 = "call"
        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
        value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_55, value_57, True)
        local_t2p_l1180_69ee3a64e9_58 = value_58
        value_60 = local_t2p_l1179_e093c216ba_53
        value_61 = local_t2p_l1180_69ee3a64e9_58
        value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_60, value_61, True)
        local_t2p_l1181_a60fc97425_62 = value_62
        value_64 = local_t2p_l1181_a60fc97425_62
        value_65 = local_t2p_l1179_e093c216ba_53
        value_66 = local_t2p_l1180_69ee3a64e9_58
        value_67 = local_t2p_l1172_1d2f792765_3
        value_68 = _Cell(value_67)
        value_69 = local_t2p_l1173_1088a66643_4
        value_70 = _Cell(value_69)
        value_71 = local_t2p_l1174_300cd6e339_5
        value_72 = _Cell(value_71)
        value_73 = 0.0
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_73,))
        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_76 = value_75
        value_77 = _Cell(value_76)
        value_78 = _Vector([value_68, value_70, value_72, value_77], 4)
        local_t2p_l1182_251035fd7c_78 = _Cell(value_78)
        value_80 = local_t2p_l1182_251035fd7c_78
        value_81 = value_80
        value_82 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_64, value_65, value_66, value_81, True)
        value_83 = value_82
        return value_83
        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_84
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_284244ce7c = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_284244ce7c(state, local_t2p_l1214_d0c12f42cc_0, local_t2p_l1215_3a5ab4ce02_1, local_t2p_l1216_857f50a0c3_2, local_t2p_l1217_1b81d688bf_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_284244ce7c"
    if not _by_value:
        local_t2p_l1214_d0c12f42cc_0 = local_t2p_l1214_d0c12f42cc_0._value if not local_t2p_l1214_d0c12f42cc_0._state else local_t2p_l1214_d0c12f42cc_0.get()
        local_t2p_l1215_3a5ab4ce02_1 = local_t2p_l1215_3a5ab4ce02_1._value if not local_t2p_l1215_3a5ab4ce02_1._state else local_t2p_l1215_3a5ab4ce02_1.get()
        local_t2p_l1217_1b81d688bf_3 = local_t2p_l1217_1b81d688bf_3._value if not local_t2p_l1217_1b81d688bf_3._state else local_t2p_l1217_1b81d688bf_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_284244ce7c, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_284244ce7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_284244ce7c = True
    try:
        value_5 = local_t2p_l1215_3a5ab4ce02_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1217_1b81d688bf_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1214_d0c12f42cc_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1217_1b81d688bf_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = fn____npm_cache_packages_77ff974cddf37ce0f2_4085f5bf3d(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_162e9b8cd3 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_162e9b8cd3(state, local_t2p_l1245_da2743213b_0, local_t2p_l1246_5287da8115_1, local_t2p_l1247_0bd84eebd7_2, local_t2p_l1248_b638bb0326_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_162e9b8cd3"
    if not _by_value:
        local_t2p_l1247_0bd84eebd7_2 = local_t2p_l1247_0bd84eebd7_2._value if not local_t2p_l1247_0bd84eebd7_2._state else local_t2p_l1247_0bd84eebd7_2.get()
        local_t2p_l1248_b638bb0326_3 = local_t2p_l1248_b638bb0326_3._value if not local_t2p_l1248_b638bb0326_3._state else local_t2p_l1248_b638bb0326_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_162e9b8cd3, unit_014911dcc996, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c3722fe670d9, unit_d79bc5f7d0bd, unit_e3b8b841a18a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_162e9b8cd3:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_8 as unit_e3b8b841a18a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_162e9b8cd3 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "state", False, True)
        local_t2p_l1249_20ebb28f4c_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "scope", False, True)
        local_t2p_l1250_b33f2a40c3_7 = value_7
        value_9 = local_t2p_l1249_20ebb28f4c_5
        value_10 = local_t2p_l1247_0bd84eebd7_2
        local_t2p_l1251_5e5d7c8318_10 = value_10
        value_12 = local_t2p_l1251_5e5d7c8318_10
        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_12, True)
        if value_13:
            value_15 = local_t2p_l1247_0bd84eebd7_2
            value_16 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
            value_16 = value_16._value if not value_16._state else value_16.get()
            value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_16, "DRAFT_STATE", True)
            value_18 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_15, value_17, True)
            value_14 = value_18
        else:
            value_19 = local_t2p_l1251_5e5d7c8318_10
            value_14 = value_19
        value_20 = value_14
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_20, True)
        value_22 = local_t2p_l1249_20ebb28f4c_5
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_23, True)
        value_25 = not (value_24)
        value_26 = value_25
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
        local_t2p_l1252_ccf57baf2e_27 = value_27
        value_29 = local_t2p_l1252_ccf57baf2e_27
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_29, True)
        if value_30:
            value_32 = local_t2p_l1252_ccf57baf2e_27
            value_31 = value_32
        else:
            value_33 = local_t2p_l1249_20ebb28f4c_5
            value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33, True)
            value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "isManual_", True)
            value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35, True)
            value_37 = not (value_36)
            value_38 = value_37
            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_38,))
            value_31 = value_39
        value_40 = value_31
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40, True)
        if value_41:
            def value_42():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_42()
                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
            value_43 = value_42()
            value_44 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900", "die", 1.0, "", True, True, value_43, True)
            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_46 = 9.0
            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_46,))
            value_48 = _Cell(value_47)
            value_49 = _Vector([value_48], 1)
            local_t2p_l1253_e44fae6421_49 = _Cell(value_49)
            value_51 = local_t2p_l1253_e44fae6421_49
            value_52 = value_51
            value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_44, value_45, value_52, "die", True, True)
        else:
            pass
        value_54 = local_t2p_l1249_20ebb28f4c_5
        value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
        value_56 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_55, True)
        local_t2p_l1254_322aa9bc6c_56 = value_56
        value_58 = local_t2p_l1250_b33f2a40c3_7
        value_59 = local_t2p_l1254_322aa9bc6c_56
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "scope_", True)
        value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_58, value_60, True)
        def value_62():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_62()
            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_46de6878f8), (state, ))
        value_63 = value_62()
        value_64 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:7299", "usePatchesInScope", 2.0, "", True, True, value_63, True)
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_66 = local_t2p_l1250_b33f2a40c3_7
        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66, True)
        value_68 = _Cell(value_67)
        value_69 = local_t2p_l1248_b638bb0326_3
        value_70 = _Cell(value_69)
        value_71 = _Vector([value_68, value_70], 2)
        local_t2p_l1255_7c2e749da2_71 = _Cell(value_71)
        value_73 = local_t2p_l1255_7c2e749da2_71
        value_74 = value_73
        value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_64, value_65, value_74, "usePatchesInScope", True, True)
        def value_76():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_a149ced527(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_76()
            return _Function(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_a149ced527, invoke, clone, state._function_code(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_a149ced527), (state, ))
        value_77 = value_76()
        value_78 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:8030", "processResult", 2.0, "", True, True, value_77, True)
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_80 = 0.0
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_80,))
        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_83 = value_82
        value_84 = _Cell(value_83)
        value_85 = local_t2p_l1250_b33f2a40c3_7
        value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
        value_87 = _Cell(value_86)
        value_88 = _Vector([value_84, value_87], 2)
        local_t2p_l1256_db7b8302ba_88 = _Cell(value_88)
        value_90 = local_t2p_l1256_db7b8302ba_88
        value_91 = value_90
        value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_78, value_79, value_91, "processResult", True, True)
        return value_92
        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_93
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3347c7e97d = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_3347c7e97d(state, local_t2p_l2109_5d405c40ec_0, local_t2p_l2110_cc7109ba0f_1, local_t2p_l2111_6ade49251f_2, local_t2p_l2112_efb6af0976_3, local_t2p_l2113_72e716c4eb_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_3347c7e97d"
    if not _by_value:
        local_t2p_l2109_5d405c40ec_0 = local_t2p_l2109_5d405c40ec_0._value if not local_t2p_l2109_5d405c40ec_0._state else local_t2p_l2109_5d405c40ec_0.get()
        local_t2p_l2110_cc7109ba0f_1 = local_t2p_l2110_cc7109ba0f_1._value if not local_t2p_l2110_cc7109ba0f_1._state else local_t2p_l2110_cc7109ba0f_1.get()
        local_t2p_l2111_6ade49251f_2 = local_t2p_l2111_6ade49251f_2._value if not local_t2p_l2111_6ade49251f_2._state else local_t2p_l2111_6ade49251f_2.get()
        local_t2p_l2112_efb6af0976_3 = local_t2p_l2112_efb6af0976_3._value if not local_t2p_l2112_efb6af0976_3._state else local_t2p_l2112_efb6af0976_3.get()
        local_t2p_l2113_72e716c4eb_4 = local_t2p_l2113_72e716c4eb_4._value if not local_t2p_l2113_72e716c4eb_4._state else local_t2p_l2113_72e716c4eb_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3347c7e97d, unit_36bf0d881db7, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3347c7e97d:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_3347c7e97d = True
    try:
        value_6 = local_t2p_l2109_5d405c40ec_0
        value_7 = local_t2p_l2113_72e716c4eb_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2110_cc7109ba0f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2111_6ade49251f_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2112_efb6af0976_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2113_72e716c4eb_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_d9f0534759(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_48e78444ca = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_48e78444ca(state, local_t2p_l2122_6c96736bc2_0, local_t2p_l2123_8a9aa65f75_1, local_t2p_l2124_0126ad29f4_2, local_t2p_l2125_8e365ce96a_3, local_t2p_l2126_883c1cfee5_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_48e78444ca"
    if not _by_value:
        local_t2p_l2122_6c96736bc2_0 = local_t2p_l2122_6c96736bc2_0._value if not local_t2p_l2122_6c96736bc2_0._state else local_t2p_l2122_6c96736bc2_0.get()
        local_t2p_l2123_8a9aa65f75_1 = local_t2p_l2123_8a9aa65f75_1._value if not local_t2p_l2123_8a9aa65f75_1._state else local_t2p_l2123_8a9aa65f75_1.get()
        local_t2p_l2124_0126ad29f4_2 = local_t2p_l2124_0126ad29f4_2._value if not local_t2p_l2124_0126ad29f4_2._state else local_t2p_l2124_0126ad29f4_2.get()
        local_t2p_l2125_8e365ce96a_3 = local_t2p_l2125_8e365ce96a_3._value if not local_t2p_l2125_8e365ce96a_3._state else local_t2p_l2125_8e365ce96a_3.get()
        local_t2p_l2126_883c1cfee5_4 = local_t2p_l2126_883c1cfee5_4._value if not local_t2p_l2126_883c1cfee5_4._state else local_t2p_l2126_883c1cfee5_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_48e78444ca, unit_51fda80c043a, unit_92e2750ee2ae
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_48e78444ca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_b as unit_92e2750ee2ae
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_48e78444ca = True
    try:
        value_6 = local_t2p_l2122_6c96736bc2_0
        value_7 = local_t2p_l2126_883c1cfee5_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2123_8a9aa65f75_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2124_0126ad29f4_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2125_8e365ce96a_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2126_883c1cfee5_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_413759b7be(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_baf53e4f60 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_baf53e4f60(state, local_t2p_l2187_98a3ab2c70_0, local_t2p_l2188_503b36c4b5_1, local_t2p_l2189_c95ce782d4_2, local_t2p_l2190_68946f6079_3, local_t2p_l2191_fdd3f9dae6_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_baf53e4f60"
    if not _by_value:
        local_t2p_l2187_98a3ab2c70_0 = local_t2p_l2187_98a3ab2c70_0._value if not local_t2p_l2187_98a3ab2c70_0._state else local_t2p_l2187_98a3ab2c70_0.get()
        local_t2p_l2188_503b36c4b5_1 = local_t2p_l2188_503b36c4b5_1._value if not local_t2p_l2188_503b36c4b5_1._state else local_t2p_l2188_503b36c4b5_1.get()
        local_t2p_l2189_c95ce782d4_2 = local_t2p_l2189_c95ce782d4_2._value if not local_t2p_l2189_c95ce782d4_2._state else local_t2p_l2189_c95ce782d4_2.get()
        local_t2p_l2190_68946f6079_3 = local_t2p_l2190_68946f6079_3._value if not local_t2p_l2190_68946f6079_3._state else local_t2p_l2190_68946f6079_3.get()
        local_t2p_l2191_fdd3f9dae6_4 = local_t2p_l2191_fdd3f9dae6_4._value if not local_t2p_l2191_fdd3f9dae6_4._state else local_t2p_l2191_fdd3f9dae6_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_baf53e4f60, unit_51fda80c043a, unit_96befe66df6e
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_baf53e4f60:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_baf53e4f60 = True
    try:
        value_6 = local_t2p_l2187_98a3ab2c70_0
        value_7 = local_t2p_l2191_fdd3f9dae6_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2188_503b36c4b5_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2189_c95ce782d4_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2190_68946f6079_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l2191_fdd3f9dae6_4
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = local_t2p_l2191_fdd3f9dae6_4
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 1.0, True)
        value_19 = unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_c6b511198d(state, value_6, value_8, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_45e42db044 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_45e42db044(state, local_t2p_l2192_5d1ef80db9_0, local_t2p_l2193_ac1846a32d_1, local_t2p_l2194_af407fae4f_2, local_t2p_l2195_c3c4fc91dd_3, local_t2p_l2196_3c6419624f_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_45e42db044"
    if not _by_value:
        local_t2p_l2192_5d1ef80db9_0 = local_t2p_l2192_5d1ef80db9_0._value if not local_t2p_l2192_5d1ef80db9_0._state else local_t2p_l2192_5d1ef80db9_0.get()
        local_t2p_l2196_3c6419624f_4 = local_t2p_l2196_3c6419624f_4._value if not local_t2p_l2196_3c6419624f_4._state else local_t2p_l2196_3c6419624f_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_45e42db044, unit_51fda80c043a, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_96befe66df6e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_45e42db044:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_45e42db044 = True
    try:
        def value_6():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_6()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2067e6d6cd), (state, ))
        value_7 = value_6()
        value_8 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:2362", "isDraftable", 1.0, "", True, True, value_7, True)
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = local_t2p_l2196_3c6419624f_4
        value_11 = _Cell(value_10)
        value_12 = _Vector([value_11], 1)
        local_t2p_l2197_874d0bf6f4_12 = _Cell(value_12)
        value_14 = local_t2p_l2197_874d0bf6f4_12
        value_15 = value_14
        value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_8, value_9, value_15, "isDraftable", True, True)
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_16, True)
        if value_17:
            value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "draft", False, True)
            local_t2p_l2198_0cc618c779_18 = value_18
            value_20 = local_t2p_l2198_0cc618c779_18
            def value_21():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_21()
                return _Function(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57, invoke, clone, state._function_code(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_d3a6255d57), (state, ))
            value_22 = value_21()
            value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:22449", "createProxy", 2.0, "", True, True, value_22, True)
            value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_25 = local_t2p_l2196_3c6419624f_4
            value_26 = _Cell(value_25)
            value_27 = local_t2p_l2192_5d1ef80db9_0
            value_28 = _Cell(value_27)
            value_29 = _Vector([value_26, value_28], 2)
            local_t2p_l2199_cf8cf7ed6a_29 = _Cell(value_29)
            value_31 = local_t2p_l2199_cf8cf7ed6a_29
            value_32 = value_31
            value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_23, value_24, value_32, "createProxy", True, True)
            value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_33, True)
            value_35 = local_t2p_l2192_5d1ef80db9_0
            value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "drafts_", True)
            local_t2p_l2200_6ccf5f0f22_36 = value_36
            value_38 = local_t2p_l2200_6ccf5f0f22_36
            value_39 = "set"
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
            value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_38, value_40, True)
            local_t2p_l2201_f1a41e2beb_41 = value_41
            value_43 = local_t2p_l2200_6ccf5f0f22_36
            value_44 = local_t2p_l2201_f1a41e2beb_41
            value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_43, value_44, True)
            local_t2p_l2202_b1dbdc3107_45 = value_45
            value_47 = local_t2p_l2202_b1dbdc3107_45
            value_48 = local_t2p_l2200_6ccf5f0f22_36
            value_49 = local_t2p_l2201_f1a41e2beb_41
            value_50 = local_t2p_l2196_3c6419624f_4
            value_51 = _Cell(value_50)
            value_52 = local_t2p_l2198_0cc618c779_18
            value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52, True)
            value_54 = _Cell(value_53)
            value_55 = _Vector([value_51, value_54], 2)
            local_t2p_l2203_03124d8564_55 = _Cell(value_55)
            value_57 = local_t2p_l2203_03124d8564_55
            value_58 = value_57
            value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_47, value_48, value_49, value_58, True)
            value_60 = value_59
            value_61 = local_t2p_l2192_5d1ef80db9_0
            value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, "copy_", True)
            local_t2p_l2204_b1cee2ea92_62 = value_62
            value_64 = local_t2p_l2204_b1cee2ea92_62
            value_65 = "add"
            value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
            value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_64, value_66, True)
            local_t2p_l2205_6b8e7f2aa9_67 = value_67
            value_69 = local_t2p_l2204_b1cee2ea92_62
            value_70 = local_t2p_l2205_6b8e7f2aa9_67
            value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_69, value_70, True)
            local_t2p_l2206_50b2a06aa9_71 = value_71
            value_73 = local_t2p_l2206_50b2a06aa9_71
            value_74 = local_t2p_l2204_b1cee2ea92_62
            value_75 = local_t2p_l2205_6b8e7f2aa9_67
            value_76 = local_t2p_l2198_0cc618c779_18
            value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76, True)
            value_78 = _Cell(value_77)
            value_79 = _Vector([value_78], 1)
            local_t2p_l2207_7e6b794f58_79 = _Cell(value_79)
            value_81 = local_t2p_l2207_7e6b794f58_79
            value_82 = value_81
            value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_73, value_74, value_75, value_82, True)
            value_84 = value_83
        else:
            value_85 = local_t2p_l2192_5d1ef80db9_0
            value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_85, "copy_", True)
            local_t2p_l2208_2e513eded3_86 = value_86
            value_88 = local_t2p_l2208_2e513eded3_86
            value_89 = "add"
            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
            value_91 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_88, value_90, True)
            local_t2p_l2209_153e489c1a_91 = value_91
            value_93 = local_t2p_l2208_2e513eded3_86
            value_94 = local_t2p_l2209_153e489c1a_91
            value_95 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_93, value_94, True)
            local_t2p_l2210_b4a30a906c_95 = value_95
            value_97 = local_t2p_l2210_b4a30a906c_95
            value_98 = local_t2p_l2208_2e513eded3_86
            value_99 = local_t2p_l2209_153e489c1a_91
            value_100 = local_t2p_l2196_3c6419624f_4
            value_101 = _Cell(value_100)
            value_102 = _Vector([value_101], 1)
            local_t2p_l2211_88f19e068a_102 = _Cell(value_102)
            value_104 = local_t2p_l2211_88f19e068a_102
            value_105 = value_104
            value_106 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_97, value_98, value_99, value_105, True)
            value_107 = value_106
        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_108
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_69df7afc14 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_69df7afc14(state, local_t2p_l2234_5f94661316_0, local_t2p_l2235_c0d4f60c97_1, local_t2p_l2236_4678a28fb0_2, local_t2p_l2237_6750f387a5_3, local_t2p_l2238_9b79c57cb6_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_69df7afc14"
    if not _by_value:
        local_t2p_l2238_9b79c57cb6_4 = local_t2p_l2238_9b79c57cb6_4._value if not local_t2p_l2238_9b79c57cb6_4._state else local_t2p_l2238_9b79c57cb6_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_69df7afc14, unit_51fda80c043a, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c3722fe670d9, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_69df7afc14:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_69df7afc14 = True
    try:
        value_6 = local_t2p_l2238_9b79c57cb6_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "revoked_", True)
        value_8 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_7, True)
        if value_8:
            def value_9():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_9()
                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
            value_10 = value_9()
            value_11 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900", "die", 1.0, "", True, True, value_10, True)
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_13 = 3.0
            value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_13,))
            value_15 = _Cell(value_14)
            value_16 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
            local_t2p_l2239_37526dad64_16 = value_16
            value_18 = local_t2p_l2239_37526dad64_16
            value_19 = "stringify"
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_18, value_20, True)
            local_t2p_l2240_ef94eb23d6_21 = value_21
            value_23 = local_t2p_l2239_37526dad64_16
            value_24 = local_t2p_l2240_ef94eb23d6_21
            value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_23, value_24, True)
            local_t2p_l2241_fc2f39dc5b_25 = value_25
            value_27 = local_t2p_l2241_fc2f39dc5b_25
            value_28 = local_t2p_l2239_37526dad64_16
            value_29 = local_t2p_l2240_ef94eb23d6_21
            def value_30():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_30()
                return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_188bc59231), (state, ))
            value_31 = value_30()
            value_32 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:4647", "latest", 1.0, "", True, True, value_31, True)
            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_34 = local_t2p_l2238_9b79c57cb6_4
            value_35 = _Cell(value_34)
            value_36 = _Vector([value_35], 1)
            local_t2p_l2242_5801068fa5_36 = _Cell(value_36)
            value_38 = local_t2p_l2242_5801068fa5_36
            value_39 = value_38
            value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_32, value_33, value_39, "latest", True, True)
            value_41 = _Cell(value_40)
            value_42 = _Vector([value_41], 1)
            local_t2p_l2243_4c84cda429_42 = _Cell(value_42)
            value_44 = local_t2p_l2243_4c84cda429_42
            value_45 = value_44
            value_46 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_27, value_28, value_29, value_45, True)
            value_47 = value_46
            value_48 = _Cell(value_47)
            value_49 = _Vector([value_15, value_48], 2)
            local_t2p_l2244_fba5a58686_49 = _Cell(value_49)
            value_51 = local_t2p_l2244_fba5a58686_49
            value_52 = value_51
            value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_11, value_12, value_52, "die", True, True)
        else:
            pass
        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_54
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c7945baf52 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c7945baf52(state, local_t2p_l2354_660a0812e7_0, local_t2p_l2355_3bb19a01d8_1, local_t2p_l2356_53befdf30a_2, local_t2p_l2357_9b19cb3a78_3, local_t2p_l2358_8bcb59057d_4, local_t2p_l2359_55f99c0315_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c7945baf52"
    if not _by_value:
        local_t2p_l2355_3bb19a01d8_1 = local_t2p_l2355_3bb19a01d8_1._value if not local_t2p_l2355_3bb19a01d8_1._state else local_t2p_l2355_3bb19a01d8_1.get()
        local_t2p_l2359_55f99c0315_5 = local_t2p_l2359_55f99c0315_5._value if not local_t2p_l2359_55f99c0315_5._state else local_t2p_l2359_55f99c0315_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c7945baf52, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c7945baf52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c7945baf52 = True
    try:
        value_7 = local_t2p_l2355_3bb19a01d8_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7, True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "assigned_", True)
        local_t2p_l2360_42eff40e7e_9 = value_9
        value_11 = local_t2p_l2360_42eff40e7e_9
        value_12 = "set"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l2361_adc6937367_14 = value_14
        value_16 = local_t2p_l2360_42eff40e7e_9
        value_17 = local_t2p_l2361_adc6937367_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l2362_8e80d3f276_18 = value_18
        value_20 = local_t2p_l2362_8e80d3f276_18
        value_21 = local_t2p_l2360_42eff40e7e_9
        value_22 = local_t2p_l2361_adc6937367_14
        value_23 = local_t2p_l2359_55f99c0315_5
        value_24 = _Cell(value_23)
        value_25 = False
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
        value_27 = _Cell(value_26)
        value_28 = _Vector([value_24, value_27], 2)
        local_t2p_l2363_50fd08e87d_28 = _Cell(value_28)
        value_30 = local_t2p_l2363_50fd08e87d_28
        value_31 = value_30
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_31, True)
        value_33 = value_32
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_34
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a658960745 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a658960745(state, local_t2p_l2746_7441c9b066_0, local_t2p_l2747_90802e0a88_1, local_t2p_l2748_e8f13c4662_2, local_t2p_l2749_60afa86d19_3, local_t2p_l2750_14e7bdb24f_4, local_t2p_l2751_aff6bbbb2e_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a658960745"
    if not _by_value:
        local_t2p_l2746_7441c9b066_0 = local_t2p_l2746_7441c9b066_0._value if not local_t2p_l2746_7441c9b066_0._state else local_t2p_l2746_7441c9b066_0.get()
        local_t2p_l2747_90802e0a88_1 = local_t2p_l2747_90802e0a88_1._value if not local_t2p_l2747_90802e0a88_1._state else local_t2p_l2747_90802e0a88_1.get()
        local_t2p_l2748_e8f13c4662_2 = local_t2p_l2748_e8f13c4662_2._value if not local_t2p_l2748_e8f13c4662_2._state else local_t2p_l2748_e8f13c4662_2.get()
        local_t2p_l2749_60afa86d19_3 = local_t2p_l2749_60afa86d19_3._value if not local_t2p_l2749_60afa86d19_3._state else local_t2p_l2749_60afa86d19_3.get()
        local_t2p_l2750_14e7bdb24f_4 = local_t2p_l2750_14e7bdb24f_4._value if not local_t2p_l2750_14e7bdb24f_4._state else local_t2p_l2750_14e7bdb24f_4.get()
        local_t2p_l2751_aff6bbbb2e_5 = local_t2p_l2751_aff6bbbb2e_5._value if not local_t2p_l2751_aff6bbbb2e_5._state else local_t2p_l2751_aff6bbbb2e_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a658960745, unit_51fda80c043a, unit_609a8d483fcd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a658960745:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a658960745 = True
    try:
        value_7 = local_t2p_l2746_7441c9b066_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2747_90802e0a88_1
        value_10 = local_t2p_l2748_e8f13c4662_2
        value_11 = local_t2p_l2750_14e7bdb24f_4
        value_12 = local_t2p_l2749_60afa86d19_3
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2751_aff6bbbb2e_5
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_8645bd4c2a(state, value_8, value_9, value_10, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8153a5403e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_8153a5403e(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_8153a5403e"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8153a5403e, unit_29c5323b51b8, unit_73e301235121
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8153a5403e:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_8153a5403e = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_8ceb2dc75e), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:22791", "current", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4e7d767edf = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_4e7d767edf(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_4e7d767edf"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4e7d767edf, unit_232313f05355
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4e7d767edf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_4e7d767edf = True
    try:
        value_1 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
