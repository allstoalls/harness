# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_preload_apps_desktop_src_preload_wel_81d78d69b1 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_81d78d69b1(state) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_81d78d69b1"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_81d78d69b1, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_be1e21d1ef0d, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_81d78d69b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_81d78d69b1 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_preload_apps_desktop_src_preload_wel_f55d2be1b7.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = _Cell("locale")
                _roots.operands[-1].append(value_3)
                value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_2, value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("undefined")
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(True)
                _roots.operands[-1].append(value_7)
                value_8 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_6, value_7)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsStrictEqual_89845____6b50f597d0(state, value_5, value_9)
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_11,))
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_13)
                if value_14:
                    with _roots.heap.statement_context:
                        value_15 = _Cell("Error")
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(True)
                        _roots.operands[-1].append(value_16)
                        value_17 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_15, value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        with _roots.heap.scope_context:
                            try:
                                value_19 = "desktop welcome: missing window locale"
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_19,))
                                value_21 = _Cell(value_20)
                                value_22 = _Vector([value_21], 1)
                                local_t2p_l19781_8ca5a121ef_22 = _roots.bind(_Cell(value_22))
                            finally:
                                _roots.heap.poll()
                            value_24 = _roots.keep(local_t2p_l19781_8ca5a121ef_22)
                            value_25 = _roots.keep(value_24)
                        value_26 = _Cell(value_25)
                        _roots.operands[-1].append(value_26)
                        value_27 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_18, value_26)
                        _roots.operands[-1].append(value_27)
                        raise _Thrown("_exception_37f69ecb266d05", value_27, True)
                else:
                    pass
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_47d6dd9e99 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_47d6dd9e99(state) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_47d6dd9e99"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_47d6dd9e99, unit_232313f05355, unit_41a0f735a912, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_47d6dd9e99:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_47d6dd9e99 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_1 = _Cell("contextBridge")
                        _roots.operands[-1].append(value_1)
                        value_2 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e(state, value_1)
                        _roots.operands[-1].append(value_2)
                        local_t2p_l19782_00e87f8aef_2 = _roots.bind(_Cell(value_2))
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l19782_00e87f8aef_2.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _storage._copy_37f69ecb266d05(value_4, False)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _roots.operands[-1].append(value_6)
                        value_7 = "exposeInMainWorld"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_7,))
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_6, value_9)
                        _roots.operands[-1].append(value_10)
                        local_t2p_l19783_97181f9347_10 = _roots.bind(_Cell(value_10))
                    with _roots.heap.statement_context:
                        value_12 = local_t2p_l19782_00e87f8aef_2.get()
                        _roots.operands[-1].append(value_12)
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = local_t2p_l19783_97181f9347_10.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_14, value_17)
                        _roots.operands[-1].append(value_18)
                        local_t2p_l19784_d97a448694_18 = _roots.bind(_Cell(value_18))
                    value_20 = local_t2p_l19784_d97a448694_18.get()
                    _roots.operands[-1].append(value_20)
                    value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                    _roots.operands[-1].append(value_21)
                    value_22 = _Cell(value_21)
                    _roots.operands[-1].append(value_22)
                    value_23 = local_t2p_l19782_00e87f8aef_2.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = local_t2p_l19783_97181f9347_10.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_29 = "dshWelcome"
                            value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_29,))
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = state.global_t2p_preload_apps_desktop_src_preload_wel_2ca8d52a60.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell("api")
                            _roots.operands[-1].append(value_34)
                            value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_33, value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _roots.keep(_Vector([value_31, value_36], 2))
                            local_t2p_l19785_173a862603_37 = _roots.bind(_Cell(value_37))
                        value_39 = _roots.keep(local_t2p_l19785_173a862603_37)
                        value_40 = _roots.keep(value_39)
                    value_41 = _Cell(value_40)
                    _roots.operands[-1].append(value_41)
                    value_42 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_22, value_25, value_28, value_41)
                    _roots.operands[-1].append(value_42)
                    value_43 = _roots.keep(value_42)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_fb8b0c60eb = False
def fn_t2p_preload_apps_desktop_src_preload_wel_fb8b0c60eb(state) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_fb8b0c60eb"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_fb8b0c60eb, unit_17fdcceac925, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_8bbb157562b1, unit_be1e21d1ef0d, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_fb8b0c60eb:
        from harness._translated.units.apps.desktop.src import locale_5a72da9f25 as unit_17fdcceac925
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_fb8b0c60eb = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_preload_apps_desktop_src_preload_wel_94c10ba9ca.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = "--dsh-welcome-locale="
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_3,))
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_2, value_5)
            with _roots.heap.statement_context:
                value_7 = state.global_t2p_preload_apps_desktop_src_preload_wel_f55d2be1b7.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_9 = _Cell("process")
                                _roots.operands[-1].append(value_9)
                                value_10 = _Cell(True)
                                _roots.operands[-1].append(value_10)
                                value_11 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_9, value_10)
                                _roots.operands[-1].append(value_11)
                                value_12 = _Cell(value_11)
                                _roots.operands[-1].append(value_12)
                                value_13 = _Cell("argv")
                                _roots.operands[-1].append(value_13)
                                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_12, value_13)
                                _roots.operands[-1].append(value_14)
                                local_t2p_l19786_7ffb36f675_14 = _roots.bind(_Cell(value_14))
                            with _roots.heap.statement_context:
                                value_16 = local_t2p_l19786_7ffb36f675_14.get()
                                _roots.operands[-1].append(value_16)
                                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                                _roots.operands[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _roots.operands[-1].append(value_18)
                                value_19 = "find"
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_19,))
                                _roots.operands[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _roots.operands[-1].append(value_21)
                                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_18, value_21)
                                _roots.operands[-1].append(value_22)
                                local_t2p_l19787_dc5ee5068d_22 = _roots.bind(_Cell(value_22))
                            with _roots.heap.statement_context:
                                value_24 = local_t2p_l19786_7ffb36f675_14.get()
                                _roots.operands[-1].append(value_24)
                                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                                _roots.operands[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _roots.operands[-1].append(value_26)
                                value_27 = local_t2p_l19787_dc5ee5068d_22.get()
                                _roots.operands[-1].append(value_27)
                                value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                                _roots.operands[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _roots.operands[-1].append(value_29)
                                value_30 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_26, value_29)
                                _roots.operands[-1].append(value_30)
                                local_t2p_l19788_c0d7bee8da_30 = _roots.bind(_Cell(value_30))
                            value_32 = local_t2p_l19788_c0d7bee8da_30.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = local_t2p_l19786_7ffb36f675_14.get()
                            _roots.operands[-1].append(value_35)
                            value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = local_t2p_l19787_dc5ee5068d_22.get()
                            _roots.operands[-1].append(value_38)
                            value_39 = _storage._copy_37f69ecb266d05(value_38, False)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_41 = _Cell("")
                                    _roots.operands[-1].append(value_41)
                                    value_42 = _Cell(1.0)
                                    _roots.operands[-1].append(value_42)
                                    value_43 = _Cell("argument => argument.startsWith(prefix)")
                                    _roots.operands[-1].append(value_43)
                                    value_44 = _Cell(False)
                                    _roots.operands[-1].append(value_44)
                                    value_45 = _Cell(True)
                                    _roots.operands[-1].append(value_45)
                                    def value_46():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return fn_t2p_preload_apps_desktop_src_preload_wel_bc4900d40f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_46()
                                        return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_bc4900d40f, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_bc4900d40f), (state, ))
                                    value_47 = _roots.keep(value_46())
                                    value_48 = _Cell(value_47)
                                    _roots.operands[-1].append(value_48)
                                    value_49 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_41, value_42, value_43, value_44, value_45, value_48)
                                    _roots.operands[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _roots.operands[-1].append(value_50)
                                    value_51 = _roots.keep(_Vector([value_50], 1))
                                    local_t2p_l19789_480af669e1_51 = _roots.bind(_Cell(value_51))
                                value_53 = _roots.keep(local_t2p_l19789_480af669e1_51)
                                value_54 = _roots.keep(value_53)
                            value_55 = _Cell(value_54)
                            _roots.operands[-1].append(value_55)
                            value_56 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_34, value_37, value_40, value_55)
                            _roots.operands[-1].append(value_56)
                            value_57 = _roots.keep(value_56)
                        local_t2p_l19790_b4a9e6f7aa_57 = _roots.bind(_Cell(value_57))
                    value_59 = local_t2p_l19790_b4a9e6f7aa_57.get()
                    _roots.operands[-1].append(value_59)
                    value_60 = _storage._read_tag_37f69ecb266d05(value_59, _roots.operands[-1])
                    value_61 = value_60 == 0
                    value_62 = value_61
                    if not value_61:
                        value_63 = local_t2p_l19790_b4a9e6f7aa_57.get()
                        _roots.operands[-1].append(value_63)
                        value_64 = _storage._read_tag_37f69ecb266d05(value_63, _roots.operands[-1])
                        value_65 = value_64 == 1
                        value_62 = value_65
                    if value_62:
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_67)
                        value_66 = value_67
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_68 = local_t2p_l19790_b4a9e6f7aa_57.get()
                                value_69 = _storage._copy_37f69ecb266d05(value_68, False)
                                local_t2p_l19791_c781b4329f_69 = _roots.bind(_Cell(value_69))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_71 = local_t2p_l19791_c781b4329f_69.get()
                                _roots.operands[-1].append(value_71)
                                value_72 = _storage._copy_37f69ecb266d05(value_71, False)
                                _roots.operands[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _roots.operands[-1].append(value_73)
                                value_74 = "slice"
                                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_74,))
                                _roots.operands[-1].append(value_75)
                                value_76 = _Cell(value_75)
                                _roots.operands[-1].append(value_76)
                                value_77 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_73, value_76)
                                _roots.operands[-1].append(value_77)
                                local_t2p_l19792_f999840c4e_77 = _roots.bind(_Cell(value_77))
                            with _roots.heap.statement_context:
                                value_79 = local_t2p_l19791_c781b4329f_69.get()
                                _roots.operands[-1].append(value_79)
                                value_80 = _storage._copy_37f69ecb266d05(value_79, False)
                                _roots.operands[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _roots.operands[-1].append(value_81)
                                value_82 = local_t2p_l19792_f999840c4e_77.get()
                                _roots.operands[-1].append(value_82)
                                value_83 = _storage._copy_37f69ecb266d05(value_82, False)
                                _roots.operands[-1].append(value_83)
                                value_84 = _Cell(value_83)
                                _roots.operands[-1].append(value_84)
                                value_85 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_81, value_84)
                                _roots.operands[-1].append(value_85)
                                local_t2p_l19793_df1632529b_85 = _roots.bind(_Cell(value_85))
                            value_87 = local_t2p_l19793_df1632529b_85.get()
                            _roots.operands[-1].append(value_87)
                            value_88 = _storage._copy_37f69ecb266d05(value_87, False)
                            _roots.operands[-1].append(value_88)
                            value_89 = _Cell(value_88)
                            _roots.operands[-1].append(value_89)
                            value_90 = local_t2p_l19791_c781b4329f_69.get()
                            _roots.operands[-1].append(value_90)
                            value_91 = _storage._copy_37f69ecb266d05(value_90, False)
                            _roots.operands[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _roots.operands[-1].append(value_92)
                            value_93 = local_t2p_l19792_f999840c4e_77.get()
                            _roots.operands[-1].append(value_93)
                            value_94 = _storage._copy_37f69ecb266d05(value_93, False)
                            _roots.operands[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _roots.operands[-1].append(value_95)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_96 = state.global_t2p_preload_apps_desktop_src_preload_wel_94c10ba9ca.get()
                                    _roots.operands[-1].append(value_96)
                                    value_97 = _Cell(value_96)
                                    _roots.operands[-1].append(value_97)
                                    value_98 = _Cell("prefix")
                                    _roots.operands[-1].append(value_98)
                                    value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_97, value_98)
                                    _roots.operands[-1].append(value_99)
                                    value_100 = _Cell(value_99)
                                    _roots.operands[-1].append(value_100)
                                    value_101 = _Cell("length")
                                    _roots.operands[-1].append(value_101)
                                    value_102 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_100, value_101)
                                    _roots.operands[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _roots.operands[-1].append(value_103)
                                    value_104 = _roots.keep(_Vector([value_103], 1))
                                    local_t2p_l19794_80e5fa0bb3_104 = _roots.bind(_Cell(value_104))
                                value_106 = _roots.keep(local_t2p_l19794_80e5fa0bb3_104)
                                value_107 = _roots.keep(value_106)
                            value_108 = _Cell(value_107)
                            _roots.operands[-1].append(value_108)
                            value_109 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_89, value_92, value_95, value_108)
                            _roots.operands[-1].append(value_109)
                            value_110 = _roots.keep(value_109)
                        value_66 = value_110
                    value_111 = _roots.keep(value_66)
                value_112 = _Cell(value_111)
                _roots.operands[-1].append(value_112)
                value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_8, value_112)
            with _roots.heap.statement_context:
                value_114 = fn_t2p_preload_apps_desktop_src_preload_wel_81d78d69b1(state)
                local_t2p_l19795_861b397de3_114 = value_114
            with _roots.heap.statement_context:
                value_116 = state.global_t2p_preload_apps_desktop_src_preload_wel_2ca8d52a60.get()
                _roots.operands[-1].append(value_116)
                value_117 = _Cell(value_116)
                _roots.operands[-1].append(value_117)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_118 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsObjectNew_17234____eaa5d329e9(state)
                        _roots.operands[-1].append(value_118)
                        local_t2p_l19796_7da6e5a25f_118 = _roots.bind(_Cell(value_118))
                    with _roots.heap.statement_context:
                        value_120 = local_t2p_l19796_7da6e5a25f_118.get()
                        _roots.operands[-1].append(value_120)
                        value_121 = _storage._copy_37f69ecb266d05(value_120, False)
                        _roots.operands[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _roots.operands[-1].append(value_122)
                        value_123 = state.global_t2p_preload_apps_desktop_src_locale_ts_t_35955e93d9.get()
                        _roots.operands[-1].append(value_123)
                        value_124 = _Cell(value_123)
                        _roots.operands[-1].append(value_124)
                        value_125 = _Cell("resolveDesktopLocale")
                        _roots.operands[-1].append(value_125)
                        value_126 = _Cell("resolveDesktopLocale")
                        _roots.operands[-1].append(value_126)
                        value_127 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_124, value_125, value_126)
                        _roots.operands[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _roots.operands[-1].append(value_128)
                        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _roots.operands[-1].append(value_130)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_131 = state.global_t2p_preload_apps_desktop_src_preload_wel_f55d2be1b7.get()
                                _roots.operands[-1].append(value_131)
                                value_132 = _Cell(value_131)
                                _roots.operands[-1].append(value_132)
                                value_133 = _Cell("locale")
                                _roots.operands[-1].append(value_133)
                                value_134 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_132, value_133)
                                _roots.operands[-1].append(value_134)
                                value_135 = _Cell(value_134)
                                _roots.operands[-1].append(value_135)
                                value_136 = _roots.keep(_Vector([value_135], 1))
                                local_t2p_l19797_9a42da2b82_136 = _roots.bind(_Cell(value_136))
                            value_138 = _roots.keep(local_t2p_l19797_9a42da2b82_136)
                            value_139 = _roots.keep(value_138)
                        value_140 = _Cell(value_139)
                        _roots.operands[-1].append(value_140)
                        value_141 = _Cell("resolveDesktopLocale")
                        _roots.operands[-1].append(value_141)
                        value_142 = _Cell(True)
                        _roots.operands[-1].append(value_142)
                        value_143 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_128, value_130, value_140, value_141, value_142)
                        _roots.operands[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _roots.operands[-1].append(value_144)
                        value_145 = unit_232313f05355.fn_t2p_rt_core_ts_jsCopyDataProperties_2813_f9cc4195ea(state, value_122, value_144)
                    with _roots.heap.statement_context:
                        value_146 = local_t2p_l19796_7da6e5a25f_118.get()
                        _roots.operands[-1].append(value_146)
                        value_147 = _storage._copy_37f69ecb266d05(value_146, False)
                        _roots.operands[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _roots.operands[-1].append(value_148)
                        value_149 = _Cell("analytics")
                        _roots.operands[-1].append(value_149)
                        value_150 = _Cell("analytics")
                        _roots.operands[-1].append(value_150)
                        value_151 = _Cell(2.0)
                        _roots.operands[-1].append(value_151)
                        def value_152():
                            def invoke(argument0, argument1):
                                return fn_t2p_preload_apps_desktop_src_preload_wel_dee1b998d3(state, _Cell(argument0), _Cell(argument1))
                            def clone():
                                return value_152()
                            return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_dee1b998d3, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_dee1b998d3), (state, ))
                        value_153 = _roots.keep(value_152())
                        value_154 = _Cell(value_153)
                        _roots.operands[-1].append(value_154)
                        value_155 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsAsyncFunction_61617____77aeb67e16(state, value_150, value_151, value_154)
                        _roots.operands[-1].append(value_155)
                        value_156 = _Cell(value_155)
                        _roots.operands[-1].append(value_156)
                        value_157 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_148, value_149, value_156)
                    with _roots.heap.statement_context:
                        value_158 = local_t2p_l19796_7da6e5a25f_118.get()
                        _roots.operands[-1].append(value_158)
                        value_159 = _storage._copy_37f69ecb266d05(value_158, False)
                        _roots.operands[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _roots.operands[-1].append(value_160)
                        value_161 = _Cell("analyticsEnabled")
                        _roots.operands[-1].append(value_161)
                        value_162 = _Cell("analyticsEnabled")
                        _roots.operands[-1].append(value_162)
                        value_163 = _Cell(0.0)
                        _roots.operands[-1].append(value_163)
                        value_164 = _Cell("")
                        _roots.operands[-1].append(value_164)
                        value_165 = _Cell(False)
                        _roots.operands[-1].append(value_165)
                        value_166 = _Cell(True)
                        _roots.operands[-1].append(value_166)
                        def value_167():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_preload_apps_desktop_src_preload_wel_0537fb1992(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_167()
                            return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_0537fb1992, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_0537fb1992), (state, ))
                        value_168 = _roots.keep(value_167())
                        value_169 = _Cell(value_168)
                        _roots.operands[-1].append(value_169)
                        value_170 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_162, value_163, value_164, value_165, value_166, value_169)
                        _roots.operands[-1].append(value_170)
                        value_171 = _Cell(value_170)
                        _roots.operands[-1].append(value_171)
                        value_172 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_160, value_161, value_171)
                    with _roots.heap.statement_context:
                        value_173 = local_t2p_l19796_7da6e5a25f_118.get()
                        _roots.operands[-1].append(value_173)
                        value_174 = _storage._copy_37f69ecb266d05(value_173, False)
                        _roots.operands[-1].append(value_174)
                        value_175 = _Cell(value_174)
                        _roots.operands[-1].append(value_175)
                        value_176 = _Cell("takeNotice")
                        _roots.operands[-1].append(value_176)
                        value_177 = _Cell("takeNotice")
                        _roots.operands[-1].append(value_177)
                        value_178 = _Cell(0.0)
                        _roots.operands[-1].append(value_178)
                        value_179 = _Cell("")
                        _roots.operands[-1].append(value_179)
                        value_180 = _Cell(False)
                        _roots.operands[-1].append(value_180)
                        value_181 = _Cell(True)
                        _roots.operands[-1].append(value_181)
                        def value_182():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_preload_apps_desktop_src_preload_wel_c8e423ba5c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_182()
                            return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_c8e423ba5c, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_c8e423ba5c), (state, ))
                        value_183 = _roots.keep(value_182())
                        value_184 = _Cell(value_183)
                        _roots.operands[-1].append(value_184)
                        value_185 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_177, value_178, value_179, value_180, value_181, value_184)
                        _roots.operands[-1].append(value_185)
                        value_186 = _Cell(value_185)
                        _roots.operands[-1].append(value_186)
                        value_187 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_175, value_176, value_186)
                    with _roots.heap.statement_context:
                        value_188 = local_t2p_l19796_7da6e5a25f_118.get()
                        _roots.operands[-1].append(value_188)
                        value_189 = _storage._copy_37f69ecb266d05(value_188, False)
                        _roots.operands[-1].append(value_189)
                        value_190 = _Cell(value_189)
                        _roots.operands[-1].append(value_190)
                        value_191 = _Cell("startSignIn")
                        _roots.operands[-1].append(value_191)
                        value_192 = _Cell("startSignIn")
                        _roots.operands[-1].append(value_192)
                        value_193 = _Cell(0.0)
                        _roots.operands[-1].append(value_193)
                        value_194 = _Cell("")
                        _roots.operands[-1].append(value_194)
                        value_195 = _Cell(False)
                        _roots.operands[-1].append(value_195)
                        value_196 = _Cell(True)
                        _roots.operands[-1].append(value_196)
                        def value_197():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_preload_apps_desktop_src_preload_wel_b5c84fa16b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_197()
                            return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_b5c84fa16b, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_b5c84fa16b), (state, ))
                        value_198 = _roots.keep(value_197())
                        value_199 = _Cell(value_198)
                        _roots.operands[-1].append(value_199)
                        value_200 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_192, value_193, value_194, value_195, value_196, value_199)
                        _roots.operands[-1].append(value_200)
                        value_201 = _Cell(value_200)
                        _roots.operands[-1].append(value_201)
                        value_202 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_190, value_191, value_201)
                    with _roots.heap.statement_context:
                        value_203 = local_t2p_l19796_7da6e5a25f_118.get()
                        _roots.operands[-1].append(value_203)
                        value_204 = _storage._copy_37f69ecb266d05(value_203, False)
                        _roots.operands[-1].append(value_204)
                        value_205 = _Cell(value_204)
                        _roots.operands[-1].append(value_205)
                        value_206 = _Cell("cancelSignIn")
                        _roots.operands[-1].append(value_206)
                        value_207 = _Cell("cancelSignIn")
                        _roots.operands[-1].append(value_207)
                        value_208 = _Cell(1.0)
                        _roots.operands[-1].append(value_208)
                        value_209 = _Cell("")
                        _roots.operands[-1].append(value_209)
                        value_210 = _Cell(False)
                        _roots.operands[-1].append(value_210)
                        value_211 = _Cell(True)
                        _roots.operands[-1].append(value_211)
                        def value_212():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_preload_apps_desktop_src_preload_wel_8c23531dc9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_212()
                            return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_8c23531dc9, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_8c23531dc9), (state, ))
                        value_213 = _roots.keep(value_212())
                        value_214 = _Cell(value_213)
                        _roots.operands[-1].append(value_214)
                        value_215 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_207, value_208, value_209, value_210, value_211, value_214)
                        _roots.operands[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _roots.operands[-1].append(value_216)
                        value_217 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_205, value_206, value_216)
                    with _roots.heap.statement_context:
                        value_218 = local_t2p_l19796_7da6e5a25f_118.get()
                        _roots.operands[-1].append(value_218)
                        value_219 = _storage._copy_37f69ecb266d05(value_218, False)
                        _roots.operands[-1].append(value_219)
                        value_220 = _Cell(value_219)
                        _roots.operands[-1].append(value_220)
                        value_221 = _Cell("copySignInLink")
                        _roots.operands[-1].append(value_221)
                        value_222 = _Cell("copySignInLink")
                        _roots.operands[-1].append(value_222)
                        value_223 = _Cell(1.0)
                        _roots.operands[-1].append(value_223)
                        value_224 = _Cell("")
                        _roots.operands[-1].append(value_224)
                        value_225 = _Cell(False)
                        _roots.operands[-1].append(value_225)
                        value_226 = _Cell(True)
                        _roots.operands[-1].append(value_226)
                        def value_227():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_preload_apps_desktop_src_preload_wel_fab7496d13(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_227()
                            return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_fab7496d13, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_fab7496d13), (state, ))
                        value_228 = _roots.keep(value_227())
                        value_229 = _Cell(value_228)
                        _roots.operands[-1].append(value_229)
                        value_230 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_222, value_223, value_224, value_225, value_226, value_229)
                        _roots.operands[-1].append(value_230)
                        value_231 = _Cell(value_230)
                        _roots.operands[-1].append(value_231)
                        value_232 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_220, value_221, value_231)
                    with _roots.heap.statement_context:
                        value_233 = local_t2p_l19796_7da6e5a25f_118.get()
                        _roots.operands[-1].append(value_233)
                        value_234 = _storage._copy_37f69ecb266d05(value_233, False)
                        _roots.operands[-1].append(value_234)
                        value_235 = _Cell(value_234)
                        _roots.operands[-1].append(value_235)
                        value_236 = _Cell("onAccountState")
                        _roots.operands[-1].append(value_236)
                        value_237 = _Cell("onAccountState")
                        _roots.operands[-1].append(value_237)
                        value_238 = _Cell(1.0)
                        _roots.operands[-1].append(value_238)
                        value_239 = _Cell("")
                        _roots.operands[-1].append(value_239)
                        value_240 = _Cell(False)
                        _roots.operands[-1].append(value_240)
                        value_241 = _Cell(True)
                        _roots.operands[-1].append(value_241)
                        def value_242():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_preload_apps_desktop_src_preload_wel_8a113f54b1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_242()
                            return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_8a113f54b1, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_8a113f54b1), (state, ))
                        value_243 = _roots.keep(value_242())
                        value_244 = _Cell(value_243)
                        _roots.operands[-1].append(value_244)
                        value_245 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_237, value_238, value_239, value_240, value_241, value_244)
                        _roots.operands[-1].append(value_245)
                        value_246 = _Cell(value_245)
                        _roots.operands[-1].append(value_246)
                        value_247 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_235, value_236, value_246)
                    with _roots.heap.statement_context:
                        value_248 = local_t2p_l19796_7da6e5a25f_118.get()
                        _roots.operands[-1].append(value_248)
                        value_249 = _storage._copy_37f69ecb266d05(value_248, False)
                        _roots.operands[-1].append(value_249)
                        value_250 = _Cell(value_249)
                        _roots.operands[-1].append(value_250)
                        value_251 = _Cell("saveApiKey")
                        _roots.operands[-1].append(value_251)
                        value_252 = _Cell("saveApiKey")
                        _roots.operands[-1].append(value_252)
                        value_253 = _Cell(1.0)
                        _roots.operands[-1].append(value_253)
                        value_254 = _Cell("")
                        _roots.operands[-1].append(value_254)
                        value_255 = _Cell(False)
                        _roots.operands[-1].append(value_255)
                        value_256 = _Cell(True)
                        _roots.operands[-1].append(value_256)
                        def value_257():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_preload_apps_desktop_src_preload_wel_c17f6292bb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_257()
                            return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_c17f6292bb, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_c17f6292bb), (state, ))
                        value_258 = _roots.keep(value_257())
                        value_259 = _Cell(value_258)
                        _roots.operands[-1].append(value_259)
                        value_260 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_252, value_253, value_254, value_255, value_256, value_259)
                        _roots.operands[-1].append(value_260)
                        value_261 = _Cell(value_260)
                        _roots.operands[-1].append(value_261)
                        value_262 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_250, value_251, value_261)
                    with _roots.heap.statement_context:
                        value_263 = local_t2p_l19796_7da6e5a25f_118.get()
                        _roots.operands[-1].append(value_263)
                        value_264 = _storage._copy_37f69ecb266d05(value_263, False)
                        _roots.operands[-1].append(value_264)
                        value_265 = _Cell(value_264)
                        _roots.operands[-1].append(value_265)
                        value_266 = _Cell("skip")
                        _roots.operands[-1].append(value_266)
                        value_267 = _Cell("skip")
                        _roots.operands[-1].append(value_267)
                        value_268 = _Cell(0.0)
                        _roots.operands[-1].append(value_268)
                        value_269 = _Cell("")
                        _roots.operands[-1].append(value_269)
                        value_270 = _Cell(False)
                        _roots.operands[-1].append(value_270)
                        value_271 = _Cell(True)
                        _roots.operands[-1].append(value_271)
                        def value_272():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_t2p_preload_apps_desktop_src_preload_wel_c29108638f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_272()
                            return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_c29108638f, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_c29108638f), (state, ))
                        value_273 = _roots.keep(value_272())
                        value_274 = _Cell(value_273)
                        _roots.operands[-1].append(value_274)
                        value_275 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_267, value_268, value_269, value_270, value_271, value_274)
                        _roots.operands[-1].append(value_275)
                        value_276 = _Cell(value_275)
                        _roots.operands[-1].append(value_276)
                        value_277 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefine_31193____de0f245e07(state, value_265, value_266, value_276)
                    value_278 = local_t2p_l19796_7da6e5a25f_118.get()
                    _roots.operands[-1].append(value_278)
                    value_279 = _storage._copy_37f69ecb266d05(value_278, False)
                    _roots.operands[-1].append(value_279)
                    value_280 = _roots.keep(value_279)
                value_281 = _Cell(value_280)
                _roots.operands[-1].append(value_281)
                value_282 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_117, value_281)
            with _roots.heap.statement_context:
                value_283 = fn_t2p_preload_apps_desktop_src_preload_wel_47d6dd9e99(state)
                local_t2p_l19798_68e8698f47_283 = value_283
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_23011b110e = False
def fn_t2p_preload_apps_desktop_src_preload_wel_23011b110e(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_23011b110e"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_23011b110e, unit_17fdcceac925, unit_1fd6d5a33988
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_23011b110e:
        from harness._translated.units.apps.desktop.src import locale_5a72da9f25 as unit_17fdcceac925
        from harness._translated.units.apps.desktop.src import welcome_api_12ff281a4a as unit_1fd6d5a33988
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_23011b110e = True
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = state.global_t2p_preload_apps_desktop_src_locale_ts_t_35955e93d9.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.get()
                value_4 = _Cell(value_3)
                value_5 = _Vector([value_2, value_4], 2)
                local_t2p_l19799_be1821ce98_5 = _roots.bind(_Cell(value_5))
            finally:
                _roots.heap.poll()
            try:
                value_7 = local_t2p_l19799_be1821ce98_5
                _roots.operands[0].append(value_7)
                return value_7
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_89f389816c = False
def fn_t2p_preload_apps_desktop_src_preload_wel_89f389816c(state) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_89f389816c"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_89f389816c, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_89f389816c:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_89f389816c = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_preload_apps_desktop_src_preload_wel_147f495f03.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2525___67993e160d(state, value_2)
            with _roots.heap.statement_context:
                value_4 = state.global_t2p_preload_apps_desktop_src_preload_wel_147f495f03.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_94_0f9f9ae2ac(state, value_5)
            with _roots.heap.statement_context:
                value_7 = state.global_t2p_preload_apps_desktop_src_preload_wel_147f495f03.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df(state, value_8)
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_preload_wel_1e78e856db(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_1e78e856db"
    with state._heap.frame(state, ()) as _roots:
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l19800_f124325795_1 = _roots.bind(_Cell(value_1))
            finally:
                _roots.heap.poll()
            try:
                value_3 = local_t2p_l19800_f124325795_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_ab03cda85d = False
def fn_t2p_preload_apps_desktop_src_preload_wel_ab03cda85d(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_ab03cda85d"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_ab03cda85d, unit_5f1acd6a945c
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_ab03cda85d:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_ab03cda85d = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("resolveDesktopLocale")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("./locale.ts")
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_t2p_preload_apps_desktop_src_preload_wel_a74f02b786(state)
                    def clone():
                        return value_3()
                    return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_a74f02b786, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_a74f02b786), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_3adc80f51a(state, value_1, value_2, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("WELCOME_IPC")
                _roots.operands[-1].append(value_8)
                value_9 = _Cell("./welcome-api.ts")
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke():
                        return fn_t2p_preload_apps_desktop_src_preload_wel_933d6a60c9(state)
                    def clone():
                        return value_10()
                    return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_933d6a60c9, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_933d6a60c9), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_3adc80f51a(state, value_8, value_9, value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _roots.keep(_Vector([value_7, value_14], 2))
                local_t2p_l19801_d4333a166a_15 = _roots.bind(_Cell(value_15))
            try:
                value_17 = local_t2p_l19801_d4333a166a_15
                _roots.operands[0].append(value_17)
                return value_17
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_a74f02b786 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_a74f02b786(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_a74f02b786"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_a74f02b786, unit_17fdcceac925
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_a74f02b786:
        from harness._translated.units.apps.desktop.src import locale_5a72da9f25 as unit_17fdcceac925
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_a74f02b786 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_preload_apps_desktop_src_locale_ts_t_35955e93d9.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_933d6a60c9 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_933d6a60c9(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_933d6a60c9"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_933d6a60c9, unit_1fd6d5a33988
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_933d6a60c9:
        from harness._translated.units.apps.desktop.src import welcome_api_12ff281a4a as unit_1fd6d5a33988
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_933d6a60c9 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_84a4d457c8 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_84a4d457c8(state, local_t2p_l19802_6928dda9af_0, local_t2p_l19803_9ac09349f9_1, local_t2p_l19804_b56f19bc29_2, local_t2p_l19805_361bc441b5_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_84a4d457c8"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_84a4d457c8, unit_232313f05355, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_84a4d457c8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_84a4d457c8 = True
    with state._heap.frame(state, (local_t2p_l19802_6928dda9af_0, local_t2p_l19803_9ac09349f9_1, local_t2p_l19804_b56f19bc29_2, local_t2p_l19805_361bc441b5_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l19805_361bc441b5_3.get()
                        value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                        local_t2p_l19806_2e234043b9_6 = _roots.bind(_Cell(value_6))
                    finally:
                        _roots.heap.poll()
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l19806_2e234043b9_6.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = "startsWith"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_10, value_13)
                        _roots.operands[-1].append(value_14)
                        local_t2p_l19807_7b771423f4_14 = _roots.bind(_Cell(value_14))
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l19806_2e234043b9_6.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l19807_7b771423f4_14.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_18, value_21)
                        _roots.operands[-1].append(value_22)
                        local_t2p_l19808_1cdb5bfe67_22 = _roots.bind(_Cell(value_22))
                    value_24 = local_t2p_l19808_1cdb5bfe67_22.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                    _roots.operands[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _roots.operands[-1].append(value_26)
                    value_27 = local_t2p_l19806_2e234043b9_6.get()
                    _roots.operands[-1].append(value_27)
                    value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                    _roots.operands[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _roots.operands[-1].append(value_29)
                    value_30 = local_t2p_l19807_7b771423f4_14.get()
                    _roots.operands[-1].append(value_30)
                    value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                    _roots.operands[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _roots.operands[-1].append(value_32)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_33 = state.global_t2p_preload_apps_desktop_src_preload_wel_94c10ba9ca.get()
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell("prefix")
                            _roots.operands[-1].append(value_35)
                            value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_34, value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _roots.keep(_Vector([value_37], 1))
                            local_t2p_l19809_1f02b7cad0_38 = _roots.bind(_Cell(value_38))
                        value_40 = _roots.keep(local_t2p_l19809_1f02b7cad0_38)
                        value_41 = _roots.keep(value_40)
                    value_42 = _Cell(value_41)
                    _roots.operands[-1].append(value_42)
                    value_43 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_26, value_29, value_32, value_42)
                    _roots.operands[-1].append(value_43)
                    value_44 = _roots.keep(value_43)
                _roots.operands[0].append(value_44)
                return value_44
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_bc4900d40f = False
def fn_t2p_preload_apps_desktop_src_preload_wel_bc4900d40f(state, local_t2p_l19810_98080cad31_0, local_t2p_l19811_bac4f3ec38_1, local_t2p_l19812_51b76ed21a_2, local_t2p_l19813_77e0deaa3d_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_bc4900d40f"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_bc4900d40f, unit_978244ecfe9e
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_bc4900d40f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_bc4900d40f = True
    with state._heap.frame(state, (local_t2p_l19810_98080cad31_0, local_t2p_l19811_bac4f3ec38_1, local_t2p_l19812_51b76ed21a_2, local_t2p_l19813_77e0deaa3d_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l19813_77e0deaa3d_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l19810_98080cad31_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19811_bac4f3ec38_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19813_77e0deaa3d_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_preload_apps_desktop_src_preload_wel_84a4d457c8(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_de24929bf1 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_de24929bf1(state, local_t2p_l19814_77f3acffbb_0) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_de24929bf1"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_de24929bf1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_de24929bf1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_de24929bf1 = True
    with state._heap.frame(state, (local_t2p_l19814_77f3acffbb_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l19814_77f3acffbb_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_3, value_5)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_31e1aba053 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_31e1aba053(state, local_t2p_l19815_16836edcf4_0) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_31e1aba053"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_31e1aba053, unit_a28d0c353178
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_31e1aba053:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_31e1aba053 = True
    with state._heap.frame(state, (local_t2p_l19815_16836edcf4_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l19815_16836edcf4_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l19815_16836edcf4_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                def value_8():
                    def invoke(argument0):
                        return fn_t2p_preload_apps_desktop_src_preload_wel_de24929bf1(state, _Cell(argument0))
                    def clone():
                        return value_8()
                    return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_de24929bf1, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_de24929bf1), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_3, value_7, value_10)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_2836da33c4 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_2836da33c4(state, local_t2p_l19816_f41c0199a7_0) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_2836da33c4"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_2836da33c4, unit_1fd6d5a33988, unit_232313f05355, unit_41a0f735a912, unit_5f1acd6a945c, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_2836da33c4:
        from harness._translated.units.apps.desktop.src import welcome_api_12ff281a4a as unit_1fd6d5a33988
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_2836da33c4 = True
    with state._heap.frame(state, (local_t2p_l19816_f41c0199a7_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l19816_f41c0199a7_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = _Cell("ipcRenderer")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e(state, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l19817_410e62ff1f_5 = _roots.bind(_Cell(value_5))
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l19817_410e62ff1f_5.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = "invoke"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_9, value_12)
                        _roots.operands[-1].append(value_13)
                        local_t2p_l19818_be8424744c_13 = _roots.bind(_Cell(value_13))
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l19817_410e62ff1f_5.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l19818_be8424744c_13.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_17, value_20)
                        _roots.operands[-1].append(value_21)
                        local_t2p_l19819_9df6edab9c_21 = _roots.bind(_Cell(value_21))
                    value_23 = local_t2p_l19819_9df6edab9c_21.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = local_t2p_l19817_410e62ff1f_5.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l19818_be8424744c_13.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_32 = state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_35)
                            value_36 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_33, value_34, value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell("analytics")
                            _roots.operands[-1].append(value_38)
                            value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_37, value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = local_t2p_l19816_f41c0199a7_0.get()
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell("eventName_672")
                            _roots.operands[-1].append(value_43)
                            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_42, value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = local_t2p_l19816_f41c0199a7_0.get()
                            _roots.operands[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _roots.operands[-1].append(value_47)
                            value_48 = _Cell("attributes_683")
                            _roots.operands[-1].append(value_48)
                            value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_47, value_48)
                            _roots.operands[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _roots.operands[-1].append(value_50)
                            value_51 = _roots.keep(_Vector([value_40, value_45, value_50], 3))
                            local_t2p_l19820_592e68e150_51 = _roots.bind(_Cell(value_51))
                        value_53 = _roots.keep(local_t2p_l19820_592e68e150_51)
                        value_54 = _roots.keep(value_53)
                    value_55 = _Cell(value_54)
                    _roots.operands[-1].append(value_55)
                    value_56 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_25, value_28, value_31, value_55)
                    _roots.operands[-1].append(value_56)
                    value_57 = _roots.keep(value_56)
                value_58 = _Cell(value_57)
                _roots.operands[-1].append(value_58)
                value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_58)
            with _roots.heap.statement_context:
                value_60 = local_t2p_l19816_f41c0199a7_0.get()
                _roots.operands[-1].append(value_60)
                value_61 = _Cell(value_60)
                _roots.operands[-1].append(value_61)
                def value_62():
                    def invoke(argument0):
                        return fn_t2p_preload_apps_desktop_src_preload_wel_31e1aba053(state, _Cell(argument0))
                    def clone():
                        return value_62()
                    return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_31e1aba053, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_31e1aba053), (state, ))
                value_63 = _roots.keep(value_62())
                value_64 = _Cell(value_63)
                _roots.operands[-1].append(value_64)
                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_61, value_64)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_1cc8d9d676 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_1cc8d9d676(state, local_t2p_l19821_ec85235fa0_0) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_1cc8d9d676"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_1cc8d9d676, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_1cc8d9d676:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_1cc8d9d676 = True
    with state._heap.frame(state, (local_t2p_l19821_ec85235fa0_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l19821_ec85235fa0_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_3)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_5)
                if value_6:
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l19821_ec85235fa0_0.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return fn_t2p_preload_apps_desktop_src_preload_wel_2836da33c4(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_2836da33c4, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_2836da33c4), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_8, value_11)
                else:
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l19821_ec85235fa0_0.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15():
                            def invoke(argument0):
                                return fn_t2p_preload_apps_desktop_src_preload_wel_de24929bf1(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_de24929bf1, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_de24929bf1), (state, ))
                        value_16 = _roots.keep(value_15())
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_7d51043380 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_7d51043380(state, local_t2p_l19822_af1f752763_0) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_7d51043380"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_7d51043380, unit_a28d0c353178
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_7d51043380:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_7d51043380 = True
    with state._heap.frame(state, (local_t2p_l19822_af1f752763_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l19822_af1f752763_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l19822_af1f752763_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                def value_8():
                    def invoke(argument0):
                        return fn_t2p_preload_apps_desktop_src_preload_wel_1cc8d9d676(state, _Cell(argument0))
                    def clone():
                        return value_8()
                    return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_1cc8d9d676, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_1cc8d9d676), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_3, value_7, value_10)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_b9411c2765 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_b9411c2765(state, local_t2p_l19823_9e8377163e_0) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_b9411c2765"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_b9411c2765, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_b9411c2765:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_b9411c2765 = True
    with state._heap.frame(state, (local_t2p_l19823_9e8377163e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l19823_9e8377163e_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = state.global_t2p_preload_apps_desktop_src_preload_wel_2ca8d52a60.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("api")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_5878__1a4bbd2fe3(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        local_t2p_l19824_764fa59d35_7 = _roots.bind(_Cell(value_7))
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l19824_764fa59d35_7.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _storage._copy_37f69ecb266d05(value_9, False)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = "analyticsEnabled"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_12,))
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_11, value_14)
                        _roots.operands[-1].append(value_15)
                        local_t2p_l19825_b9014f9704_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l19824_764fa59d35_7.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = local_t2p_l19825_b9014f9704_15.get()
                        _roots.operands[-1].append(value_20)
                        value_21 = _storage._copy_37f69ecb266d05(value_20, False)
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l19826_cb5fd9db49_23 = _roots.bind(_Cell(value_23))
                    value_25 = local_t2p_l19826_cb5fd9db49_23.get()
                    _roots.operands[-1].append(value_25)
                    value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                    _roots.operands[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _roots.operands[-1].append(value_27)
                    value_28 = local_t2p_l19824_764fa59d35_7.get()
                    _roots.operands[-1].append(value_28)
                    value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                    _roots.operands[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _roots.operands[-1].append(value_30)
                    value_31 = local_t2p_l19825_b9014f9704_15.get()
                    _roots.operands[-1].append(value_31)
                    value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                    _roots.operands[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _roots.operands[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = _Vector([], 0)
                            local_t2p_l19827_009d34835b_34 = _roots.bind(_Cell(value_34))
                        finally:
                            _roots.heap.poll()
                        value_36 = _roots.keep(local_t2p_l19827_009d34835b_34)
                        value_37 = _roots.keep(value_36)
                    value_38 = _Cell(value_37)
                    _roots.operands[-1].append(value_38)
                    value_39 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_27, value_30, value_33, value_38)
                    _roots.operands[-1].append(value_39)
                    value_40 = _roots.keep(value_39)
                value_41 = _Cell(value_40)
                _roots.operands[-1].append(value_41)
                value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_41)
            with _roots.heap.statement_context:
                value_43 = local_t2p_l19823_9e8377163e_0.get()
                _roots.operands[-1].append(value_43)
                value_44 = _Cell(value_43)
                _roots.operands[-1].append(value_44)
                def value_45():
                    def invoke(argument0):
                        return fn_t2p_preload_apps_desktop_src_preload_wel_7d51043380(state, _Cell(argument0))
                    def clone():
                        return value_45()
                    return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_7d51043380, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_7d51043380), (state, ))
                value_46 = _roots.keep(value_45())
                value_47 = _Cell(value_46)
                _roots.operands[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_44, value_47)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_14d1a2e1e3 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_14d1a2e1e3(state, local_t2p_l19828_da718aaef4_0) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_14d1a2e1e3"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_14d1a2e1e3, unit_a28d0c353178
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_14d1a2e1e3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_14d1a2e1e3 = True
    with state._heap.frame(state, (local_t2p_l19828_da718aaef4_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l19828_da718aaef4_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return fn_t2p_preload_apps_desktop_src_preload_wel_b9411c2765(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_b9411c2765, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_b9411c2765), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_3, value_6)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_f8fc347e8f = False
def fn_t2p_preload_apps_desktop_src_preload_wel_f8fc347e8f(state, local_t2p_l19829_bc19dce409_0) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_f8fc347e8f"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_f8fc347e8f, unit_a28d0c353178
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_f8fc347e8f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_f8fc347e8f = True
    with state._heap.frame(state, (local_t2p_l19829_bc19dce409_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l19829_bc19dce409_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("attributes_683")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l19829_bc19dce409_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l19829_bc19dce409_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return fn_t2p_preload_apps_desktop_src_preload_wel_14d1a2e1e3(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_14d1a2e1e3, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_14d1a2e1e3), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_de0d031d74 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_de0d031d74(state, local_t2p_l19830_2e3b5978f5_0) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_de0d031d74"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_de0d031d74, unit_a28d0c353178
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_de0d031d74:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_de0d031d74 = True
    with state._heap.frame(state, (local_t2p_l19830_2e3b5978f5_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l19830_2e3b5978f5_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l19830_2e3b5978f5_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("@t2:async:683:693:parameterInput")
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l19830_2e3b5978f5_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return fn_t2p_preload_apps_desktop_src_preload_wel_f8fc347e8f(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_f8fc347e8f, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_f8fc347e8f), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_2477156378 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_2477156378(state, local_t2p_l19831_b8d14bee36_0) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_2477156378"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_2477156378, unit_a28d0c353178
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_2477156378:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_2477156378 = True
    with state._heap.frame(state, (local_t2p_l19831_b8d14bee36_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l19831_b8d14bee36_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("eventName_672")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l19831_b8d14bee36_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l19831_b8d14bee36_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return fn_t2p_preload_apps_desktop_src_preload_wel_de0d031d74(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_de0d031d74, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_de0d031d74), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_c7cb812139 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_c7cb812139(state, local_t2p_l19832_6440da3005_0) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_c7cb812139"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_c7cb812139, unit_a28d0c353178
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_c7cb812139:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_c7cb812139 = True
    with state._heap.frame(state, (local_t2p_l19832_6440da3005_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l19832_6440da3005_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l19832_6440da3005_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("@t2:async:672:681:parameterInput")
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l19832_6440da3005_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return fn_t2p_preload_apps_desktop_src_preload_wel_2477156378(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_2477156378, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_2477156378), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_dee1b998d3 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_dee1b998d3(state, local_t2p_l19833_9a8fbaea7a_0, local_t2p_l19834_9d441777e0_1):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_dee1b998d3"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_dee1b998d3, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_dee1b998d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_dee1b998d3 = True
    with state._heap.frame(state, (local_t2p_l19833_9a8fbaea7a_0, local_t2p_l19834_9d441777e0_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l19833_9a8fbaea7a_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l19834_9d441777e0_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l19835_f4ae95b533_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_12 = local_t2p_l19835_f4ae95b533_8.get()
                            _roots.operands[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _roots.operands[-1].append(value_13)
                            value_14 = _Cell("@t2:async:672:681:parameterInput")
                            _roots.operands[-1].append(value_14)
                            value_15 = local_t2p_l19834_9d441777e0_1.get()
                            _roots.operands[-1].append(value_15)
                            value_16 = _Cell(value_15)
                            _roots.operands[-1].append(value_16)
                            value_17 = _Cell(0.0)
                            _roots.operands[-1].append(value_17)
                            value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_16, value_17)
                            _roots.operands[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _roots.operands[-1].append(value_19)
                            value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_13, value_14, value_19)
                        with _roots.heap.statement_context:
                            value_21 = local_t2p_l19835_f4ae95b533_8.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell("@t2:async:683:693:parameterInput")
                            _roots.operands[-1].append(value_23)
                            value_24 = local_t2p_l19834_9d441777e0_1.get()
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _roots.operands[-1].append(value_25)
                            value_26 = _Cell(1.0)
                            _roots.operands[-1].append(value_26)
                            value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_25, value_26)
                            _roots.operands[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _roots.operands[-1].append(value_28)
                            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_22, value_23, value_28)
                        with _roots.heap.statement_context:
                            value_30 = local_t2p_l19835_f4ae95b533_8.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell("eventName_672")
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell("eventName")
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(True)
                            _roots.operands[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_31, value_32, value_33, value_34)
                        with _roots.heap.statement_context:
                            value_36 = local_t2p_l19835_f4ae95b533_8.get()
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell("attributes_683")
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("attributes")
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(True)
                            _roots.operands[-1].append(value_40)
                            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_37, value_38, value_39, value_40)
                        with _roots.heap.statement_context:
                            value_42 = local_t2p_l19835_f4ae95b533_8.get()
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _roots.operands[-1].append(value_43)
                            def value_44():
                                def invoke(argument0):
                                    return fn_t2p_preload_apps_desktop_src_preload_wel_c7cb812139(state, _Cell(argument0))
                                def clone():
                                    return value_44()
                                return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_c7cb812139, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_c7cb812139), (state, ))
                            value_45 = _roots.keep(value_44())
                            value_46 = _Cell(value_45)
                            _roots.operands[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_43, value_46)
                            _roots.operands[-1].append(value_47)
                            raise _Return(value_47)
                    except _Thrown as value_11:
                        if value_11.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l19836_2242c20664_47 = _roots.bind(_Cell(value_11.value))
                                with _roots.heap.statement_context:
                                    value_49 = local_t2p_l19835_f4ae95b533_8.get()
                                    _roots.operands[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _roots.operands[-1].append(value_50)
                                    value_51 = local_t2p_l19836_2242c20664_47.get()
                                    _roots.operands[-1].append(value_51)
                                    value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                                    _roots.operands[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _roots.operands[-1].append(value_53)
                                    value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_50, value_53)
                                with _roots.heap.statement_context:
                                    value_55 = local_t2p_l19835_f4ae95b533_8.get()
                                    _roots.operands[-1].append(value_55)
                                    value_56 = _Cell(value_55)
                                    _roots.operands[-1].append(value_56)
                                    value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_56)
                                    _roots.operands[-1].append(value_57)
                                    raise _Return(value_57)
                        else:
                            raise
                except BaseException as value_11:
                    value_10 = value_11
                if not isinstance(value_10, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_10):
                            pass
                    except BaseException as value_11:
                        value_10 = value_11
                if value_10 is not None:
                    raise value_10
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_c5b9d55393 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_c5b9d55393(state, local_t2p_l19837_c8269b4e85_0, local_t2p_l19838_2fe790da50_1, local_t2p_l19839_b849f6d289_2):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_c5b9d55393"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_c5b9d55393, unit_1fd6d5a33988, unit_232313f05355, unit_41a0f735a912, unit_5f1acd6a945c, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_c5b9d55393:
        from harness._translated.units.apps.desktop.src import welcome_api_12ff281a4a as unit_1fd6d5a33988
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_c5b9d55393 = True
    with state._heap.frame(state, (local_t2p_l19837_c8269b4e85_0, local_t2p_l19838_2fe790da50_1, local_t2p_l19839_b849f6d289_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = _Cell("ipcRenderer")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e(state, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l19840_5185ea7a3c_5 = _roots.bind(_Cell(value_5))
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l19840_5185ea7a3c_5.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = "invoke"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_9, value_12)
                        _roots.operands[-1].append(value_13)
                        local_t2p_l19841_3f139c032f_13 = _roots.bind(_Cell(value_13))
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l19840_5185ea7a3c_5.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l19841_3f139c032f_13.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_17, value_20)
                        _roots.operands[-1].append(value_21)
                        local_t2p_l19842_72b20ad953_21 = _roots.bind(_Cell(value_21))
                    value_23 = local_t2p_l19842_72b20ad953_21.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = local_t2p_l19840_5185ea7a3c_5.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l19841_3f139c032f_13.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_32 = state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_35)
                            value_36 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_33, value_34, value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell("analyticsEnabled")
                            _roots.operands[-1].append(value_38)
                            value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_37, value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _roots.keep(_Vector([value_40], 1))
                            local_t2p_l19843_92cc5e6605_41 = _roots.bind(_Cell(value_41))
                        value_43 = _roots.keep(local_t2p_l19843_92cc5e6605_41)
                        value_44 = _roots.keep(value_43)
                    value_45 = _Cell(value_44)
                    _roots.operands[-1].append(value_45)
                    value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_25, value_28, value_31, value_45)
                    _roots.operands[-1].append(value_46)
                    value_47 = _roots.keep(value_46)
                _roots.operands[0].append(value_47)
                return value_47
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_preload_wel_0537fb1992(state, local_t2p_l19844_60ca1d0b0c_0, local_t2p_l19845_3bd74caca6_1, local_t2p_l19846_632f0d2cfb_2, local_t2p_l19847_848f4af83d_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_0537fb1992"
    with state._heap.frame(state, (local_t2p_l19844_60ca1d0b0c_0, local_t2p_l19845_3bd74caca6_1, local_t2p_l19846_632f0d2cfb_2, local_t2p_l19847_848f4af83d_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l19847_848f4af83d_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l19844_60ca1d0b0c_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19845_3bd74caca6_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_preload_apps_desktop_src_preload_wel_c5b9d55393(state, value_6, value_9, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_825e02084e = False
def fn_t2p_preload_apps_desktop_src_preload_wel_825e02084e(state, local_t2p_l19848_3b684f371a_0, local_t2p_l19849_a9f88e0bd1_1, local_t2p_l19850_a038deb741_2):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_825e02084e"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_825e02084e, unit_1fd6d5a33988, unit_232313f05355, unit_41a0f735a912, unit_5f1acd6a945c, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_825e02084e:
        from harness._translated.units.apps.desktop.src import welcome_api_12ff281a4a as unit_1fd6d5a33988
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_825e02084e = True
    with state._heap.frame(state, (local_t2p_l19848_3b684f371a_0, local_t2p_l19849_a9f88e0bd1_1, local_t2p_l19850_a038deb741_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = _Cell("ipcRenderer")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e(state, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l19851_701b00ee7b_5 = _roots.bind(_Cell(value_5))
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l19851_701b00ee7b_5.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = "invoke"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_9, value_12)
                        _roots.operands[-1].append(value_13)
                        local_t2p_l19852_4c5362d340_13 = _roots.bind(_Cell(value_13))
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l19851_701b00ee7b_5.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l19852_4c5362d340_13.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_17, value_20)
                        _roots.operands[-1].append(value_21)
                        local_t2p_l19853_25901d64fb_21 = _roots.bind(_Cell(value_21))
                    value_23 = local_t2p_l19853_25901d64fb_21.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = local_t2p_l19851_701b00ee7b_5.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l19852_4c5362d340_13.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_32 = state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_35)
                            value_36 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_33, value_34, value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell("takeNotice")
                            _roots.operands[-1].append(value_38)
                            value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_37, value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _roots.keep(_Vector([value_40], 1))
                            local_t2p_l19854_dd1fcbbdf0_41 = _roots.bind(_Cell(value_41))
                        value_43 = _roots.keep(local_t2p_l19854_dd1fcbbdf0_41)
                        value_44 = _roots.keep(value_43)
                    value_45 = _Cell(value_44)
                    _roots.operands[-1].append(value_45)
                    value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_25, value_28, value_31, value_45)
                    _roots.operands[-1].append(value_46)
                    value_47 = _roots.keep(value_46)
                _roots.operands[0].append(value_47)
                return value_47
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_preload_wel_c8e423ba5c(state, local_t2p_l19855_e852a9b71c_0, local_t2p_l19856_aa6bbcbf98_1, local_t2p_l19857_f24020102f_2, local_t2p_l19858_46dc2afbfc_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_c8e423ba5c"
    with state._heap.frame(state, (local_t2p_l19855_e852a9b71c_0, local_t2p_l19856_aa6bbcbf98_1, local_t2p_l19857_f24020102f_2, local_t2p_l19858_46dc2afbfc_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l19858_46dc2afbfc_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l19855_e852a9b71c_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19856_aa6bbcbf98_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_preload_apps_desktop_src_preload_wel_825e02084e(state, value_6, value_9, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_05233bc76a = False
def fn_t2p_preload_apps_desktop_src_preload_wel_05233bc76a(state, local_t2p_l19859_1303f54f53_0, local_t2p_l19860_c6254d67e0_1, local_t2p_l19861_245d031820_2):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_05233bc76a"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_05233bc76a, unit_1fd6d5a33988, unit_232313f05355, unit_41a0f735a912, unit_5f1acd6a945c, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_05233bc76a:
        from harness._translated.units.apps.desktop.src import welcome_api_12ff281a4a as unit_1fd6d5a33988
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_05233bc76a = True
    with state._heap.frame(state, (local_t2p_l19859_1303f54f53_0, local_t2p_l19860_c6254d67e0_1, local_t2p_l19861_245d031820_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = _Cell("ipcRenderer")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e(state, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l19862_61a92c65bd_5 = _roots.bind(_Cell(value_5))
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l19862_61a92c65bd_5.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = "invoke"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_9, value_12)
                        _roots.operands[-1].append(value_13)
                        local_t2p_l19863_a88cccfeda_13 = _roots.bind(_Cell(value_13))
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l19862_61a92c65bd_5.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l19863_a88cccfeda_13.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_17, value_20)
                        _roots.operands[-1].append(value_21)
                        local_t2p_l19864_2fce85dc97_21 = _roots.bind(_Cell(value_21))
                    value_23 = local_t2p_l19864_2fce85dc97_21.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = local_t2p_l19862_61a92c65bd_5.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l19863_a88cccfeda_13.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_32 = state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_35)
                            value_36 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_33, value_34, value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell("start")
                            _roots.operands[-1].append(value_38)
                            value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_37, value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _roots.keep(_Vector([value_40], 1))
                            local_t2p_l19865_bdfaebb28a_41 = _roots.bind(_Cell(value_41))
                        value_43 = _roots.keep(local_t2p_l19865_bdfaebb28a_41)
                        value_44 = _roots.keep(value_43)
                    value_45 = _Cell(value_44)
                    _roots.operands[-1].append(value_45)
                    value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_25, value_28, value_31, value_45)
                    _roots.operands[-1].append(value_46)
                    value_47 = _roots.keep(value_46)
                _roots.operands[0].append(value_47)
                return value_47
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_preload_wel_b5c84fa16b(state, local_t2p_l19866_871a7be99a_0, local_t2p_l19867_401fe29fa0_1, local_t2p_l19868_84f90ad3d6_2, local_t2p_l19869_4e2849ff86_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_b5c84fa16b"
    with state._heap.frame(state, (local_t2p_l19866_871a7be99a_0, local_t2p_l19867_401fe29fa0_1, local_t2p_l19868_84f90ad3d6_2, local_t2p_l19869_4e2849ff86_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l19869_4e2849ff86_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l19866_871a7be99a_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19867_401fe29fa0_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_preload_apps_desktop_src_preload_wel_05233bc76a(state, value_6, value_9, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_ffa19dc29c = False
def fn_t2p_preload_apps_desktop_src_preload_wel_ffa19dc29c(state, local_t2p_l19870_5a49cf4064_0, local_t2p_l19871_c3c5e31573_1, local_t2p_l19872_ffb4b565f8_2, local_t2p_l19873_13a078fad2_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_ffa19dc29c"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_ffa19dc29c, unit_1fd6d5a33988, unit_232313f05355, unit_41a0f735a912, unit_5f1acd6a945c, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_ffa19dc29c:
        from harness._translated.units.apps.desktop.src import welcome_api_12ff281a4a as unit_1fd6d5a33988
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_ffa19dc29c = True
    with state._heap.frame(state, (local_t2p_l19870_5a49cf4064_0, local_t2p_l19871_c3c5e31573_1, local_t2p_l19872_ffb4b565f8_2, local_t2p_l19873_13a078fad2_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = _Cell("ipcRenderer")
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e(state, value_5)
                        _roots.operands[-1].append(value_6)
                        local_t2p_l19874_d6cf79ec21_6 = _roots.bind(_Cell(value_6))
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l19874_d6cf79ec21_6.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = "invoke"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_10, value_13)
                        _roots.operands[-1].append(value_14)
                        local_t2p_l19875_476b8e16bc_14 = _roots.bind(_Cell(value_14))
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l19874_d6cf79ec21_6.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l19875_476b8e16bc_14.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_18, value_21)
                        _roots.operands[-1].append(value_22)
                        local_t2p_l19876_f20df9ea71_22 = _roots.bind(_Cell(value_22))
                    value_24 = local_t2p_l19876_f20df9ea71_22.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                    _roots.operands[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _roots.operands[-1].append(value_26)
                    value_27 = local_t2p_l19874_d6cf79ec21_6.get()
                    _roots.operands[-1].append(value_27)
                    value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                    _roots.operands[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _roots.operands[-1].append(value_29)
                    value_30 = local_t2p_l19875_476b8e16bc_14.get()
                    _roots.operands[-1].append(value_30)
                    value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                    _roots.operands[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _roots.operands[-1].append(value_32)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_33 = state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.get()
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_34, value_35, value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("cancel")
                            _roots.operands[-1].append(value_39)
                            value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_38, value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = local_t2p_l19873_13a078fad2_3.get()
                            _roots.operands[-1].append(value_42)
                            value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                            _roots.operands[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = _roots.keep(_Vector([value_41, value_44], 2))
                            local_t2p_l19877_8dacbf48be_45 = _roots.bind(_Cell(value_45))
                        value_47 = _roots.keep(local_t2p_l19877_8dacbf48be_45)
                        value_48 = _roots.keep(value_47)
                    value_49 = _Cell(value_48)
                    _roots.operands[-1].append(value_49)
                    value_50 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_26, value_29, value_32, value_49)
                    _roots.operands[-1].append(value_50)
                    value_51 = _roots.keep(value_50)
                _roots.operands[0].append(value_51)
                return value_51
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_8c23531dc9 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_8c23531dc9(state, local_t2p_l19878_5bfc0153eb_0, local_t2p_l19879_1cc4787acc_1, local_t2p_l19880_a0fd353274_2, local_t2p_l19881_10978be514_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_8c23531dc9"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_8c23531dc9, unit_978244ecfe9e
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_8c23531dc9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_8c23531dc9 = True
    with state._heap.frame(state, (local_t2p_l19878_5bfc0153eb_0, local_t2p_l19879_1cc4787acc_1, local_t2p_l19880_a0fd353274_2, local_t2p_l19881_10978be514_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l19881_10978be514_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l19878_5bfc0153eb_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19879_1cc4787acc_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19881_10978be514_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_preload_apps_desktop_src_preload_wel_ffa19dc29c(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_074e7b3bfe = False
def fn_t2p_preload_apps_desktop_src_preload_wel_074e7b3bfe(state, local_t2p_l19882_0f3b94c75c_0, local_t2p_l19883_9df5ce18bb_1, local_t2p_l19884_009057aa85_2, local_t2p_l19885_db401fa680_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_074e7b3bfe"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_074e7b3bfe, unit_1fd6d5a33988, unit_232313f05355, unit_41a0f735a912, unit_5f1acd6a945c, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_074e7b3bfe:
        from harness._translated.units.apps.desktop.src import welcome_api_12ff281a4a as unit_1fd6d5a33988
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_074e7b3bfe = True
    with state._heap.frame(state, (local_t2p_l19882_0f3b94c75c_0, local_t2p_l19883_9df5ce18bb_1, local_t2p_l19884_009057aa85_2, local_t2p_l19885_db401fa680_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = _Cell("ipcRenderer")
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e(state, value_5)
                        _roots.operands[-1].append(value_6)
                        local_t2p_l19886_15a279c61e_6 = _roots.bind(_Cell(value_6))
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l19886_15a279c61e_6.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = "invoke"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_10, value_13)
                        _roots.operands[-1].append(value_14)
                        local_t2p_l19887_f41551a752_14 = _roots.bind(_Cell(value_14))
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l19886_15a279c61e_6.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l19887_f41551a752_14.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_18, value_21)
                        _roots.operands[-1].append(value_22)
                        local_t2p_l19888_567a5adb9f_22 = _roots.bind(_Cell(value_22))
                    value_24 = local_t2p_l19888_567a5adb9f_22.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                    _roots.operands[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _roots.operands[-1].append(value_26)
                    value_27 = local_t2p_l19886_15a279c61e_6.get()
                    _roots.operands[-1].append(value_27)
                    value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                    _roots.operands[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _roots.operands[-1].append(value_29)
                    value_30 = local_t2p_l19887_f41551a752_14.get()
                    _roots.operands[-1].append(value_30)
                    value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                    _roots.operands[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _roots.operands[-1].append(value_32)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_33 = state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.get()
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_34, value_35, value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("copyLink")
                            _roots.operands[-1].append(value_39)
                            value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_38, value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = local_t2p_l19885_db401fa680_3.get()
                            _roots.operands[-1].append(value_42)
                            value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                            _roots.operands[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = _roots.keep(_Vector([value_41, value_44], 2))
                            local_t2p_l19889_505bdb37be_45 = _roots.bind(_Cell(value_45))
                        value_47 = _roots.keep(local_t2p_l19889_505bdb37be_45)
                        value_48 = _roots.keep(value_47)
                    value_49 = _Cell(value_48)
                    _roots.operands[-1].append(value_49)
                    value_50 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_26, value_29, value_32, value_49)
                    _roots.operands[-1].append(value_50)
                    value_51 = _roots.keep(value_50)
                _roots.operands[0].append(value_51)
                return value_51
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_fab7496d13 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_fab7496d13(state, local_t2p_l19890_a83348bbe0_0, local_t2p_l19891_d1c10360e7_1, local_t2p_l19892_4d1a4faa40_2, local_t2p_l19893_8abe94fe1e_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_fab7496d13"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_fab7496d13, unit_978244ecfe9e
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_fab7496d13:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_fab7496d13 = True
    with state._heap.frame(state, (local_t2p_l19890_a83348bbe0_0, local_t2p_l19891_d1c10360e7_1, local_t2p_l19892_4d1a4faa40_2, local_t2p_l19893_8abe94fe1e_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l19893_8abe94fe1e_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l19890_a83348bbe0_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19891_d1c10360e7_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19893_8abe94fe1e_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_preload_apps_desktop_src_preload_wel_074e7b3bfe(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_22ca00ac6d = False
def fn_t2p_preload_apps_desktop_src_preload_wel_22ca00ac6d(state, local_t2p_l19894_e54beeadf6_0, local_t2p_l19895_4469934203_1, local_t2p_l19896_8113b81ce6_2, local_t2p_l19897_0408f392a5_3, local_t2p_l19898_ccaad86285_4, local_t2p_l19899_253903f79b_5):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_22ca00ac6d"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_22ca00ac6d, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_22ca00ac6d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_22ca00ac6d = True
    with state._heap.frame(state, (local_t2p_l19894_e54beeadf6_0, local_t2p_l19895_4469934203_1, local_t2p_l19896_8113b81ce6_2, local_t2p_l19897_0408f392a5_3, local_t2p_l19898_ccaad86285_4, local_t2p_l19899_253903f79b_5,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l19894_e54beeadf6_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = local_t2p_l19899_253903f79b_5.get()
                        value_13 = _storage._copy_37f69ecb266d05(value_12, False)
                        value_14 = _Cell(value_13)
                        value_15 = _Vector([value_14], 1)
                        local_t2p_l19900_e807b8a1dc_15 = _roots.bind(_Cell(value_15))
                    finally:
                        _roots.heap.poll()
                    value_17 = _roots.keep(local_t2p_l19900_e807b8a1dc_15)
                    value_18 = _roots.keep(value_17)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell("listener")
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(True)
                _roots.operands[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_9, value_11, value_19, value_20, value_21)
                _roots.operands[-1].append(value_22)
            try:
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_23)
                return value_23
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_2585a73ca2 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_2585a73ca2(state, local_t2p_l19901_e293944c3a_0, local_t2p_l19902_5da740d0f5_1, local_t2p_l19903_b21aa29a7f_2, local_t2p_l19904_5f3908859d_3, local_t2p_l19905_9f10fe13cc_4):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_2585a73ca2"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_2585a73ca2, unit_978244ecfe9e
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_2585a73ca2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_2585a73ca2 = True
    with state._heap.frame(state, (local_t2p_l19901_e293944c3a_0, local_t2p_l19902_5da740d0f5_1, local_t2p_l19903_b21aa29a7f_2, local_t2p_l19904_5f3908859d_3, local_t2p_l19905_9f10fe13cc_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l19901_e293944c3a_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _storage._copy_37f69ecb266d05(value_6, False)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = local_t2p_l19905_9f10fe13cc_4.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l19902_5da740d0f5_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _storage._copy_37f69ecb266d05(value_11, False)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = local_t2p_l19903_b21aa29a7f_2.get()
                _roots.operands[-1].append(value_14)
                value_15 = _storage._copy_37f69ecb266d05(value_14, False)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l19905_9f10fe13cc_4.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(0.0)
                _roots.operands[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_18, value_19)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l19905_9f10fe13cc_4.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(1.0)
                _roots.operands[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_23, value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = fn_t2p_preload_apps_desktop_src_preload_wel_22ca00ac6d(state, value_8, value_10, value_13, value_16, value_21, value_26)
                _roots.operands[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_a8a876638e = False
def fn_t2p_preload_apps_desktop_src_preload_wel_a8a876638e(state, local_t2p_l19906_3b2fef3770_0, local_t2p_l19907_f11bc554aa_1, local_t2p_l19908_b7cc634374_2, local_t2p_l19909_564f8f3c59_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_a8a876638e"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_a8a876638e, unit_1fd6d5a33988, unit_232313f05355, unit_41a0f735a912, unit_5f1acd6a945c, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_a8a876638e:
        from harness._translated.units.apps.desktop.src import welcome_api_12ff281a4a as unit_1fd6d5a33988
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_a8a876638e = True
    with state._heap.frame(state, (local_t2p_l19906_3b2fef3770_0, local_t2p_l19907_f11bc554aa_1, local_t2p_l19908_b7cc634374_2, local_t2p_l19909_564f8f3c59_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = _Cell("ipcRenderer")
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e(state, value_5)
                        _roots.operands[-1].append(value_6)
                        local_t2p_l19910_c6b58bd6a4_6 = _roots.bind(_Cell(value_6))
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l19910_c6b58bd6a4_6.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = "removeListener"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_10, value_13)
                        _roots.operands[-1].append(value_14)
                        local_t2p_l19911_55108cd819_14 = _roots.bind(_Cell(value_14))
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l19910_c6b58bd6a4_6.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l19911_55108cd819_14.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_18, value_21)
                        _roots.operands[-1].append(value_22)
                        local_t2p_l19912_f600585431_22 = _roots.bind(_Cell(value_22))
                    value_24 = local_t2p_l19912_f600585431_22.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                    _roots.operands[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _roots.operands[-1].append(value_26)
                    value_27 = local_t2p_l19910_c6b58bd6a4_6.get()
                    _roots.operands[-1].append(value_27)
                    value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                    _roots.operands[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _roots.operands[-1].append(value_29)
                    value_30 = local_t2p_l19911_55108cd819_14.get()
                    _roots.operands[-1].append(value_30)
                    value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                    _roots.operands[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _roots.operands[-1].append(value_32)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_33 = state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.get()
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_34, value_35, value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("state")
                            _roots.operands[-1].append(value_39)
                            value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_38, value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = local_t2p_l19906_3b2fef3770_0.get()
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _roots.operands[-1].append(value_43)
                            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = _roots.keep(_Vector([value_41, value_45], 2))
                            local_t2p_l19913_39ef81ab84_46 = _roots.bind(_Cell(value_46))
                        value_48 = _roots.keep(local_t2p_l19913_39ef81ab84_46)
                        value_49 = _roots.keep(value_48)
                    value_50 = _Cell(value_49)
                    _roots.operands[-1].append(value_50)
                    value_51 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_26, value_29, value_32, value_50)
                    _roots.operands[-1].append(value_51)
                    value_52 = _roots.keep(value_51)
            try:
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_53)
                return value_53
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_preload_wel_2794ae469f(state, local_t2p_l19914_41a0ce470a_0, local_t2p_l19915_bded31e8ff_1, local_t2p_l19916_ac05ff42d3_2, local_t2p_l19917_a7c04eb61c_3, local_t2p_l19918_29624a98c5_4):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_2794ae469f"
    with state._heap.frame(state, (local_t2p_l19914_41a0ce470a_0, local_t2p_l19915_bded31e8ff_1, local_t2p_l19916_ac05ff42d3_2, local_t2p_l19917_a7c04eb61c_3, local_t2p_l19918_29624a98c5_4,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l19914_41a0ce470a_0.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = local_t2p_l19918_29624a98c5_4.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19915_bded31e8ff_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19916_ac05ff42d3_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = fn_t2p_preload_apps_desktop_src_preload_wel_a8a876638e(state, value_7, value_9, value_12, value_15)
                _roots.operands[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_02ffd9b2d6 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_02ffd9b2d6(state, local_t2p_l19919_de5a697eae_0, local_t2p_l19920_5a5763c972_1, local_t2p_l19921_2098deb616_2, local_t2p_l19922_a280e86e8c_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_02ffd9b2d6"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_02ffd9b2d6, unit_1fd6d5a33988, unit_232313f05355, unit_41a0f735a912, unit_5f1acd6a945c, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_02ffd9b2d6:
        from harness._translated.units.apps.desktop.src import welcome_api_12ff281a4a as unit_1fd6d5a33988
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_02ffd9b2d6 = True
    with state._heap.frame(state, (local_t2p_l19919_de5a697eae_0, local_t2p_l19920_5a5763c972_1, local_t2p_l19921_2098deb616_2, local_t2p_l19922_a280e86e8c_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = _Cell("receive")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(False)
                _roots.operands[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                local_t2p_l19923_19ca76c13d_7 = _roots.bind(_Cell(value_7))
            with _roots.heap.statement_context:
                value_9 = local_t2p_l19923_19ca76c13d_7.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("receive")
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(2.0)
                _roots.operands[-1].append(value_12)
                value_13 = _Cell("")
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(False)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(True)
                _roots.operands[-1].append(value_15)
                value_16 = local_t2p_l19922_a280e86e8c_3.get()
                _roots.operands[-1].append(value_16)
                value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                def value_19(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_preload_apps_desktop_src_preload_wel_2585a73ca2(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_20 = capture0.get()
                        value_21 = _storage._copy_37f69ecb266d05(value_20, True)
                        value_22 = _Cell(value_21)
                        return value_19(value_22)
                    return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_2585a73ca2, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_2585a73ca2), (state, capture0,))
                value_23 = _roots.keep(value_19(value_18))
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_11, value_12, value_13, value_14, value_15, value_24)
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_5588_d9ef183848(state, value_10, value_26)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_28 = _Cell("ipcRenderer")
                        _roots.operands[-1].append(value_28)
                        value_29 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e(state, value_28)
                        _roots.operands[-1].append(value_29)
                        local_t2p_l19924_dae1d5d681_29 = _roots.bind(_Cell(value_29))
                    with _roots.heap.statement_context:
                        value_31 = local_t2p_l19924_dae1d5d681_29.get()
                        _roots.operands[-1].append(value_31)
                        value_32 = _storage._copy_37f69ecb266d05(value_31, False)
                        _roots.operands[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _roots.operands[-1].append(value_33)
                        value_34 = "on"
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_34,))
                        _roots.operands[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _roots.operands[-1].append(value_36)
                        value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_33, value_36)
                        _roots.operands[-1].append(value_37)
                        local_t2p_l19925_30576eb5d1_37 = _roots.bind(_Cell(value_37))
                    with _roots.heap.statement_context:
                        value_39 = local_t2p_l19924_dae1d5d681_29.get()
                        _roots.operands[-1].append(value_39)
                        value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                        _roots.operands[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _roots.operands[-1].append(value_41)
                        value_42 = local_t2p_l19925_30576eb5d1_37.get()
                        _roots.operands[-1].append(value_42)
                        value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                        _roots.operands[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _roots.operands[-1].append(value_44)
                        value_45 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_41, value_44)
                        _roots.operands[-1].append(value_45)
                        local_t2p_l19926_3a037cb48d_45 = _roots.bind(_Cell(value_45))
                    value_47 = local_t2p_l19926_3a037cb48d_45.get()
                    _roots.operands[-1].append(value_47)
                    value_48 = _storage._copy_37f69ecb266d05(value_47, False)
                    _roots.operands[-1].append(value_48)
                    value_49 = _Cell(value_48)
                    _roots.operands[-1].append(value_49)
                    value_50 = local_t2p_l19924_dae1d5d681_29.get()
                    _roots.operands[-1].append(value_50)
                    value_51 = _storage._copy_37f69ecb266d05(value_50, False)
                    _roots.operands[-1].append(value_51)
                    value_52 = _Cell(value_51)
                    _roots.operands[-1].append(value_52)
                    value_53 = local_t2p_l19925_30576eb5d1_37.get()
                    _roots.operands[-1].append(value_53)
                    value_54 = _storage._copy_37f69ecb266d05(value_53, False)
                    _roots.operands[-1].append(value_54)
                    value_55 = _Cell(value_54)
                    _roots.operands[-1].append(value_55)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_56 = state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.get()
                            _roots.operands[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _roots.operands[-1].append(value_57)
                            value_58 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_58)
                            value_59 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_59)
                            value_60 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_57, value_58, value_59)
                            _roots.operands[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _roots.operands[-1].append(value_61)
                            value_62 = _Cell("state")
                            _roots.operands[-1].append(value_62)
                            value_63 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_61, value_62)
                            _roots.operands[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _roots.operands[-1].append(value_64)
                            value_65 = local_t2p_l19923_19ca76c13d_7.get()
                            _roots.operands[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _roots.operands[-1].append(value_66)
                            value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_4964____3ca321c86b(state, value_66)
                            _roots.operands[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _roots.operands[-1].append(value_68)
                            value_69 = _roots.keep(_Vector([value_64, value_68], 2))
                            local_t2p_l19927_2681b35d7b_69 = _roots.bind(_Cell(value_69))
                        value_71 = _roots.keep(local_t2p_l19927_2681b35d7b_69)
                        value_72 = _roots.keep(value_71)
                    value_73 = _Cell(value_72)
                    _roots.operands[-1].append(value_73)
                    value_74 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_49, value_52, value_55, value_73)
                    _roots.operands[-1].append(value_74)
                    value_75 = _roots.keep(value_74)
            with _roots.heap.statement_context:
                value_76 = _Cell("")
                _roots.operands[-1].append(value_76)
                value_77 = _Cell(0.0)
                _roots.operands[-1].append(value_77)
                value_78 = _Cell("() => { ipcRenderer.removeListener(WELCOME_IPC.state, receive) }")
                _roots.operands[-1].append(value_78)
                value_79 = _Cell(False)
                _roots.operands[-1].append(value_79)
                value_80 = _Cell(True)
                _roots.operands[-1].append(value_80)
                value_81 = local_t2p_l19923_19ca76c13d_7.get()
                _roots.operands[-1].append(value_81)
                value_82 = _Cell(value_81)
                _roots.operands[-1].append(value_82)
                def value_83(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn_t2p_preload_apps_desktop_src_preload_wel_2794ae469f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_84 = capture0.get()
                        value_85 = _Cell(value_84)
                        return value_83(value_85)
                    return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_2794ae469f, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_2794ae469f), (state, capture0,))
                value_86 = _roots.keep(value_83(value_82))
                value_87 = _Cell(value_86)
                _roots.operands[-1].append(value_87)
                value_88 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceCallable_58683____e8812f9571(state, value_76, value_77, value_78, value_79, value_80, value_87)
                _roots.operands[-1].append(value_88)
                _roots.operands[0].append(value_88)
                return value_88
            try:
                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[0].append(value_89)
                return value_89
            finally:
                _roots.heap.poll()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_8a113f54b1 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_8a113f54b1(state, local_t2p_l19928_85b25d0ed4_0, local_t2p_l19929_31be5febe2_1, local_t2p_l19930_09550c697d_2, local_t2p_l19931_cda09e1b94_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_8a113f54b1"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_8a113f54b1, unit_978244ecfe9e
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_8a113f54b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_8a113f54b1 = True
    with state._heap.frame(state, (local_t2p_l19928_85b25d0ed4_0, local_t2p_l19929_31be5febe2_1, local_t2p_l19930_09550c697d_2, local_t2p_l19931_cda09e1b94_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l19931_cda09e1b94_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l19928_85b25d0ed4_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19929_31be5febe2_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19931_cda09e1b94_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_preload_apps_desktop_src_preload_wel_02ffd9b2d6(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_a11057592c = False
def fn_t2p_preload_apps_desktop_src_preload_wel_a11057592c(state, local_t2p_l19932_8d7776b9d2_0, local_t2p_l19933_a62d40f1e6_1, local_t2p_l19934_726294e828_2, local_t2p_l19935_19d906bfb5_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_a11057592c"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_a11057592c, unit_1fd6d5a33988, unit_232313f05355, unit_41a0f735a912, unit_5f1acd6a945c, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_a11057592c:
        from harness._translated.units.apps.desktop.src import welcome_api_12ff281a4a as unit_1fd6d5a33988
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_a11057592c = True
    with state._heap.frame(state, (local_t2p_l19932_8d7776b9d2_0, local_t2p_l19933_a62d40f1e6_1, local_t2p_l19934_726294e828_2, local_t2p_l19935_19d906bfb5_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_5 = _Cell("ipcRenderer")
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e(state, value_5)
                        _roots.operands[-1].append(value_6)
                        local_t2p_l19936_dcf9e2a902_6 = _roots.bind(_Cell(value_6))
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l19936_dcf9e2a902_6.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _storage._copy_37f69ecb266d05(value_8, False)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = "invoke"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_10, value_13)
                        _roots.operands[-1].append(value_14)
                        local_t2p_l19937_350e7c7c2e_14 = _roots.bind(_Cell(value_14))
                    with _roots.heap.statement_context:
                        value_16 = local_t2p_l19936_dcf9e2a902_6.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._copy_37f69ecb266d05(value_16, False)
                        _roots.operands[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = local_t2p_l19937_350e7c7c2e_14.get()
                        _roots.operands[-1].append(value_19)
                        value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                        _roots.operands[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _roots.operands[-1].append(value_21)
                        value_22 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_18, value_21)
                        _roots.operands[-1].append(value_22)
                        local_t2p_l19938_7f41fb679d_22 = _roots.bind(_Cell(value_22))
                    value_24 = local_t2p_l19938_7f41fb679d_22.get()
                    _roots.operands[-1].append(value_24)
                    value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                    _roots.operands[-1].append(value_25)
                    value_26 = _Cell(value_25)
                    _roots.operands[-1].append(value_26)
                    value_27 = local_t2p_l19936_dcf9e2a902_6.get()
                    _roots.operands[-1].append(value_27)
                    value_28 = _storage._copy_37f69ecb266d05(value_27, False)
                    _roots.operands[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _roots.operands[-1].append(value_29)
                    value_30 = local_t2p_l19937_350e7c7c2e_14.get()
                    _roots.operands[-1].append(value_30)
                    value_31 = _storage._copy_37f69ecb266d05(value_30, False)
                    _roots.operands[-1].append(value_31)
                    value_32 = _Cell(value_31)
                    _roots.operands[-1].append(value_32)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_33 = state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.get()
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_36)
                            value_37 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_34, value_35, value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("saveApiKey")
                            _roots.operands[-1].append(value_39)
                            value_40 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_38, value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _roots.operands[-1].append(value_41)
                            value_42 = local_t2p_l19935_19d906bfb5_3.get()
                            _roots.operands[-1].append(value_42)
                            value_43 = _storage._copy_37f69ecb266d05(value_42, False)
                            _roots.operands[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _roots.operands[-1].append(value_44)
                            value_45 = _roots.keep(_Vector([value_41, value_44], 2))
                            local_t2p_l19939_439619347f_45 = _roots.bind(_Cell(value_45))
                        value_47 = _roots.keep(local_t2p_l19939_439619347f_45)
                        value_48 = _roots.keep(value_47)
                    value_49 = _Cell(value_48)
                    _roots.operands[-1].append(value_49)
                    value_50 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_26, value_29, value_32, value_49)
                    _roots.operands[-1].append(value_50)
                    value_51 = _roots.keep(value_50)
                _roots.operands[0].append(value_51)
                return value_51
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_c17f6292bb = False
def fn_t2p_preload_apps_desktop_src_preload_wel_c17f6292bb(state, local_t2p_l19940_562ac70b05_0, local_t2p_l19941_bea29ccddc_1, local_t2p_l19942_eba80dcb4f_2, local_t2p_l19943_986f6d5f52_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_c17f6292bb"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_c17f6292bb, unit_978244ecfe9e
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_c17f6292bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_c17f6292bb = True
    with state._heap.frame(state, (local_t2p_l19940_562ac70b05_0, local_t2p_l19941_bea29ccddc_1, local_t2p_l19942_eba80dcb4f_2, local_t2p_l19943_986f6d5f52_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l19943_986f6d5f52_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l19940_562ac70b05_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19941_bea29ccddc_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l19943_986f6d5f52_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_t2p_preload_apps_desktop_src_preload_wel_a11057592c(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_a7a85bef92 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_a7a85bef92(state, local_t2p_l19944_9ef2340285_0, local_t2p_l19945_cc6ca387a2_1, local_t2p_l19946_5636d3cfb7_2):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_a7a85bef92"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_a7a85bef92, unit_1fd6d5a33988, unit_232313f05355, unit_41a0f735a912, unit_5f1acd6a945c, unit_8bbb157562b1, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_a7a85bef92:
        from harness._translated.units.apps.desktop.src import welcome_api_12ff281a4a as unit_1fd6d5a33988
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_electron.runtime.units.runtime_source import electron_preload_fb9729d465 as unit_41a0f735a912
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_a7a85bef92 = True
    with state._heap.frame(state, (local_t2p_l19944_9ef2340285_0, local_t2p_l19945_cc6ca387a2_1, local_t2p_l19946_5636d3cfb7_2,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = _Cell("ipcRenderer")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_41a0f735a912.fn_t2p_rt_electron_preload_ts_jsPreloadBind_3294c0ac6e(state, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l19947_3f9f63a9fa_5 = _roots.bind(_Cell(value_5))
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l19947_3f9f63a9fa_5.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = "invoke"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_9, value_12)
                        _roots.operands[-1].append(value_13)
                        local_t2p_l19948_ee5364eb67_13 = _roots.bind(_Cell(value_13))
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l19947_3f9f63a9fa_5.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l19948_ee5364eb67_13.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_17, value_20)
                        _roots.operands[-1].append(value_21)
                        local_t2p_l19949_19fbe6c843_21 = _roots.bind(_Cell(value_21))
                    value_23 = local_t2p_l19949_19fbe6c843_21.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = local_t2p_l19947_3f9f63a9fa_5.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l19948_ee5364eb67_13.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_32 = state.global_t2p_preload_apps_desktop_src_welcome_api_1f18d38ed1.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell("WELCOME_IPC")
                            _roots.operands[-1].append(value_35)
                            value_36 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_b936ff0b3e(state, value_33, value_34, value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell("skip")
                            _roots.operands[-1].append(value_38)
                            value_39 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_37, value_38)
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _roots.keep(_Vector([value_40], 1))
                            local_t2p_l19950_ecf89e7da3_41 = _roots.bind(_Cell(value_41))
                        value_43 = _roots.keep(local_t2p_l19950_ecf89e7da3_41)
                        value_44 = _roots.keep(value_43)
                    value_45 = _Cell(value_44)
                    _roots.operands[-1].append(value_45)
                    value_46 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_25, value_28, value_31, value_45)
                    _roots.operands[-1].append(value_46)
                    value_47 = _roots.keep(value_46)
                _roots.operands[0].append(value_47)
                return value_47
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_preload_wel_c29108638f(state, local_t2p_l19951_6a91135d86_0, local_t2p_l19952_6e74abc642_1, local_t2p_l19953_3a13f14596_2, local_t2p_l19954_f2e58fc609_3):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_c29108638f"
    with state._heap.frame(state, (local_t2p_l19951_6a91135d86_0, local_t2p_l19952_6e74abc642_1, local_t2p_l19953_3a13f14596_2, local_t2p_l19954_f2e58fc609_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l19954_f2e58fc609_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l19951_6a91135d86_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l19952_6e74abc642_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = fn_t2p_preload_apps_desktop_src_preload_wel_a7a85bef92(state, value_6, value_9, value_12)
                _roots.operands[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_preload_wel_e8f6e53aa9(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_e8f6e53aa9"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_t2p_preload_apps_desktop_src_preload_wel_147f495f03.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_9d15e7940b = False
def fn_t2p_preload_apps_desktop_src_preload_wel_9d15e7940b(state) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_9d15e7940b"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_9d15e7940b, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_9d15e7940b:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_9d15e7940b = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_preload_apps_desktop_src_preload_wel_147f495f03.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn_t2p_preload_apps_desktop_src_preload_wel_23011b110e(state)
                    def clone():
                        return value_3()
                    return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_23011b110e, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_23011b110e), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn_t2p_preload_apps_desktop_src_preload_wel_fb8b0c60eb(state)
                    def clone():
                        return value_6()
                    return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_fb8b0c60eb, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_fb8b0c60eb), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4344__8682efb106(state, value_2, value_5, value_8)
            with _roots.heap.statement_context:
                value_10 = state.global_t2p_preload_apps_desktop_src_preload_wel_147f495f03.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn_t2p_preload_apps_desktop_src_preload_wel_1e78e856db(state)
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_1e78e856db, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_1e78e856db), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn_t2p_preload_apps_desktop_src_preload_wel_ab03cda85d(state)
                    def clone():
                        return value_15()
                    return _Function(fn_t2p_preload_apps_desktop_src_preload_wel_ab03cda85d, invoke, clone, state._function_code(fn_t2p_preload_apps_desktop_src_preload_wel_ab03cda85d), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_7bc7c24c4f(state, value_11, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_0451ddb179 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_0451ddb179(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_0451ddb179"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_0451ddb179, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_0451ddb179:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_0451ddb179 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("prefix")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_759f8cc2c3 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_759f8cc2c3(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_759f8cc2c3"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_759f8cc2c3, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_759f8cc2c3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_759f8cc2c3 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("locale")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_ab8bb67505 = False
def fn_t2p_preload_apps_desktop_src_preload_wel_ab8bb67505(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_ab8bb67505"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_ab8bb67505, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_ab8bb67505:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_ab8bb67505 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("api")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_preload_apps_desktop_src_preload_wel_a78994074f = False
def fn_t2p_preload_apps_desktop_src_preload_wel_a78994074f(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_a78994074f"
    global _linked_fn_t2p_preload_apps_desktop_src_preload_wel_a78994074f, unit_fa6768f26563
    if not _linked_fn_t2p_preload_apps_desktop_src_preload_wel_a78994074f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_preload_apps_desktop_src_preload_wel_a78994074f = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l46326_50459230dd_1 = _roots.bind(_Cell(value_1))
                    finally:
                        _roots.heap.poll()
                    value_3 = _roots.keep(local_t2p_l46326_50459230dd_1)
                    value_4 = _roots.keep(value_3)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_1953____34eac2a8bd(state, value_5)
                _roots.operands[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_preload_wel_defce655f0(state) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_defce655f0"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_preload_apps_desktop_src_preload_wel_9d15e7940b(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_preload_wel_7899689816(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_7899689816"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_preload_apps_desktop_src_preload_wel_0451ddb179(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_preload_wel_6c2d2271a0(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_6c2d2271a0"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_preload_apps_desktop_src_preload_wel_759f8cc2c3(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_preload_wel_897ffb5042(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_897ffb5042"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_preload_apps_desktop_src_preload_wel_ab8bb67505(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_preload_wel_c4ff690c85(state):
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_c4ff690c85"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_preload_apps_desktop_src_preload_wel_a78994074f(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_preload_apps_desktop_src_preload_wel_63329b8576(state) -> None:
    "Generated function: fn_t2p_preload_apps_desktop_src_preload_wel_63329b8576"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_t2p_preload_apps_desktop_src_preload_wel_defce655f0(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
