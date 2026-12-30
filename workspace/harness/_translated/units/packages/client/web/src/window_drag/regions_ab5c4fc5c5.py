# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_web_src_window_drag_regi_881f1bbf2c = False
def fn_packages_client_web_src_window_drag_regi_881f1bbf2c(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l6_67104717c4_5, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_regi_881f1bbf2c"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
        local_t2p_l5_b0cb50bf84_4 = local_t2p_l5_b0cb50bf84_4._value if not local_t2p_l5_b0cb50bf84_4._state else local_t2p_l5_b0cb50bf84_4.get()
        local_t2p_l6_67104717c4_5 = local_t2p_l6_67104717c4_5._value if not local_t2p_l6_67104717c4_5._state else local_t2p_l6_67104717c4_5.get()
    global _linked_fn_packages_client_web_src_window_drag_regi_881f1bbf2c, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_web_src_window_drag_regi_881f1bbf2c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_web_src_window_drag_regi_881f1bbf2c = True
    try:
        value_7 = local_t2p_l5_b0cb50bf84_4
        value_8 = local_t2p_l4_683efe3e44_3
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "x", True)
        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_7, value_9, "Ge", True)
        value_11 = value_10
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
        local_t2p_l7_cf2c831fd4_12 = _Cell(value_12)
        while True:
            value_14 = True
            if not value_14:
                break
            try:
                value_15 = local_t2p_l7_cf2c831fd4_12._value if not local_t2p_l7_cf2c831fd4_12._state else local_t2p_l7_cf2c831fd4_12.get()
                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_15, True)
                if value_16:
                    value_17 = local_t2p_l5_b0cb50bf84_4
                    value_18 = local_t2p_l4_683efe3e44_3
                    value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_18, "x", True)
                    value_20 = local_t2p_l4_683efe3e44_3
                    value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_20, "width", True)
                    value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_19, value_21, True)
                    value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_17, value_22, "Lt", True)
                    value_24 = value_23
                    value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
                    local_t2p_l7_cf2c831fd4_12._value = value_25
                    local_t2p_l7_cf2c831fd4_12._state = 0
                else:
                    raise _Break()
                value_26 = local_t2p_l7_cf2c831fd4_12._value if not local_t2p_l7_cf2c831fd4_12._state else local_t2p_l7_cf2c831fd4_12.get()
                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_26, True)
                if value_27:
                    value_28 = local_t2p_l6_67104717c4_5
                    value_29 = local_t2p_l4_683efe3e44_3
                    value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "y", True)
                    value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_28, value_30, "Ge", True)
                    value_32 = value_31
                    value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
                    local_t2p_l7_cf2c831fd4_12._value = value_33
                    local_t2p_l7_cf2c831fd4_12._state = 0
                else:
                    raise _Break()
                value_34 = local_t2p_l7_cf2c831fd4_12._value if not local_t2p_l7_cf2c831fd4_12._state else local_t2p_l7_cf2c831fd4_12.get()
                value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
                if value_35:
                    value_36 = local_t2p_l6_67104717c4_5
                    value_37 = local_t2p_l4_683efe3e44_3
                    value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "y", True)
                    value_39 = local_t2p_l4_683efe3e44_3
                    value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "height", True)
                    value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_38, value_40, True)
                    value_42 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_36, value_41, "Lt", True)
                    value_43 = value_42
                    value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
                    local_t2p_l7_cf2c831fd4_12._value = value_44
                    local_t2p_l7_cf2c831fd4_12._state = 0
                else:
                    raise _Break()
                raise _Break()
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_45 = local_t2p_l7_cf2c831fd4_12._value if not local_t2p_l7_cf2c831fd4_12._state else local_t2p_l7_cf2c831fd4_12.get()
        value_46 = value_45
        return value_46
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_47
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_regi_e40a5a9297 = False
def fn_packages_client_web_src_window_drag_regi_e40a5a9297(state, local_t2p_l8_73d7c64049_0, local_t2p_l9_48b1474cb7_1, local_t2p_l10_bfb1783f2d_2, local_t2p_l11_3de17e38ad_3, local_t2p_l12_ce5cecb714_4, local_t2p_l13_7c5e0b83ce_5, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_regi_e40a5a9297"
    if not _by_value:
        local_t2p_l11_3de17e38ad_3 = local_t2p_l11_3de17e38ad_3._value if not local_t2p_l11_3de17e38ad_3._state else local_t2p_l11_3de17e38ad_3.get()
        local_t2p_l12_ce5cecb714_4 = local_t2p_l12_ce5cecb714_4._value if not local_t2p_l12_ce5cecb714_4._state else local_t2p_l12_ce5cecb714_4.get()
        local_t2p_l13_7c5e0b83ce_5 = local_t2p_l13_7c5e0b83ce_5._value if not local_t2p_l13_7c5e0b83ce_5._state else local_t2p_l13_7c5e0b83ce_5.get()
    global _linked_fn_packages_client_web_src_window_drag_regi_e40a5a9297, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_regi_e40a5a9297:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_regi_e40a5a9297 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "draggable", True, True)
        local_t2p_l14_1e0578a88a_7 = value_7
        value_9 = local_t2p_l14_1e0578a88a_7
        value_10 = False
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_11, True)
        value_13 = local_t2p_l11_3de17e38ad_3
        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_13, True)
        local_t2p_l15_c11a0aeb31_14 = value_14
        value_16 = local_t2p_l15_c11a0aeb31_14
        value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_16, 0.0, True)
        local_t2p_l16_0ee134e0ea_17 = value_17
        value_19 = None
        try:
            try:
                while True:
                    value_21 = local_t2p_l16_0ee134e0ea_17
                    value_22 = value_21 >= 0.0
                    value_23 = value_22
                    if not value_23:
                        break
                    try:
                        def value_24():
                            nonlocal local_t2p_l11_3de17e38ad_3, local_t2p_l12_ce5cecb714_4, local_t2p_l13_7c5e0b83ce_5, local_t2p_l16_0ee134e0ea_17
                            value_25 = local_t2p_l15_c11a0aeb31_14
                            value_26 = local_t2p_l16_0ee134e0ea_17
                            value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_25, value_26, True)
                            local_t2p_l17_abcbcd630c_27 = value_27
                            def value_29():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn_packages_client_web_src_window_drag_regi_9055c5ff5c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_29()
                                return _Function(fn_packages_client_web_src_window_drag_regi_9055c5ff5c, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_9055c5ff5c), (state, ))
                            value_30 = value_29()
                            value_31 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_web_src_window_drag_regions_ts:2659", "containsPoint", 3.0, "", True, True, value_30, True)
                            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_33 = local_t2p_l17_abcbcd630c_27
                            value_34 = _Cell(value_33)
                            value_35 = local_t2p_l12_ce5cecb714_4
                            value_36 = _Cell(value_35)
                            value_37 = local_t2p_l13_7c5e0b83ce_5
                            value_38 = _Cell(value_37)
                            value_39 = _Vector([value_34, value_36, value_38], 3)
                            local_t2p_l18_8601e4b9fd_39 = _Cell(value_39)
                            value_41 = local_t2p_l18_8601e4b9fd_39
                            value_42 = value_41
                            value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_31, value_32, value_42, "containsPoint", True, True)
                            value_44 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_43, True)
                            if value_44:
                                value_45 = local_t2p_l17_abcbcd630c_27
                                value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, "draggable", True)
                                local_t2p_l19_4c1a73dcb3_46 = value_46
                                value_48 = local_t2p_l14_1e0578a88a_7
                                value_49 = local_t2p_l19_4c1a73dcb3_46
                                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_48, value_49, True)
                                value_51 = local_t2p_l19_4c1a73dcb3_46
                                value_52 = value_51
                                value_53 = value_52
                            else:
                                pass
                        value_24()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_54():
                            nonlocal local_t2p_l11_3de17e38ad_3, local_t2p_l12_ce5cecb714_4, local_t2p_l13_7c5e0b83ce_5, local_t2p_l16_0ee134e0ea_17
                            value_55 = local_t2p_l15_c11a0aeb31_14
                            value_56 = local_t2p_l16_0ee134e0ea_17
                            value_57 = value_56 + 1.0
                            value_58 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_55, value_57, True)
                            local_t2p_l16_0ee134e0ea_17 = value_58
                        value_54()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_20:
                if value_20.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l20_414de710bd_58 = _Cell(value_20.value)
                    value_60 = None
                    try:
                        try:
                            def value_62():
                                nonlocal local_t2p_l11_3de17e38ad_3, local_t2p_l12_ce5cecb714_4, local_t2p_l13_7c5e0b83ce_5, local_t2p_l16_0ee134e0ea_17
                                value_63 = local_t2p_l15_c11a0aeb31_14
                                value_64 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_63, True)
                            value_62()
                        except _Thrown as value_61:
                            if value_61.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l21_5df930dc86_64 = _Cell(value_61.value)
                            else:
                                raise
                    except BaseException as value_61:
                        value_60 = value_61
                    if not isinstance(value_60, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_60):
                                pass
                        except BaseException as value_61:
                            value_60 = value_61
                    if value_60 is not None:
                        raise value_60
                    value_66 = local_t2p_l20_414de710bd_58._value if not local_t2p_l20_414de710bd_58._state else local_t2p_l20_414de710bd_58.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_66, True)
                else:
                    raise
        except BaseException as value_20:
            value_19 = value_20
        if not isinstance(value_19, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_19):
                    value_67 = local_t2p_l15_c11a0aeb31_14
                    value_68 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_67, True)
            except BaseException as value_20:
                value_19 = value_20
        if value_19 is not None:
            raise value_19
        value_69 = local_t2p_l14_1e0578a88a_7
        value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69, True)
        raise _Return(value_70)
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_71)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_regi_368dd8d7ef = False
def fn_packages_client_web_src_window_drag_regi_368dd8d7ef(state) -> None:
    "Generated function: fn_packages_client_web_src_window_drag_regi_368dd8d7ef"
    global _linked_fn_packages_client_web_src_window_drag_regi_368dd8d7ef, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_regi_368dd8d7ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_regi_368dd8d7ef = True
    try:
        value_1 = state.global_packages_client_web_src_window_drag_regi_ec9b50165a
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = "data-window-drag"
        value_3 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2,))
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1, value_3, True)
        value_5 = state.global_packages_client_web_src_window_drag_regi_2954ff1ddc
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = "data-window-drag-recall"
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_6,))
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_5, value_7, True)
        value_9 = state.global_packages_client_web_src_window_drag_regi_98c8ef3e4d
        value_9 = value_9._value if not value_9._state else value_9.get()
        value_10 = "button"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = _Cell(value_11)
        value_13 = "a"
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
        value_15 = _Cell(value_14)
        value_16 = "input"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = _Cell(value_17)
        value_19 = "select"
        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
        value_21 = _Cell(value_20)
        value_22 = "textarea"
        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
        value_24 = _Cell(value_23)
        value_25 = "summary"
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        value_27 = _Cell(value_26)
        value_28 = "[contenteditable='true']"
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
        value_30 = _Cell(value_29)
        value_31 = "[tabindex]"
        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
        value_33 = _Cell(value_32)
        value_34 = "[role='dialog']"
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
        value_36 = _Cell(value_35)
        value_37 = "[role='alertdialog']"
        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
        value_39 = _Cell(value_38)
        value_40 = "[role='menu']"
        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
        value_42 = _Cell(value_41)
        value_43 = "[role='listbox']"
        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
        value_45 = _Cell(value_44)
        value_46 = "[role='tooltip']"
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
        value_48 = _Cell(value_47)
        value_49 = "[role='button']"
        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
        value_51 = _Cell(value_50)
        value_52 = "[role='link']"
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
        value_54 = _Cell(value_53)
        value_55 = "[role='tab']"
        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
        value_57 = _Cell(value_56)
        value_58 = "[role='menuitem']"
        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
        value_60 = _Cell(value_59)
        value_61 = "[role='menuitemcheckbox']"
        value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
        value_63 = _Cell(value_62)
        value_64 = "[role='menuitemradio']"
        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
        value_66 = _Cell(value_65)
        value_67 = "[role='option']"
        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
        value_69 = _Cell(value_68)
        value_70 = "[role='checkbox']"
        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
        value_72 = _Cell(value_71)
        value_73 = "[role='radio']"
        value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
        value_75 = _Cell(value_74)
        value_76 = "[role='switch']"
        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
        value_78 = _Cell(value_77)
        value_79 = "[role='slider']"
        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
        value_81 = _Cell(value_80)
        value_82 = "[role='combobox']"
        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
        value_84 = _Cell(value_83)
        value_85 = "[role='textbox']"
        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
        value_87 = _Cell(value_86)
        value_88 = _Vector([value_12, value_15, value_18, value_21, value_24, value_27, value_30, value_33, value_36, value_39, value_42, value_45, value_48, value_51, value_54, value_57, value_60, value_63, value_66, value_69, value_72, value_75, value_78, value_81, value_84, value_87], 26)
        local_t2p_l22_ac72df1520_88 = _Cell(value_88)
        value_90 = local_t2p_l22_ac72df1520_88
        value_91 = value_90
        value_92 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArrayNew_64670____2ea65cc3ef(state, value_91, True)
        local_t2p_l23_70c7383ef8_92 = value_92
        value_94 = local_t2p_l23_70c7383ef8_92
        value_95 = "join"
        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
        value_97 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_94, value_96, True)
        local_t2p_l24_80c640f929_97 = value_97
        value_99 = local_t2p_l23_70c7383ef8_92
        value_100 = local_t2p_l24_80c640f929_97
        value_101 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_99, value_100, True)
        local_t2p_l25_e68f9c066f_101 = value_101
        value_103 = local_t2p_l25_e68f9c066f_101
        value_104 = local_t2p_l23_70c7383ef8_92
        value_105 = local_t2p_l24_80c640f929_97
        value_106 = ", "
        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
        value_108 = _Cell(value_107)
        value_109 = _Vector([value_108], 1)
        local_t2p_l26_3953cfda15_109 = _Cell(value_109)
        value_111 = local_t2p_l26_3953cfda15_109
        value_112 = value_111
        value_113 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_103, value_104, value_105, value_112, True)
        value_114 = value_113
        value_115 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_114, True)
        value_116 = value_115
        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
        value_118 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_117, True)
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_window_drag_regi_8ec0af775a(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_8ec0af775a"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l27_bbe1d21ecf_1 = _Cell(value_1)
        value_3 = local_t2p_l27_bbe1d21ecf_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_regi_040e9fe13f = False
def fn_packages_client_web_src_window_drag_regi_040e9fe13f(state) -> None:
    "Generated function: fn_packages_client_web_src_window_drag_regi_040e9fe13f"
    global _linked_fn_packages_client_web_src_window_drag_regi_040e9fe13f, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_regi_040e9fe13f:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_regi_040e9fe13f = True
    try:
        value_1 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_1, True)
        value_3 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_3, True)
        value_5 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_5, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_regi_b3930ab59d = False
def fn_packages_client_web_src_window_drag_regi_b3930ab59d(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_b3930ab59d"
    global _linked_fn_packages_client_web_src_window_drag_regi_b3930ab59d, unit_5f1acd6a945c
    if not _linked_fn_packages_client_web_src_window_drag_regi_b3930ab59d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_packages_client_web_src_window_drag_regi_b3930ab59d = True
    try:
        value_1 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_packages_client_web_src_window_drag_regi_8212624f36(state)
            def clone():
                return value_2()
            return _Function(fn_packages_client_web_src_window_drag_regi_8212624f36, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_8212624f36), (state, ))
        value_3 = value_2()
        value_4 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "DRAG_MARK", value_1, "DRAG_MARK_1044", value_3, True)
        value_5 = _Cell(value_4)
        value_6 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1
        value_6 = value_6._value if not value_6._state else value_6.get()
        def value_7():
            def invoke():
                return fn_packages_client_web_src_window_drag_regi_a4123c458d(state)
            def clone():
                return value_7()
            return _Function(fn_packages_client_web_src_window_drag_regi_a4123c458d, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_a4123c458d), (state, ))
        value_8 = value_7()
        value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "RECALL_MARK", value_6, "RECALL_MARK_1413", value_8, True)
        value_10 = _Cell(value_9)
        value_11 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1
        value_11 = value_11._value if not value_11._state else value_11.get()
        def value_12():
            def invoke():
                return fn_packages_client_web_src_window_drag_regi_8abe90e8ff(state)
            def clone():
                return value_12()
            return _Function(fn_packages_client_web_src_window_drag_regi_8abe90e8ff, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_8abe90e8ff), (state, ))
        value_13 = value_12()
        value_14 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, "INTERACTIVE_SELECTOR", value_11, "INTERACTIVE_SELECTOR_1821", value_13, True)
        value_15 = _Cell(value_14)
        value_16 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1
        value_16 = value_16._value if not value_16._state else value_16.get()
        def value_17():
            def invoke():
                return fn_packages_client_web_src_window_drag_regi_4e9bfc4837(state)
            def clone():
                return value_17()
            return _Function(fn_packages_client_web_src_window_drag_regi_4e9bfc4837, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_4e9bfc4837), (state, ))
        value_18 = value_17()
        value_19 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "containsPoint", value_16, "containsPoint_2659", value_18, True)
        value_20 = _Cell(value_19)
        value_21 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1
        value_21 = value_21._value if not value_21._state else value_21.get()
        def value_22():
            def invoke():
                return fn_packages_client_web_src_window_drag_regi_36b9039071(state)
            def clone():
                return value_22()
            return _Function(fn_packages_client_web_src_window_drag_regi_36b9039071, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_36b9039071), (state, ))
        value_23 = value_22()
        value_24 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, "isDraggableAt", value_21, "isDraggableAt_3172", value_23, True)
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_5, value_10, value_15, value_20, value_25], 5)
        local_t2p_l28_fa5f01525c_26 = _Cell(value_26)
        value_28 = local_t2p_l28_fa5f01525c_26
        return value_28
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_window_drag_regi_c82e27a9c6(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_c82e27a9c6"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l29_4c5d1997b2_1 = _Cell(value_1)
        value_3 = local_t2p_l29_4c5d1997b2_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_regi_9055c5ff5c = False
def fn_packages_client_web_src_window_drag_regi_9055c5ff5c(state, local_t2p_l30_f4b3324412_0, local_t2p_l31_c45a39a612_1, local_t2p_l32_adacdc6612_2, local_t2p_l33_2273933e52_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_regi_9055c5ff5c"
    if not _by_value:
        local_t2p_l30_f4b3324412_0 = local_t2p_l30_f4b3324412_0._value if not local_t2p_l30_f4b3324412_0._state else local_t2p_l30_f4b3324412_0.get()
        local_t2p_l31_c45a39a612_1 = local_t2p_l31_c45a39a612_1._value if not local_t2p_l31_c45a39a612_1._state else local_t2p_l31_c45a39a612_1.get()
        local_t2p_l33_2273933e52_3 = local_t2p_l33_2273933e52_3._value if not local_t2p_l33_2273933e52_3._state else local_t2p_l33_2273933e52_3.get()
    global _linked_fn_packages_client_web_src_window_drag_regi_9055c5ff5c, unit_51fda80c043a
    if not _linked_fn_packages_client_web_src_window_drag_regi_9055c5ff5c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_web_src_window_drag_regi_9055c5ff5c = True
    try:
        value_5 = local_t2p_l31_c45a39a612_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l33_2273933e52_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l30_f4b3324412_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l33_2273933e52_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l33_2273933e52_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l33_2273933e52_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = fn_packages_client_web_src_window_drag_regi_881f1bbf2c(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

def fn_packages_client_web_src_window_drag_regi_fb6161a583(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_fb6161a583"
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn_packages_client_web_src_window_drag_regi_8212624f36(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_8212624f36"
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_window_drag_regi_ec9b50165a
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn_packages_client_web_src_window_drag_regi_a4123c458d(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_a4123c458d"
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_window_drag_regi_2954ff1ddc
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

def fn_packages_client_web_src_window_drag_regi_8abe90e8ff(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_8abe90e8ff"
    _leaf_result = None
    value_1 = state.global_packages_client_web_src_window_drag_regi_98c8ef3e4d
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn_packages_client_web_src_window_drag_regi_4e9bfc4837 = False
def fn_packages_client_web_src_window_drag_regi_4e9bfc4837(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_4e9bfc4837"
    global _linked_fn_packages_client_web_src_window_drag_regi_4e9bfc4837, unit_73e301235121
    if not _linked_fn_packages_client_web_src_window_drag_regi_4e9bfc4837:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_packages_client_web_src_window_drag_regi_4e9bfc4837 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_packages_client_web_src_window_drag_regi_9055c5ff5c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_packages_client_web_src_window_drag_regi_9055c5ff5c, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_9055c5ff5c), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_web_src_window_drag_regions_ts:2659", "containsPoint", 3.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_regi_417c168d8c = False
def fn_packages_client_web_src_window_drag_regi_417c168d8c(state, local_t2p_l34_ff37ecc8ca_0, local_t2p_l35_b2aa569bbd_1, local_t2p_l36_817f2a98e4_2, local_t2p_l37_91a9f6584d_3, _by_value=False):
    "Generated function: fn_packages_client_web_src_window_drag_regi_417c168d8c"
    if not _by_value:
        local_t2p_l34_ff37ecc8ca_0 = local_t2p_l34_ff37ecc8ca_0._value if not local_t2p_l34_ff37ecc8ca_0._state else local_t2p_l34_ff37ecc8ca_0.get()
        local_t2p_l35_b2aa569bbd_1 = local_t2p_l35_b2aa569bbd_1._value if not local_t2p_l35_b2aa569bbd_1._state else local_t2p_l35_b2aa569bbd_1.get()
        local_t2p_l37_91a9f6584d_3 = local_t2p_l37_91a9f6584d_3._value if not local_t2p_l37_91a9f6584d_3._state else local_t2p_l37_91a9f6584d_3.get()
    global _linked_fn_packages_client_web_src_window_drag_regi_417c168d8c, unit_51fda80c043a
    if not _linked_fn_packages_client_web_src_window_drag_regi_417c168d8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_web_src_window_drag_regi_417c168d8c = True
    try:
        value_5 = local_t2p_l35_b2aa569bbd_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l37_91a9f6584d_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l34_ff37ecc8ca_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l37_91a9f6584d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l37_91a9f6584d_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = local_t2p_l37_91a9f6584d_3
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 2.0, True)
        value_17 = fn_packages_client_web_src_window_drag_regi_e40a5a9297(state, value_6, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_regi_36b9039071 = False
def fn_packages_client_web_src_window_drag_regi_36b9039071(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_36b9039071"
    global _linked_fn_packages_client_web_src_window_drag_regi_36b9039071, unit_73e301235121
    if not _linked_fn_packages_client_web_src_window_drag_regi_36b9039071:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_packages_client_web_src_window_drag_regi_36b9039071 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return fn_packages_client_web_src_window_drag_regi_417c168d8c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(fn_packages_client_web_src_window_drag_regi_417c168d8c, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_417c168d8c), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_web_src_window_drag_regions_ts:3172", "isDraggableAt", 3.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_regi_118b141a05 = False
def fn_packages_client_web_src_window_drag_regi_118b141a05(state) -> None:
    "Generated function: fn_packages_client_web_src_window_drag_regi_118b141a05"
    global _linked_fn_packages_client_web_src_window_drag_regi_118b141a05, unit_5f1acd6a945c, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_regi_118b141a05:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_regi_118b141a05 = True
    try:
        value_1 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return fn_packages_client_web_src_window_drag_regi_8ec0af775a(state)
            def clone():
                return value_2()
            return _Function(fn_packages_client_web_src_window_drag_regi_8ec0af775a, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_8ec0af775a), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return fn_packages_client_web_src_window_drag_regi_368dd8d7ef(state)
            def clone():
                return value_4()
            return _Function(fn_packages_client_web_src_window_drag_regi_368dd8d7ef, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_368dd8d7ef), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return fn_packages_client_web_src_window_drag_regi_b3930ab59d(state)
            def clone():
                return value_8()
            return _Function(fn_packages_client_web_src_window_drag_regi_b3930ab59d, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_b3930ab59d), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return fn_packages_client_web_src_window_drag_regi_c82e27a9c6(state)
            def clone():
                return value_10()
            return _Function(fn_packages_client_web_src_window_drag_regi_c82e27a9c6, invoke, clone, state._function_code(fn_packages_client_web_src_window_drag_regi_c82e27a9c6), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        value_13 = state.global_packages_client_web_src_window_drag_regi_bba796d2d1
        value_13 = value_13._value if not value_13._state else value_13.get()
        value_14 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_13, "packages/client/web/src/window-drag/regions.ts", True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_regi_8673e64fd1 = False
def fn_packages_client_web_src_window_drag_regi_8673e64fd1(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_8673e64fd1"
    global _linked_fn_packages_client_web_src_window_drag_regi_8673e64fd1, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_regi_8673e64fd1:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_regi_8673e64fd1 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "DRAG_MARK", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_regi_3923a20b90 = False
def fn_packages_client_web_src_window_drag_regi_3923a20b90(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_3923a20b90"
    global _linked_fn_packages_client_web_src_window_drag_regi_3923a20b90, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_regi_3923a20b90:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_regi_3923a20b90 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "RECALL_MARK", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_regi_ece40384d1 = False
def fn_packages_client_web_src_window_drag_regi_ece40384d1(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_ece40384d1"
    global _linked_fn_packages_client_web_src_window_drag_regi_ece40384d1, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_regi_ece40384d1:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_regi_ece40384d1 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "INTERACTIVE_SELECTOR", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_web_src_window_drag_regi_1dc30e9e02 = False
def fn_packages_client_web_src_window_drag_regi_1dc30e9e02(state):
    "Generated function: fn_packages_client_web_src_window_drag_regi_1dc30e9e02"
    global _linked_fn_packages_client_web_src_window_drag_regi_1dc30e9e02, unit_fa6768f26563
    if not _linked_fn_packages_client_web_src_window_drag_regi_1dc30e9e02:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_web_src_window_drag_regi_1dc30e9e02 = True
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

def fn_packages_client_web_src_window_drag_regi_8bdf8fe051(state) -> None:
    "Generated function: fn_packages_client_web_src_window_drag_regi_8bdf8fe051"
    try:
        value_1 = fn_packages_client_web_src_window_drag_regi_118b141a05(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
