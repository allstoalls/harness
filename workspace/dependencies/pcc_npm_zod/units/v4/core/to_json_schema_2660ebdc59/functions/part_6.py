# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_e37056e7cc = False
def fn____npm_cache_packages_e149b34141797f1bdf_e37056e7cc(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e37056e7cc"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
        local_t2p_l5_b0cb50bf84_4 = local_t2p_l5_b0cb50bf84_4._value if not local_t2p_l5_b0cb50bf84_4._state else local_t2p_l5_b0cb50bf84_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e37056e7cc, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e37056e7cc:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e37056e7cc = True
    try:
        value_6 = local_t2p_l5_b0cb50bf84_4
        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_6, True)
        local_t2p_l6_67104717c4_7 = value_7
        value_9 = local_t2p_l6_67104717c4_7
        value_10 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_9, 0.0, True)
        local_t2p_l7_cf2c831fd4_10 = value_10
        value_12 = None
        try:
            try:
                while True:
                    value_14 = local_t2p_l7_cf2c831fd4_10
                    value_15 = value_14 >= 0.0
                    value_16 = value_15
                    if not value_16:
                        break
                    try:
                        def value_17():
                            nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l7_cf2c831fd4_10
                            value_18 = local_t2p_l6_67104717c4_7
                            value_19 = local_t2p_l7_cf2c831fd4_10
                            value_20 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_18, value_19, True)
                            local_t2p_l8_73d7c64049_20 = value_20
                            value_22 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Reflect", True, True)
                            local_t2p_l9_48b1474cb7_22 = value_22
                            value_24 = local_t2p_l9_48b1474cb7_22
                            value_25 = "ownKeys"
                            value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                            value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_24, value_26, True)
                            local_t2p_l10_bfb1783f2d_27 = value_27
                            value_29 = local_t2p_l9_48b1474cb7_22
                            value_30 = local_t2p_l10_bfb1783f2d_27
                            value_31 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_29, value_30, True)
                            local_t2p_l11_3de17e38ad_31 = value_31
                            value_33 = local_t2p_l11_3de17e38ad_31
                            value_34 = local_t2p_l9_48b1474cb7_22
                            value_35 = local_t2p_l10_bfb1783f2d_27
                            value_36 = local_t2p_l8_73d7c64049_20
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_37], 1)
                            local_t2p_l12_ce5cecb714_38 = _Cell(value_38)
                            value_40 = local_t2p_l12_ce5cecb714_38
                            value_41 = value_40
                            value_42 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_33, value_34, value_35, value_41, True)
                            value_43 = value_42
                            value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_43, True)
                            local_t2p_l13_7c5e0b83ce_44 = value_44
                            value_46 = local_t2p_l13_7c5e0b83ce_44
                            value_47 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_46, 0.0, True)
                            local_t2p_l14_1e0578a88a_47 = value_47
                            value_49 = None
                            try:
                                try:
                                    while True:
                                        value_51 = local_t2p_l14_1e0578a88a_47
                                        value_52 = value_51 >= 0.0
                                        value_53 = value_52
                                        if not value_53:
                                            break
                                        try:
                                            value_54 = local_t2p_l13_7c5e0b83ce_44
                                            value_55 = local_t2p_l14_1e0578a88a_47
                                            value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_54, value_55, True)
                                            local_t2p_l15_c11a0aeb31_56 = value_56
                                            def value_58():
                                                nonlocal local_t2p_l14_1e0578a88a_47, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l7_cf2c831fd4_10
                                                value_59 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                                                value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "prototype", True)
                                                value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_60, "propertyIsEnumerable", True)
                                                local_t2p_l16_0ee134e0ea_61 = value_61
                                                value_63 = local_t2p_l16_0ee134e0ea_61
                                                value_64 = "call"
                                                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                                                value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_63, value_65, True)
                                                local_t2p_l17_abcbcd630c_66 = value_66
                                                value_68 = local_t2p_l16_0ee134e0ea_61
                                                value_69 = local_t2p_l17_abcbcd630c_66
                                                value_70 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_68, value_69, True)
                                                local_t2p_l18_8601e4b9fd_70 = value_70
                                                value_72 = local_t2p_l18_8601e4b9fd_70
                                                value_73 = local_t2p_l16_0ee134e0ea_61
                                                value_74 = local_t2p_l17_abcbcd630c_66
                                                value_75 = local_t2p_l8_73d7c64049_20
                                                value_76 = _Cell(value_75)
                                                value_77 = local_t2p_l15_c11a0aeb31_56
                                                value_78 = _Cell(value_77)
                                                value_79 = _Vector([value_76, value_78], 2)
                                                local_t2p_l19_4c1a73dcb3_79 = _Cell(value_79)
                                                value_81 = local_t2p_l19_4c1a73dcb3_79
                                                value_82 = value_81
                                                value_83 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_72, value_73, value_74, value_82, True)
                                                value_84 = value_83
                                                return value_84
                                            value_85 = value_58()
                                            value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_85, True)
                                            if value_86:
                                                def value_87():
                                                    nonlocal local_t2p_l14_1e0578a88a_47, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l7_cf2c831fd4_10
                                                    value_88 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
                                                    value_88 = value_88._value if not value_88._state else value_88.get()
                                                    value_89 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_88, "assignProp", "assignProp", True)
                                                    value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    value_91 = local_t2p_l4_683efe3e44_3
                                                    value_92 = _Cell(value_91)
                                                    value_93 = local_t2p_l15_c11a0aeb31_56
                                                    value_94 = _Cell(value_93)
                                                    value_95 = local_t2p_l8_73d7c64049_20
                                                    value_96 = local_t2p_l15_c11a0aeb31_56
                                                    value_97 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_95, value_96, True)
                                                    value_98 = _Cell(value_97)
                                                    value_99 = _Vector([value_92, value_94, value_98], 3)
                                                    local_t2p_l20_414de710bd_99 = _Cell(value_99)
                                                    value_101 = local_t2p_l20_414de710bd_99
                                                    value_102 = value_101
                                                    value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_89, value_90, value_102, "assignProp", True, True)
                                                value_87()
                                            else:
                                                pass
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            value_104 = local_t2p_l13_7c5e0b83ce_44
                                            value_105 = local_t2p_l14_1e0578a88a_47
                                            value_106 = value_105 + 1.0
                                            value_107 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_104, value_106, True)
                                            local_t2p_l14_1e0578a88a_47 = value_107
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                                except _Thrown as value_50:
                                    if value_50.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l21_5df930dc86_107 = _Cell(value_50.value)
                                        value_109 = None
                                        try:
                                            try:
                                                def value_111():
                                                    nonlocal local_t2p_l14_1e0578a88a_47, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l7_cf2c831fd4_10
                                                    value_112 = local_t2p_l13_7c5e0b83ce_44
                                                    value_113 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_112, True)
                                                value_111()
                                            except _Thrown as value_110:
                                                if value_110.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l22_ac72df1520_113 = _Cell(value_110.value)
                                                else:
                                                    raise
                                        except BaseException as value_110:
                                            value_109 = value_110
                                        if not isinstance(value_109, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_109):
                                                    pass
                                            except BaseException as value_110:
                                                value_109 = value_110
                                        if value_109 is not None:
                                            raise value_109
                                        value_115 = local_t2p_l21_5df930dc86_107._value if not local_t2p_l21_5df930dc86_107._state else local_t2p_l21_5df930dc86_107.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_115, True)
                                    else:
                                        raise
                            except BaseException as value_50:
                                value_49 = value_50
                            if not isinstance(value_49, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_49):
                                        value_116 = local_t2p_l13_7c5e0b83ce_44
                                        value_117 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_116, True)
                                except BaseException as value_50:
                                    value_49 = value_50
                            if value_49 is not None:
                                raise value_49
                        value_17()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_118():
                            nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l7_cf2c831fd4_10
                            value_119 = local_t2p_l6_67104717c4_7
                            value_120 = local_t2p_l7_cf2c831fd4_10
                            value_121 = value_120 + 1.0
                            value_122 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_119, value_121, True)
                            local_t2p_l7_cf2c831fd4_10 = value_122
                        value_118()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_13:
                if value_13.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l23_70c7383ef8_122 = _Cell(value_13.value)
                    value_124 = None
                    try:
                        try:
                            def value_126():
                                nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l7_cf2c831fd4_10
                                value_127 = local_t2p_l6_67104717c4_7
                                value_128 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_127, True)
                            value_126()
                        except _Thrown as value_125:
                            if value_125.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l24_80c640f929_128 = _Cell(value_125.value)
                            else:
                                raise
                    except BaseException as value_125:
                        value_124 = value_125
                    if not isinstance(value_124, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_124):
                                pass
                        except BaseException as value_125:
                            value_124 = value_125
                    if value_124 is not None:
                        raise value_124
                    value_130 = local_t2p_l23_70c7383ef8_122._value if not local_t2p_l23_70c7383ef8_122._state else local_t2p_l23_70c7383ef8_122.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_130, True)
                else:
                    raise
        except BaseException as value_13:
            value_12 = value_13
        if not isinstance(value_12, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_12):
                    value_131 = local_t2p_l6_67104717c4_7
                    value_132 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_131, True)
            except BaseException as value_13:
                value_12 = value_13
        if value_12 is not None:
            raise value_12
        value_133 = local_t2p_l4_683efe3e44_3
        raise _Return(value_133)
        value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_134)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9b3a6b2e85 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9b3a6b2e85(state, local_t2p_l901_5009d65922_0, local_t2p_l902_a41dcfb6d4_1, local_t2p_l903_d57d2019b6_2, local_t2p_l904_e7b9d7ae21_3, local_t2p_l905_9650a0a178_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9b3a6b2e85"
    if not _by_value:
        local_t2p_l901_5009d65922_0 = local_t2p_l901_5009d65922_0._value if not local_t2p_l901_5009d65922_0._state else local_t2p_l901_5009d65922_0.get()
        local_t2p_l905_9650a0a178_4 = local_t2p_l905_9650a0a178_4._value if not local_t2p_l905_9650a0a178_4._state else local_t2p_l905_9650a0a178_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b3a6b2e85, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b3a6b2e85:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b3a6b2e85 = True
    try:
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Array", True, True)
        local_t2p_l906_90092b2cc7_6 = value_6
        value_8 = local_t2p_l906_90092b2cc7_6
        value_9 = "isArray"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l907_a3437a993c_11 = value_11
        value_13 = local_t2p_l906_90092b2cc7_6
        value_14 = local_t2p_l907_a3437a993c_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l908_7db36b2428_15 = value_15
        value_17 = local_t2p_l908_7db36b2428_15
        value_18 = local_t2p_l906_90092b2cc7_6
        value_19 = local_t2p_l907_a3437a993c_11
        value_20 = local_t2p_l901_5009d65922_0
        value_21 = local_t2p_l905_9650a0a178_4
        value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_20, value_21, True)
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_23], 1)
        local_t2p_l909_909fbe256a_24 = _Cell(value_24)
        value_26 = local_t2p_l909_909fbe256a_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_27, True)
        value_29 = value_28
        return value_29
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c5939f4da6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c5939f4da6(state, local_t2p_l1113_b2a2107126_0, local_t2p_l1114_b0fac9944d_1, local_t2p_l1115_dbd1b89ee8_2, local_t2p_l1116_2736728410_3, local_t2p_l1117_af23be2dfd_4, local_t2p_l1118_aebb9bd0d5_5, local_t2p_l1119_a7f4635d43_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c5939f4da6"
    if not _by_value:
        local_t2p_l1113_b2a2107126_0 = local_t2p_l1113_b2a2107126_0._value if not local_t2p_l1113_b2a2107126_0._state else local_t2p_l1113_b2a2107126_0.get()
        local_t2p_l1114_b0fac9944d_1 = local_t2p_l1114_b0fac9944d_1._value if not local_t2p_l1114_b0fac9944d_1._state else local_t2p_l1114_b0fac9944d_1.get()
        local_t2p_l1115_dbd1b89ee8_2 = local_t2p_l1115_dbd1b89ee8_2._value if not local_t2p_l1115_dbd1b89ee8_2._state else local_t2p_l1115_dbd1b89ee8_2.get()
        local_t2p_l1119_a7f4635d43_6 = local_t2p_l1119_a7f4635d43_6._value if not local_t2p_l1119_a7f4635d43_6._state else local_t2p_l1119_a7f4635d43_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c5939f4da6, unit_232313f05355, unit_42743286b416, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_b4498f1e517c, unit_c6a7479416f5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c5939f4da6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_d as unit_42743286b416
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_7 as unit_b4498f1e517c
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_0 as unit_c6a7479416f5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c5939f4da6 = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "libraryOptions", False, True)
        local_t2p_l1120_c39107b961_8 = value_8
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "target", False, True)
        local_t2p_l1121_bb05cbfa67_10 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ctx", False, True)
        local_t2p_l1122_b3c1f89f72_12 = value_12
        value_14 = local_t2p_l1119_a7f4635d43_6
        local_t2p_l1123_ac5b5e871f_14 = value_14
        value_16 = local_t2p_l1123_ac5b5e871f_14
        value_17 = value_16.tag
        value_18 = value_17 == 0
        value_19 = value_18
        if not value_18:
            value_20 = local_t2p_l1123_ac5b5e871f_14
            value_21 = value_20.tag
            value_22 = value_21 == 1
            value_19 = value_22
        if value_19:
            value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l1124_23445257a5_24 = value_24
            value_26 = local_t2p_l1124_23445257a5_24
            value_27 = value_26
            value_23 = value_27
        else:
            value_28 = local_t2p_l1123_ac5b5e871f_14
            value_23 = value_28
        value_29 = value_23
        value_30 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructurable_400083___7dbb4cf19b(state, value_29, True)
        local_t2p_l1125_d5b13939e9_30 = value_30
        value_32 = local_t2p_l1120_c39107b961_8
        value_33 = local_t2p_l1125_d5b13939e9_30
        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_33, "libraryOptions", True)
        value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_34, True)
        value_36 = local_t2p_l1121_bb05cbfa67_10
        value_37 = local_t2p_l1125_d5b13939e9_30
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "target", True)
        value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_38, True)
        value_40 = local_t2p_l1122_b3c1f89f72_12
        def value_41():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_41()
            return _Function(unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980, invoke, clone, state._function_code(unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980), (state, ))
        value_42 = value_41()
        value_43 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:771", "initializeContext", 1.0, "function initializeContext(params) {\n    // Normalize target: convert old non-hyphenated versions to hyphenated versions\n    let target = params?.target ?? \"draft-2020-12\";\n    if (target === \"draft-4\")\n        target = \"draft-04\";\n    if (target === \"draft-7\")\n        target = \"draft-07\";\n    return {\n        processors: params.processors ?? {},\n        metadataRegistry: params?.metadata ?? globalRegistry,\n        target,\n        unrepresentable: params?.unrepresentable ?? \"throw\",\n        override: params?.override ?? (() => { }),\n        io: params?.io ?? \"output\",\n        counter: 0,\n        seen: new Map(),\n        sharedDefsExtractedFor: undefined,\n        sharedEmitDoneFor: undefined,\n        cycles: params?.cycles ?? \"ref\",\n        reused: params?.reused ?? \"inline\",\n        intersections: [],\n        deferred: [],\n        external: params?.external ?? undefined,\n    };\n}", True, True, value_42, True)
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_45 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1126_0bb08889cf_45 = value_45
        value_47 = local_t2p_l1126_0bb08889cf_45
        value_48 = local_t2p_l1120_c39107b961_8
        value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
        local_t2p_l1127_4f25995696_49 = value_49
        value_51 = local_t2p_l1127_4f25995696_49
        value_52 = value_51.tag
        value_53 = value_52 == 0
        value_54 = value_53
        if not value_53:
            value_55 = local_t2p_l1127_4f25995696_49
            value_56 = value_55.tag
            value_57 = value_56 == 1
            value_54 = value_57
        if value_54:
            value_59 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l1128_a1f5f07b7e_59 = value_59
            value_61 = local_t2p_l1128_a1f5f07b7e_59
            value_62 = value_61
            value_58 = value_62
        else:
            value_63 = local_t2p_l1127_4f25995696_49
            value_58 = value_63
        value_64 = value_58
        value_65 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCopyDataProperties_3963_61de14c367(state, value_47, value_64, True)
        value_66 = local_t2p_l1126_0bb08889cf_45
        value_67 = local_t2p_l1121_bb05cbfa67_10
        value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_67, True)
        value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_66, "target", value_68, True)
        value_70 = local_t2p_l1126_0bb08889cf_45
        value_71 = local_t2p_l1114_b0fac9944d_1
        value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_70, "io", value_71, True)
        value_73 = local_t2p_l1126_0bb08889cf_45
        value_74 = local_t2p_l1115_dbd1b89ee8_2
        value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_73, "processors", value_74, True)
        value_76 = local_t2p_l1126_0bb08889cf_45
        value_77 = value_76
        value_78 = _Cell(value_77)
        value_79 = _Vector([value_78], 1)
        local_t2p_l1129_24b8944fa4_79 = _Cell(value_79)
        value_81 = local_t2p_l1129_24b8944fa4_79
        value_82 = value_81
        value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_43, value_44, value_82, "initializeContext", True, True)
        value_84 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_83, True)
        def value_85():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_85()
            return _Function(unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f, invoke, clone, state._function_code(unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f), (state, ))
        value_86 = value_85()
        value_87 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:2563", "processSchema", 2.0, "function processSchema(schema, ctx, _params = { path: [], schemaPath: [] }) {\n    var _a;\n    const def = schema._zod.def;\n    // check for schema in seens\n    const seen = ctx.seen.get(schema);\n    if (seen) {\n        seen.count++;\n        // check if cycle\n        const isCycle = _params.schemaPath.includes(schema);\n        if (isCycle) {\n            seen.cycle = _params.path;\n        }\n        return seen.schema;\n    }\n    // initialize\n    const result = { schema: {}, count: 1, cycle: undefined, path: _params.path };\n    ctx.seen.set(schema, result);\n    ctx.sharedDefsExtractedFor = undefined;\n    ctx.sharedEmitDoneFor = undefined;\n    // custom method overrides default behavior\n    const overrideSchema = schema._zod.toJSONSchema?.();\n    if (overrideSchema) {\n        result.schema = overrideSchema;\n    }\n    else {\n        const params = {\n            ..._params,\n            schemaPath: [..._params.schemaPath, schema],\n            path: _params.path,\n        };\n        if (schema._zod.processJSONSchema) {\n            schema._zod.processJSONSchema(ctx, result.schema, params);\n        }\n        else {\n            const _json = result.schema;\n            const processor = ctx.processors[def.type];\n            if (!processor) {\n                throw new Error(`[toJSONSchema]: Non-representable type encountered: ${def.type}`);\n            }\n            processor(schema, ctx, _json, params);\n        }\n        const parent = schema._zod.parent;\n        if (parent) {\n            // Also set ref if processor didn't (for inheritance)\n            if (!result.ref)\n                result.ref = parent;\n            processSchema(parent, ctx, params);\n            ctx.seen.get(parent).isParent = true;\n        }\n    }\n    // metadata\n    const meta = ctx.metadataRegistry.get(schema);\n    if (meta)\n        assignProps(result.schema, meta);\n    if (ctx.io === \"input\" && isTransforming(schema)) {\n        // examples/defaults only apply to output type of pipe\n        delete result.schema.examples;\n        delete result.schema.default;\n    }\n    // set prefault as default\n    if (ctx.io === \"input\" && \"_prefault\" in result.schema)\n        (_a = result.schema).default ?? (_a.default = result.schema._prefault);\n    delete result.schema._prefault;\n    // pulling fresh from ctx.seen in case it was overwritten\n    const _result = ctx.seen.get(schema);\n    return _result.schema;\n}", True, True, value_86, True)
        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_89 = local_t2p_l1113_b2a2107126_0
        value_90 = _Cell(value_89)
        value_91 = local_t2p_l1122_b3c1f89f72_12
        value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_91, True)
        value_93 = _Cell(value_92)
        value_94 = _Vector([value_90, value_93], 2)
        local_t2p_l1130_1245eab668_94 = _Cell(value_94)
        value_96 = local_t2p_l1130_1245eab668_94
        value_97 = value_96
        value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_87, value_88, value_97, "processSchema", True, True)
        def value_99():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_99()
            return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c), (state, ))
        value_100 = value_99()
        value_101 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:5372", "extractDefs", 2.0, "function extractDefs(ctx, schema\n// params: EmitParams\n) {\n    // iterate over seen map;\n    const root = ctx.seen.get(schema);\n    if (!root)\n        throw new Error(\"Unprocessed schema. This is a bug in Zod.\");\n    // With `external` set, every registered schema resolves through the external branch of `makeURI`, so the root branch below produces the same ref the external branch would — this pass is identical whichever schema it is called with, and only needs to run once.\n    if (ctx.external && ctx.sharedDefsExtractedFor === ctx.external)\n        return;\n    // Track ids to detect duplicates across different schemas\n    const idToSchema = new Map();\n    for (const entry of ctx.seen.entries()) {\n        const id = ctx.metadataRegistry.get(entry[0])?.id;\n        if (id) {\n            const existing = idToSchema.get(id);\n            if (existing && existing !== entry[0]) {\n                throw new Error(`Duplicate schema id \"${id}\" detected during JSON Schema conversion. Two different schemas cannot share the same id when converted together.`);\n            }\n            idToSchema.set(id, entry[0]);\n        }\n    }\n    // returns a ref to the schema defId will be empty if the ref points to an external schema (or #)\n    const makeURI = (entry) => {\n        // comparing the seen objects because sometimes multiple schemas map to the same seen object. e.g. lazy\n        // external is configured\n        const defsSegment = ctx.target === \"draft-2020-12\" ? \"$defs\" : \"definitions\";\n        if (ctx.external) {\n            const externalId = ctx.external.registry.get(entry[0])?.id; // ?? \"__shared\";// `__schema${ctx.counter++}`;\n            // check if schema is in the external registry\n            const uriGenerator = ctx.external.uri ?? ((id) => id);\n            if (externalId) {\n                return { ref: uriGenerator(externalId) };\n            }\n            // otherwise, add to __shared\n            const id = entry[1].defId ?? entry[1].schema.id ?? `schema${ctx.counter++}`;\n            entry[1].defId = id; // set defId so it will be reused if needed\n            return { defId: id, ref: `${uriGenerator(\"__shared\")}#/${defsSegment}/${encodeJSONPointerSegment(id)}` };\n        }\n        const uriPrefix = `#`;\n        const defUriPrefix = `${uriPrefix}/${defsSegment}/`;\n        // an id-less root has nowhere to be extracted to, so it stays inline and self-references as `#`\n        if (entry[1] === root && !entry[1].schema.id) {\n            return { ref: uriPrefix };\n        }\n        // self-contained schema\n        const defId = entry[1].schema.id ?? `__schema${ctx.counter++}`;\n        return { defId, ref: defUriPrefix + encodeJSONPointerSegment(defId) };\n    };\n    // stored cached version in `def` property remove all properties, set $ref\n    const extractToDef = (entry) => {\n        // if the schema is already a reference, do not extract it\n        if (entry[1].schema.$ref) {\n            return;\n        }\n        const seen = entry[1];\n        const { ref, defId } = makeURI(entry);\n        seen.def = { ...seen.schema };\n        // defId won't be set if the schema is a reference to an external schema or if the schema is the root schema\n        if (defId)\n            seen.defId = defId;\n        // wipe away all properties except $ref\n        const schema = seen.schema;\n        for (const key in schema) {\n            delete schema[key];\n        }\n        schema.$ref = ref;\n    };\n    // throw on cycles\n    // break cycles\n    if (ctx.cycles === \"throw\") {\n        for (const entry of ctx.seen.entries()) {\n            const seen = entry[1];\n            if (seen.cycle) {\n                throw new Error(\"Cycle detected: \" +\n                    `#/${seen.cycle?.join(\"/\")}/<root>` +\n                    '\\n\\nSet the `cycles` parameter to `\"ref\"` to resolve cyclical schemas with defs.');\n            }\n        }\n    }\n    // extract schemas into $defs\n    for (const entry of ctx.seen.entries()) {\n        const seen = entry[1];\n        // convert root schema to # $ref\n        if (schema === entry[0]) {\n            extractToDef(entry); // this has special handling for the root schema\n            continue;\n        }\n        // extract schemas that are in the external registry\n        if (ctx.external) {\n            const ext = ctx.external.registry.get(entry[0])?.id;\n            if (schema !== entry[0] && ext) {\n                extractToDef(entry);\n                continue;\n            }\n        }\n        // extract schemas with `id` meta\n        const id = ctx.metadataRegistry.get(entry[0])?.id;\n        if (id) {\n            extractToDef(entry);\n            continue;\n        }\n        // break cycles\n        if (seen.cycle) {\n            // any\n            extractToDef(entry);\n            continue;\n        }\n        // extract reused schemas\n        if (seen.count > 1) {\n            if (ctx.reused === \"ref\") {\n                extractToDef(entry);\n            }\n        }\n    }\n    if (ctx.external)\n        ctx.sharedDefsExtractedFor = ctx.external;\n}", True, True, value_100, True)
        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_103 = local_t2p_l1122_b3c1f89f72_12
        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103, True)
        value_105 = _Cell(value_104)
        value_106 = local_t2p_l1113_b2a2107126_0
        value_107 = _Cell(value_106)
        value_108 = _Vector([value_105, value_107], 2)
        local_t2p_l1131_ecf8788dfa_108 = _Cell(value_108)
        value_110 = local_t2p_l1131_ecf8788dfa_108
        value_111 = value_110
        value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_101, value_102, value_111, "extractDefs", True, True)
        def value_113():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_113()
            return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc), (state, ))
        value_114 = value_113()
        value_115 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:18011", "finalize", 2.0, "function finalize(ctx, schema) {\n    const root = ctx.seen.get(schema);\n    if (!root)\n        throw new Error(\"Unprocessed schema. This is a bug in Zod.\");\n    // flatten refs - inherit properties from parent schemas\n    const flattenRef = (zodSchema) => {\n        const seen = ctx.seen.get(zodSchema);\n        // already processed\n        if (seen.ref === null)\n            return;\n        const schema = seen.def ?? seen.schema;\n        const _cached = { ...schema };\n        const ref = seen.ref;\n        seen.ref = null; // prevent infinite recursion\n        if (ref) {\n            flattenRef(ref);\n            const refSeen = ctx.seen.get(ref);\n            const refSchema = refSeen.schema;\n            // merge referenced schema into current\n            if (refSchema.$ref && (ctx.target === \"draft-07\" || ctx.target === \"draft-04\" || ctx.target === \"openapi-3.0\")) {\n                // older drafts can't combine $ref with other properties\n                schema.allOf = schema.allOf ?? [];\n                schema.allOf.push(refSchema);\n            }\n            else {\n                assignProps(schema, refSchema);\n            }\n            // restore child's own properties (child wins)\n            assignProps(schema, _cached);\n            const isParentRef = zodSchema._zod.parent === ref;\n            // For parent chain, child is a refinement - remove parent-only properties\n            if (isParentRef) {\n                for (const key in schema) {\n                    if (key === \"$ref\" || key === \"allOf\")\n                        continue;\n                    if (!(key in _cached)) {\n                        delete schema[key];\n                    }\n                }\n            }\n            // When ref was extracted to $defs, remove properties that match the definition\n            if (refSchema.$ref && refSeen.def) {\n                for (const key in schema) {\n                    if (key === \"$ref\" || key === \"allOf\")\n                        continue;\n                    if (key in refSeen.def && JSON.stringify(schema[key]) === JSON.stringify(refSeen.def[key])) {\n                        delete schema[key];\n                    }\n                }\n            }\n        }\n        // If parent was extracted (has $ref), propagate $ref to this schema. This handles cases like: readonly().meta({id}).describe() where processor sets ref to innerType but parent should be referenced\n        const parent = zodSchema._zod.parent;\n        if (parent && parent !== ref) {\n            // Ensure parent is processed first so its def has inherited properties\n            flattenRef(parent);\n            const parentSeen = ctx.seen.get(parent);\n            if (parentSeen?.schema.$ref) {\n                schema.$ref = parentSeen.schema.$ref;\n                // De-duplicate with parent's definition\n                if (parentSeen.def) {\n                    for (const key in schema) {\n                        if (key === \"$ref\" || key === \"allOf\")\n                            continue;\n                        if (key in parentSeen.def && JSON.stringify(schema[key]) === JSON.stringify(parentSeen.def[key])) {\n                            delete schema[key];\n                        }\n                    }\n                }\n            }\n        }\n        // execute overrides\n        ctx.override({\n            zodSchema: zodSchema,\n            jsonSchema: schema,\n            path: seen.path ?? [],\n        });\n    };\n    // Flattening walks the whole map and clears each `ref` as it goes, so a second call over the same map is a no-op scan. Skip it outright once it has run for a registry conversion.\n    if (!ctx.external || ctx.sharedEmitDoneFor !== ctx.external) {\n        for (const entry of [...ctx.seen.entries()].reverse()) {\n            flattenRef(entry[0]);\n        }\n        if (ctx.target !== \"openapi-3.0\") {\n            for (const entry of ctx.seen.entries()) {\n                compactTypeUnion(entry[1].def ?? entry[1].schema);\n            }\n        }\n        for (const rewrite of ctx.deferred)\n            rewrite();\n        // After flattening, every member that was extracted is a `$ref`, so the fold sees the final shape. A schema that inherits an intersection — through `z.lazy`, or any `ref` chain — holds the same `allOf` array, so fold by array identity to catch every copy.\n        if (ctx.intersections.length) {\n            const carriers = new Map();\n            for (const seen of ctx.seen.values()) {\n                for (const json of [seen.schema, seen.def]) {\n                    const allOf = json?.allOf;\n                    if (!Array.isArray(allOf))\n                        continue;\n                    const existing = carriers.get(allOf);\n                    if (existing)\n                        existing.push(json);\n                    else\n                        carriers.set(allOf, [json]);\n                }\n            }\n            for (const allOf of ctx.intersections) {\n                for (const json of carriers.get(allOf) ?? [])\n                    foldIntersection(json);\n            }\n        }\n    }\n    const result = {};\n    if (ctx.target === \"draft-2020-12\") {\n        result.$schema = \"https://json-schema.org/draft/2020-12/schema\";\n    }\n    else if (ctx.target === \"draft-07\") {\n        result.$schema = \"http://json-schema.org/draft-07/schema#\";\n    }\n    else if (ctx.target === \"draft-04\") {\n        result.$schema = \"http://json-schema.org/draft-04/schema#\";\n    }\n    else if (ctx.target === \"openapi-3.0\") {\n        // OpenAPI 3.0 schema objects should not include a $schema property\n    }\n    else {\n        // Arbitrary string values are allowed but won't have a $schema property set\n    }\n    if (ctx.external?.uri) {\n        const id = ctx.external.registry.get(schema)?.id;\n        if (!id)\n            throw new Error(\"Schema is missing an `id` property\");\n        result.$id = ctx.external.uri(id);\n    }\n    // when the root was extracted into $defs, `root.schema` is the `$ref` wrapper and `root.def` is the body that now lives under $defs\n    assignProps(result, root.defId ? root.schema : (root.def ?? root.schema));\n    // The `id` in `.meta()` is a Zod-specific registration tag used to extract schemas into $defs — it is not user-facing JSON Schema metadata. Strip it from the output body where it would otherwise leak. The id is preserved implicitly via the $defs key (and via $ref paths).\n    const rootMetaId = ctx.metadataRegistry.get(schema)?.id;\n    if (rootMetaId !== undefined && result.id === rootMetaId)\n        delete result.id;\n    // build defs object. With `external`, `defs` is the shared object every schema writes into, so the same entries are reassigned on every call. Without it, `defs` is fresh per call and must be rebuilt.\n    const defs = ctx.external?.defs ?? {};\n    if (!ctx.external || ctx.sharedEmitDoneFor !== ctx.external) {\n        for (const entry of ctx.seen.entries()) {\n            const seen = entry[1];\n            if (seen.def && seen.defId) {\n                if (seen.def.id === seen.defId)\n                    delete seen.def.id;\n                assignProp(defs, seen.defId, seen.def);\n            }\n        }\n    }\n    if (ctx.external)\n        ctx.sharedEmitDoneFor = ctx.external;\n    // set definitions in result\n    if (ctx.external) {\n    }\n    else {\n        if (Object.keys(defs).length > 0) {\n            if (ctx.target === \"draft-2020-12\") {\n                result.$defs = defs;\n            }\n            else {\n                result.definitions = defs;\n            }\n        }\n    }\n    try {\n        // this \"finalizes\" this schema and ensures all cycles are removed each call to finalize() is functionally independent though the seen map is shared\n        const finalized = JSON.parse(JSON.stringify(result));\n        Object.defineProperty(finalized, \"~standard\", {\n            value: {\n                ...schema[\"~standard\"],\n                jsonSchema: {\n                    input: createStandardJSONSchemaMethod(schema, \"input\", ctx.processors),\n                    output: createStandardJSONSchemaMethod(schema, \"output\", ctx.processors),\n                },\n            },\n            enumerable: false,\n            writable: false,\n        });\n        return finalized;\n    }\n    catch (_err) {\n        throw new Error(\"Error converting schema to JSON.\");\n    }\n}", True, True, value_114, True)
        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_117 = local_t2p_l1122_b3c1f89f72_12
        value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117, True)
        value_119 = _Cell(value_118)
        value_120 = local_t2p_l1113_b2a2107126_0
        value_121 = _Cell(value_120)
        value_122 = _Vector([value_119, value_121], 2)
        local_t2p_l1132_4570ac54ee_122 = _Cell(value_122)
        value_124 = local_t2p_l1132_4570ac54ee_122
        value_125 = value_124
        value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_115, value_116, value_125, "finalize", True, True)
        return value_126
        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_127
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009, unit_73e301235121, unit_c6a7479416f5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_0 as unit_c6a7479416f5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd7f913009 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f, invoke, clone, state._function_code(unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:2563", "processSchema", 2.0, "function processSchema(schema, ctx, _params = { path: [], schemaPath: [] }) {\n    var _a;\n    const def = schema._zod.def;\n    // check for schema in seens\n    const seen = ctx.seen.get(schema);\n    if (seen) {\n        seen.count++;\n        // check if cycle\n        const isCycle = _params.schemaPath.includes(schema);\n        if (isCycle) {\n            seen.cycle = _params.path;\n        }\n        return seen.schema;\n    }\n    // initialize\n    const result = { schema: {}, count: 1, cycle: undefined, path: _params.path };\n    ctx.seen.set(schema, result);\n    ctx.sharedDefsExtractedFor = undefined;\n    ctx.sharedEmitDoneFor = undefined;\n    // custom method overrides default behavior\n    const overrideSchema = schema._zod.toJSONSchema?.();\n    if (overrideSchema) {\n        result.schema = overrideSchema;\n    }\n    else {\n        const params = {\n            ..._params,\n            schemaPath: [..._params.schemaPath, schema],\n            path: _params.path,\n        };\n        if (schema._zod.processJSONSchema) {\n            schema._zod.processJSONSchema(ctx, result.schema, params);\n        }\n        else {\n            const _json = result.schema;\n            const processor = ctx.processors[def.type];\n            if (!processor) {\n                throw new Error(`[toJSONSchema]: Non-representable type encountered: ${def.type}`);\n            }\n            processor(schema, ctx, _json, params);\n        }\n        const parent = schema._zod.parent;\n        if (parent) {\n            // Also set ref if processor didn't (for inheritance)\n            if (!result.ref)\n                result.ref = parent;\n            processSchema(parent, ctx, params);\n            ctx.seen.get(parent).isParent = true;\n        }\n    }\n    // metadata\n    const meta = ctx.metadataRegistry.get(schema);\n    if (meta)\n        assignProps(result.schema, meta);\n    if (ctx.io === \"input\" && isTransforming(schema)) {\n        // examples/defaults only apply to output type of pipe\n        delete result.schema.examples;\n        delete result.schema.default;\n    }\n    // set prefault as default\n    if (ctx.io === \"input\" && \"_prefault\" in result.schema)\n        (_a = result.schema).default ?? (_a.default = result.schema._prefault);\n    delete result.schema._prefault;\n    // pulling fresh from ctx.seen in case it was overwritten\n    const _result = ctx.seen.get(schema);\n    return _result.schema;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e0ba12ab0e = False
def fn____npm_cache_packages_e149b34141797f1bdf_e0ba12ab0e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e0ba12ab0e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e0ba12ab0e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e0ba12ab0e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e0ba12ab0e = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "createToJSONSchemaMethod", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
