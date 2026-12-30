# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_notif_6baa841d6d = False
def fn_packages_client_store_lib_index_js_notif_6baa841d6d(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l6_67104717c4_5, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_notif_6baa841d6d"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
        local_t2p_l5_b0cb50bf84_4 = local_t2p_l5_b0cb50bf84_4._value if not local_t2p_l5_b0cb50bf84_4._state else local_t2p_l5_b0cb50bf84_4.get()
        local_t2p_l6_67104717c4_5 = local_t2p_l6_67104717c4_5._value if not local_t2p_l6_67104717c4_5._state else local_t2p_l6_67104717c4_5.get()
    global _linked_fn_packages_client_store_lib_index_js_notif_6baa841d6d, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn_packages_client_store_lib_index_js_notif_6baa841d6d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_packages_client_store_lib_index_js_notif_6baa841d6d = True
    try:
        value_7 = _Vector([], 0)
        local_t2p_l7_cf2c831fd4_7 = _Cell(value_7)
        value_9 = local_t2p_l7_cf2c831fd4_7
        value_10 = local_t2p_l4_683efe3e44_3
        value_11 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_9, value_10, True)
        value_12 = local_t2p_l7_cf2c831fd4_7
        value_13 = value_12
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_13, True)
        value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_14, True)
        local_t2p_l8_73d7c64049_15 = value_15
        value_17 = local_t2p_l8_73d7c64049_15
        value_18 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_17, 0.0, True)
        local_t2p_l9_48b1474cb7_18 = value_18
        value_20 = None
        try:
            try:
                while True:
                    value_22 = local_t2p_l9_48b1474cb7_18
                    value_23 = value_22 >= 0.0
                    value_24 = value_23
                    if not value_24:
                        break
                    try:
                        def value_25():
                            nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l6_67104717c4_5, local_t2p_l9_48b1474cb7_18
                            value_26 = local_t2p_l8_73d7c64049_15
                            value_27 = local_t2p_l9_48b1474cb7_18
                            value_28 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_26, value_27, True)
                            local_t2p_l10_bfb1783f2d_28 = value_28
                            value_30 = None
                            try:
                                try:
                                    value_32 = local_t2p_l10_bfb1783f2d_28
                                    value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    value_34 = _Vector([], 0)
                                    local_t2p_l11_3de17e38ad_34 = _Cell(value_34)
                                    value_36 = local_t2p_l11_3de17e38ad_34
                                    value_37 = local_t2p_l6_67104717c4_5
                                    value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsSpreadInto_290131____204991c9a2(state, value_36, value_37, True)
                                    value_39 = local_t2p_l11_3de17e38ad_34
                                    value_40 = value_39
                                    value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_32, value_33, value_40, "listener", True, True)
                                except _Thrown as value_31:
                                    if value_31.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l12_ce5cecb714_41 = _Cell(value_31.value)
                                        value_43 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "console", True, True)
                                        local_t2p_l13_7c5e0b83ce_43 = value_43
                                        value_45 = local_t2p_l13_7c5e0b83ce_43
                                        value_46 = "error"
                                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                                        value_48 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_45, value_47, True)
                                        local_t2p_l14_1e0578a88a_48 = value_48
                                        value_50 = local_t2p_l13_7c5e0b83ce_43
                                        value_51 = local_t2p_l14_1e0578a88a_48
                                        value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_50, value_51, True)
                                        local_t2p_l15_c11a0aeb31_52 = value_52
                                        value_54 = local_t2p_l15_c11a0aeb31_52
                                        value_55 = local_t2p_l13_7c5e0b83ce_43
                                        value_56 = local_t2p_l14_1e0578a88a_48
                                        value_57 = ""
                                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                                        value_59 = local_t2p_l5_b0cb50bf84_4
                                        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_59, True)
                                        value_61 = " subscriber failed:"
                                        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                                        value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_60, value_62, True)
                                        value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_58, value_63, True)
                                        value_65 = _Cell(value_64)
                                        value_66 = local_t2p_l12_ce5cecb714_41._value if not local_t2p_l12_ce5cecb714_41._state else local_t2p_l12_ce5cecb714_41.get()
                                        value_67 = _Cell(value_66)
                                        value_68 = _Vector([value_65, value_67], 2)
                                        local_t2p_l16_0ee134e0ea_68 = _Cell(value_68)
                                        value_70 = local_t2p_l16_0ee134e0ea_68
                                        value_71 = value_70
                                        value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_54, value_55, value_56, value_71, True)
                                        value_73 = value_72
                                    else:
                                        raise
                            except BaseException as value_31:
                                value_30 = value_31
                            if not isinstance(value_30, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_30):
                                        pass
                                except BaseException as value_31:
                                    value_30 = value_31
                            if value_30 is not None:
                                raise value_30
                        value_25()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_74():
                            nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l6_67104717c4_5, local_t2p_l9_48b1474cb7_18
                            value_75 = local_t2p_l8_73d7c64049_15
                            value_76 = local_t2p_l9_48b1474cb7_18
                            value_77 = value_76 + 1.0
                            value_78 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_75, value_77, True)
                            local_t2p_l9_48b1474cb7_18 = value_78
                        value_74()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_21:
                if value_21.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l17_abcbcd630c_78 = _Cell(value_21.value)
                    value_80 = None
                    try:
                        try:
                            def value_82():
                                nonlocal local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l6_67104717c4_5, local_t2p_l9_48b1474cb7_18
                                value_83 = local_t2p_l8_73d7c64049_15
                                value_84 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_83, True)
                            value_82()
                        except _Thrown as value_81:
                            if value_81.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l18_8601e4b9fd_84 = _Cell(value_81.value)
                            else:
                                raise
                    except BaseException as value_81:
                        value_80 = value_81
                    if not isinstance(value_80, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_80):
                                pass
                        except BaseException as value_81:
                            value_80 = value_81
                    if value_80 is not None:
                        raise value_80
                    value_86 = local_t2p_l17_abcbcd630c_78._value if not local_t2p_l17_abcbcd630c_78._state else local_t2p_l17_abcbcd630c_78.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_86, True)
                else:
                    raise
        except BaseException as value_21:
            value_20 = value_21
        if not isinstance(value_20, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_20):
                    value_87 = local_t2p_l8_73d7c64049_15
                    value_88 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_87, True)
            except BaseException as value_21:
                value_20 = value_21
        if value_20 is not None:
            raise value_20
        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_89)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_rafBa_f994ec54b8 = False
def fn_packages_client_store_lib_index_js_rafBa_f994ec54b8(state, local_t2p_l100_b145b592de_0, local_t2p_l101_11840e347f_1, local_t2p_l102_cfdbf1cea5_2, local_t2p_l103_c6600a5705_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_rafBa_f994ec54b8"
    if not _by_value:
        local_t2p_l103_c6600a5705_3 = local_t2p_l103_c6600a5705_3._value if not local_t2p_l103_c6600a5705_3._state else local_t2p_l103_c6600a5705_3.get()
    global _linked_fn_packages_client_store_lib_index_js_rafBa_f994ec54b8, unit_49228ae20139, unit_5f3e1c5488dd, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563, unit_ffed12fb0b28
    if not _linked_fn_packages_client_store_lib_index_js_rafBa_f994ec54b8:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_d as unit_49228ae20139
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_a as unit_5f3e1c5488dd
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_f as unit_ffed12fb0b28
        _linked_fn_packages_client_store_lib_index_js_rafBa_f994ec54b8 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "schedule", False, True)
        local_t2p_l104_7e36effbcb_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "scheduled", True, True)
        local_t2p_l105_94afa48e74_7 = value_7
        value_9 = local_t2p_l104_7e36effbcb_5
        value_10 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, "requestAnimationFrame", True, True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
        value_13 = "function"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_12, value_14, True)
        value_16 = value_15
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_17, True)
        if value_18:
            def value_20():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_5f3e1c5488dd.fn_packages_client_store_lib_index_js_t2p_c_c3bf37b63f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_20()
                return _Function(unit_5f3e1c5488dd.fn_packages_client_store_lib_index_js_t2p_c_c3bf37b63f, invoke, clone, state._function_code(unit_5f3e1c5488dd.fn_packages_client_store_lib_index_js_t2p_c_c3bf37b63f), (state, ))
            value_21 = value_20()
            value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(fn) => {\n\t\trequestAnimationFrame(() => {\n\t\t\tfn();\n\t\t});\n\t}", False, True, value_21, True)
            value_19 = value_22
        else:
            def value_23():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_c_1cc0825600(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_23()
                return _Function(unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_c_1cc0825600, invoke, clone, state._function_code(unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_c_1cc0825600), (state, ))
            value_24 = value_23()
            value_25 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(fn) => {\n\t\tqueueMicrotask(fn);\n\t}", False, True, value_24, True)
            value_19 = value_25
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_19, True)
        value_27 = local_t2p_l105_94afa48e74_7
        value_28 = False
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_27, value_29, True)
        value_31 = local_t2p_l103_c6600a5705_3
        value_32 = _Cell(value_31)
        value_33 = local_t2p_l104_7e36effbcb_5
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l105_94afa48e74_7
        value_36 = _Cell(value_35)
        def value_37(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_af9f1fb326(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_38 = capture0._value if not capture0._state else capture0.get()
                value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                value_40 = _Cell(value_39)
                value_41 = capture1._value if not capture1._state else capture1.get()
                value_42 = _Cell(value_41)
                value_43 = capture2._value if not capture2._state else capture2.get()
                value_44 = _Cell(value_43)
                return value_37(value_40, value_42, value_44)
            return _Function(unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_af9f1fb326, invoke, clone, state._function_code(unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_c_af9f1fb326), (state, capture0, capture1, capture2,))
        value_45 = value_37(value_32, value_34, value_36)
        value_46 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => {\n\t\tif (scheduled) return;\n\t\tscheduled = true;\n\t\tschedule(() => {\n\t\t\tscheduled = false;\n\t\t\tnotify();\n\t\t});\n\t}", False, True, value_45, True)
        return value_46
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_47
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_0d552a0c15 = False
def fn_packages_client_store_lib_index_js_t2p_f_0d552a0c15(state, local_t2p_l218_d0778f7314_0, local_t2p_l219_02df5149c4_1, local_t2p_l220_e44eb8cb0e_2, local_t2p_l221_d6c300ab65_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_0d552a0c15"
    if not _by_value:
        local_t2p_l221_d6c300ab65_3 = local_t2p_l221_d6c300ab65_3._value if not local_t2p_l221_d6c300ab65_3._state else local_t2p_l221_d6c300ab65_3.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_0d552a0c15, unit_8503b917afb1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_0d552a0c15:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_7 as unit_8503b917afb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_0d552a0c15 = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "requestAnimationFrame", True, True)
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = local_t2p_l221_d6c300ab65_3
        value_8 = _Cell(value_7)
        def value_9(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_9e1a64b8cc(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _storage._copy_e18b50ad06c684(value_10, True)
                value_12 = _Cell(value_11)
                return value_9(value_12)
            return _Function(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_9e1a64b8cc, invoke, clone, state._function_code(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_9e1a64b8cc), (state, capture0,))
        value_13 = value_9(value_8)
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "() => {\n\t\t\tfn();\n\t\t}", False, True, value_13, True)
        value_15 = _Cell(value_14)
        value_16 = _Vector([value_15], 1)
        local_t2p_l222_6f0d581dde_16 = _Cell(value_16)
        value_18 = local_t2p_l222_6f0d581dde_16
        value_19 = value_18
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_19, "requestAnimationFrame", True, True)
        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_21
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_9bdd51fc0f = False
def fn_packages_client_store_lib_index_js_t2p_c_9bdd51fc0f(state, local_t2p_l559_2c535902bc_0, local_t2p_l560_5d6fc149fa_1, local_t2p_l561_b018810c9d_2, local_t2p_l562_5ff29ab6b7_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_9bdd51fc0f"
    if not _by_value:
        local_t2p_l559_2c535902bc_0 = local_t2p_l559_2c535902bc_0._value if not local_t2p_l559_2c535902bc_0._state else local_t2p_l559_2c535902bc_0.get()
        local_t2p_l560_5d6fc149fa_1 = local_t2p_l560_5d6fc149fa_1._value if not local_t2p_l560_5d6fc149fa_1._state else local_t2p_l560_5d6fc149fa_1.get()
        local_t2p_l562_5ff29ab6b7_3 = local_t2p_l562_5ff29ab6b7_3._value if not local_t2p_l562_5ff29ab6b7_3._state else local_t2p_l562_5ff29ab6b7_3.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_9bdd51fc0f, unit_0512a5b21d7f
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_9bdd51fc0f:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_9 as unit_0512a5b21d7f
        _linked_fn_packages_client_store_lib_index_js_t2p_c_9bdd51fc0f = True
    try:
        value_5 = local_t2p_l562_5ff29ab6b7_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l559_2c535902bc_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l560_5d6fc149fa_1
        value_10 = _Cell(value_9)
        value_11 = unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_f_c5bdd44344(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js__init_e4f05cdf4a = False
def fn_packages_client_store_lib_index_js__init_e4f05cdf4a(state) -> None:
    "Generated function: fn_packages_client_store_lib_index_js__init_e4f05cdf4a"
    global _linked_fn_packages_client_store_lib_index_js__init_e4f05cdf4a, unit_150b0a3505e0, unit_5effed955642, unit_5f1acd6a945c, unit_8503b917afb1, unit_fa6768f26563, unit_ffed12fb0b28
    if not _linked_fn_packages_client_store_lib_index_js__init_e4f05cdf4a:
        from harness._translated.units.packages.client.store.lib import index_80d77dc70a as unit_150b0a3505e0
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_e as unit_5effed955642
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_7 as unit_8503b917afb1
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_f as unit_ffed12fb0b28
        _linked_fn_packages_client_store_lib_index_js__init_e4f05cdf4a = True
    try:
        value_1 = state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_m_d0870411f5(state)
            def clone():
                return value_2()
            return _Function(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_m_d0870411f5, invoke, clone, state._function_code(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_m_d0870411f5), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_m_3d8d9e1d04(state)
            def clone():
                return value_4()
            return _Function(unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_m_3d8d9e1d04, invoke, clone, state._function_code(unit_ffed12fb0b28.fn_packages_client_store_lib_index_js_t2p_m_3d8d9e1d04), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_packages_client_store_lib_index_js_t2p_m_7d094b72ab
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_5effed955642.fn_packages_client_store_lib_index_js_t2p_m_a3d62d9b21(state)
            def clone():
                return value_8()
            return _Function(unit_5effed955642.fn_packages_client_store_lib_index_js_t2p_m_a3d62d9b21, invoke, clone, state._function_code(unit_5effed955642.fn_packages_client_store_lib_index_js_t2p_m_a3d62d9b21), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_m_74dee2c1ed(state)
            def clone():
                return value_10()
            return _Function(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_m_74dee2c1ed, invoke, clone, state._function_code(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_m_74dee2c1ed), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_m_d836d6bb4f = False
def fn_packages_client_store_lib_index_js_t2p_m_d836d6bb4f(state):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_m_d836d6bb4f"
    global _linked_fn_packages_client_store_lib_index_js_t2p_m_d836d6bb4f, unit_fa6768f26563
    if not _linked_fn_packages_client_store_lib_index_js_t2p_m_d836d6bb4f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_store_lib_index_js_t2p_m_d836d6bb4f = True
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
