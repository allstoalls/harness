# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_web_document_t_bf76ef6424 = False
def fn_t2p_main_apps_desktop_src_web_document_t_bf76ef6424(state, local_t2p_l21980_51cfabbca2_0, local_t2p_l21981_d272105370_1):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_bf76ef6424"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_bf76ef6424, unit_5e91689f0f2f, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_bf76ef6424:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_1 as unit_5e91689f0f2f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_bf76ef6424 = True
    with state._heap.frame(state, (local_t2p_l21980_51cfabbca2_0, local_t2p_l21981_d272105370_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21980_51cfabbca2_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21981_d272105370_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l21982_4bc7f9dcc9_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_12 = local_t2p_l21982_4bc7f9dcc9_8.get()
                            _roots.operands[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _roots.operands[-1].append(value_13)
                            value_14 = _Cell("@t2:async:863:879:parameterInput")
                            _roots.operands[-1].append(value_14)
                            value_15 = local_t2p_l21981_d272105370_1.get()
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
                            value_21 = local_t2p_l21982_4bc7f9dcc9_8.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell("@t2:async:881:893:parameterInput")
                            _roots.operands[-1].append(value_23)
                            value_24 = local_t2p_l21981_d272105370_1.get()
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
                            value_30 = local_t2p_l21982_4bc7f9dcc9_8.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell("request_863")
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell("request")
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(True)
                            _roots.operands[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_31, value_32, value_33, value_34)
                        with _roots.heap.statement_context:
                            value_36 = local_t2p_l21982_4bc7f9dcc9_8.get()
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = _Cell("root_881")
                            _roots.operands[-1].append(value_38)
                            value_39 = _Cell("root")
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(True)
                            _roots.operands[-1].append(value_40)
                            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_37, value_38, value_39, value_40)
                        with _roots.heap.statement_context:
                            value_42 = local_t2p_l21982_4bc7f9dcc9_8.get()
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _roots.operands[-1].append(value_43)
                            def value_44():
                                def invoke(argument0):
                                    return unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_6ac368c29a(state, _Cell(argument0))
                                def clone():
                                    return value_44()
                                return _Function(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_6ac368c29a, invoke, clone, state._function_code(unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_6ac368c29a), (state, ))
                            value_45 = _roots.keep(value_44())
                            value_46 = _Cell(value_45)
                            _roots.operands[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_43, value_46)
                            _roots.operands[-1].append(value_47)
                            raise _Return(value_47)
                    except _Thrown as value_11:
                        if value_11.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l21983_5f3ed005cf_47 = _roots.bind(_Cell(value_11.value))
                                with _roots.heap.statement_context:
                                    value_49 = local_t2p_l21982_4bc7f9dcc9_8.get()
                                    _roots.operands[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _roots.operands[-1].append(value_50)
                                    value_51 = local_t2p_l21983_5f3ed005cf_47.get()
                                    _roots.operands[-1].append(value_51)
                                    value_52 = _storage._copy_37f69ecb266d05(value_51, False)
                                    _roots.operands[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _roots.operands[-1].append(value_53)
                                    value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_50, value_53)
                                with _roots.heap.statement_context:
                                    value_55 = local_t2p_l21982_4bc7f9dcc9_8.get()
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

_linked_fn_t2p_main_apps_desktop_src_web_document_t_2de69089f9 = False
def fn_t2p_main_apps_desktop_src_web_document_t_2de69089f9(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_2de69089f9"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_2de69089f9, unit_5f1acd6a945c, unit_82c9f220f41e, unit_fa6768f26563
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_2de69089f9:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.desktop.src import web_document_7be508c1c6 as unit_82c9f220f41e
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_2de69089f9 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = state.global_t2p_main_apps_desktop_src_web_document_t_0120dac804.get()
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(value_1)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2525___67993e160d(state, value_2)
            with _roots.heap.statement_context:
                value_4 = state.global_t2p_main_apps_desktop_src_web_document_t_0120dac804.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_94_0f9f9ae2ac(state, value_5)
            with _roots.heap.statement_context:
                value_7 = state.global_t2p_main_apps_desktop_src_web_document_t_0120dac804.get()
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_12817____6ce2d8e4df(state, value_8)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_18d6e91905 = False
def fn_t2p_main_apps_desktop_src_web_document_t_18d6e91905(state, local_t2p_l22001_b7f2941ee2_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_18d6e91905"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_18d6e91905, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_18d6e91905:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_18d6e91905 = True
    with state._heap.frame(state, (local_t2p_l22001_b7f2941ee2_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22001_b7f2941ee2_0.get()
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

_linked_fn_t2p_main_apps_desktop_src_web_document_t_bf20463565 = False
def fn_t2p_main_apps_desktop_src_web_document_t_bf20463565(state, local_t2p_l22033_996f2a7136_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_bf20463565"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_bf20463565, unit_a28d0c353178, unit_c20380890349
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_bf20463565:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_4 as unit_c20380890349
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_bf20463565 = True
    with state._heap.frame(state, (local_t2p_l22033_996f2a7136_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22033_996f2a7136_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l22033_996f2a7136_0.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                        _roots.operands[-1].append(value_6)
                        local_t2p_l22034_873e97ab98_6 = _roots.bind(_Cell(value_6))
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l22033_996f2a7136_0.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell("body_1383")
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_3890____640a1c3648(state, value_9, value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = local_t2p_l22034_873e97ab98_6.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _storage._copy_37f69ecb266d05(value_13, False)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_5157____f3be5c3a12(state, value_12, value_15)
                    value_17 = local_t2p_l22034_873e97ab98_6.get()
                    _roots.operands[-1].append(value_17)
                    value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                    _roots.operands[-1].append(value_18)
                    value_19 = _roots.keep(value_18)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_20)
            with _roots.heap.statement_context:
                value_22 = local_t2p_l22033_996f2a7136_0.get()
                _roots.operands[-1].append(value_22)
                value_23 = _Cell(value_22)
                _roots.operands[-1].append(value_23)
                def value_24():
                    def invoke(argument0):
                        return unit_c20380890349.fn_t2p_main_apps_desktop_src_web_document_t_a74507f56b(state, _Cell(argument0))
                    def clone():
                        return value_24()
                    return _Function(unit_c20380890349.fn_t2p_main_apps_desktop_src_web_document_t_a74507f56b, invoke, clone, state._function_code(unit_c20380890349.fn_t2p_main_apps_desktop_src_web_document_t_a74507f56b), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_23, value_26)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_925fb7d0cb = False
def fn_t2p_main_apps_desktop_src_web_document_t_925fb7d0cb(state, local_t2p_l22038_6a98f31530_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_925fb7d0cb"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_925fb7d0cb, unit_3752c4612e87, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_925fb7d0cb:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_b as unit_3752c4612e87
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_925fb7d0cb = True
    with state._heap.frame(state, (local_t2p_l22038_6a98f31530_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22038_6a98f31530_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_2c3cc723e5(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_2c3cc723e5, invoke, clone, state._function_code(unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_2c3cc723e5), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_3, value_6)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_41739f1d57 = False
def fn_t2p_main_apps_desktop_src_web_document_t_41739f1d57(state, local_t2p_l22051_f7b7180c89_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_41739f1d57"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_41739f1d57, unit_a28d0c353178, unit_dab6a25f0a7d
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_41739f1d57:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_2 as unit_dab6a25f0a7d
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_41739f1d57 = True
    with state._heap.frame(state, (local_t2p_l22051_f7b7180c89_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22051_f7b7180c89_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("directory_1265")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22051_f7b7180c89_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22051_f7b7180c89_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_2f9b560e66(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_2f9b560e66, invoke, clone, state._function_code(unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_2f9b560e66), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_d5d6572322 = False
def fn_t2p_main_apps_desktop_src_web_document_t_d5d6572322(state, local_t2p_l22067_e49ebe5cc7_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_d5d6572322"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_d5d6572322, unit_0e7b2033a4cd, unit_44c9e58930c8, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_d5d6572322:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_c as unit_0e7b2033a4cd
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_5 as unit_44c9e58930c8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_d5d6572322 = True
    with state._heap.frame(state, (local_t2p_l22067_e49ebe5cc7_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22067_e49ebe5cc7_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_0ca2cef9ae(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_0ca2cef9ae, invoke, clone, state._function_code(unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_0ca2cef9ae), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncPushCatch_11335___542c7ba3f0(state, value_3, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l22067_e49ebe5cc7_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_4f5e87d8a3(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_4f5e87d8a3, invoke, clone, state._function_code(unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_4f5e87d8a3), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_f9ea727ae1 = False
def fn_t2p_main_apps_desktop_src_web_document_t_f9ea727ae1(state, local_t2p_l22072_6f58894f33_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_f9ea727ae1"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_f9ea727ae1, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_f9ea727ae1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_f9ea727ae1 = True
    with state._heap.frame(state, (local_t2p_l22072_6f58894f33_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22072_6f58894f33_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22072_6f58894f33_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_9986____3ad9493402(state, value_3, value_7)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_859279f15a = False
def fn_t2p_main_apps_desktop_src_web_document_t_859279f15a(state, local_t2p_l22088_8731dfd3c9_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_859279f15a"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_859279f15a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_859279f15a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_859279f15a = True
    with state._heap.frame(state, (local_t2p_l22088_8731dfd3c9_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22088_8731dfd3c9_0.get()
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

_linked_fn_t2p_main_apps_desktop_src_web_document_t_65a74b3820 = False
def fn_t2p_main_apps_desktop_src_web_document_t_65a74b3820(state, local_t2p_l22114_83e5e071db_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_65a74b3820"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_65a74b3820, unit_3752c4612e87, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_65a74b3820:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_b as unit_3752c4612e87
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_65a74b3820 = True
    with state._heap.frame(state, (local_t2p_l22114_83e5e071db_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22114_83e5e071db_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("cookie_2236")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22114_83e5e071db_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22114_83e5e071db_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_fcf1438690(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_fcf1438690, invoke, clone, state._function_code(unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_fcf1438690), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_975cfd71be = False
def fn_t2p_main_apps_desktop_src_web_document_t_975cfd71be(state, local_t2p_l22165_c451cb5614_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_975cfd71be"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_975cfd71be, unit_a28d0c353178, unit_dab6a25f0a7d
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_975cfd71be:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_2 as unit_dab6a25f0a7d
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_975cfd71be = True
    with state._heap.frame(state, (local_t2p_l22165_c451cb5614_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22165_c451cb5614_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22165_c451cb5614_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell("@t2:async:3188:3212:parameterInput")
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22165_c451cb5614_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_a0a624e842(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_a0a624e842, invoke, clone, state._function_code(unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_a0a624e842), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_d52f39972e = False
def fn_t2p_main_apps_desktop_src_web_document_t_d52f39972e(state, local_t2p_l22198_725c61014f_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_d52f39972e"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_d52f39972e, unit_652154849734, unit_8bbb157562b1, unit_a28d0c353178, unit_be1e21d1ef0d, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_d52f39972e:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_e as unit_652154849734
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_d52f39972e = True
    with state._heap.frame(state, (local_t2p_l22198_725c61014f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22198_725c61014f_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("fetch")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(True)
                _roots.operands[-1].append(value_5)
                value_6 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_10 = local_t2p_l22198_725c61014f_0.get()
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell("target_4933")
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_11, value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = local_t2p_l22198_725c61014f_0.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell("init_5201")
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_16, value_17)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = _roots.keep(_Vector([value_14, value_19], 2))
                        local_t2p_l22199_1d30422a8c_20 = _roots.bind(_Cell(value_20))
                    value_22 = _roots.keep(local_t2p_l22199_1d30422a8c_20)
                    value_23 = _roots.keep(value_22)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = _Cell("fetch")
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(True)
                _roots.operands[-1].append(value_26)
                value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_7, value_9, value_24, value_25, value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_28)
            with _roots.heap.statement_context:
                value_30 = local_t2p_l22198_725c61014f_0.get()
                _roots.operands[-1].append(value_30)
                value_31 = _Cell(value_30)
                _roots.operands[-1].append(value_31)
                def value_32():
                    def invoke(argument0):
                        return unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_69968406e3(state, _Cell(argument0))
                    def clone():
                        return value_32()
                    return _Function(unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_69968406e3, invoke, clone, state._function_code(unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_69968406e3), (state, ))
                value_33 = _roots.keep(value_32())
                value_34 = _Cell(value_33)
                _roots.operands[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_31, value_34)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_d91e17903e = False
def fn_t2p_main_apps_desktop_src_web_document_t_d91e17903e(state, local_t2p_l22213_e5b38a8e45_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_d91e17903e"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_d91e17903e, unit_89c14bc7799f, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_d91e17903e:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_a as unit_89c14bc7799f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_d91e17903e = True
    with state._heap.frame(state, (local_t2p_l22213_e5b38a8e45_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22213_e5b38a8e45_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("name_5084")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22213_e5b38a8e45_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22213_e5b38a8e45_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_48dee685ca(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_48dee685ca, invoke, clone, state._function_code(unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_48dee685ca), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_3cdb7e901b = False
def fn_t2p_main_apps_desktop_src_web_document_t_3cdb7e901b(state, local_t2p_l22216_45929696d1_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_3cdb7e901b"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_3cdb7e901b, unit_0e7b2033a4cd, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_3cdb7e901b:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_c as unit_0e7b2033a4cd
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_3cdb7e901b = True
    with state._heap.frame(state, (local_t2p_l22216_45929696d1_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22216_45929696d1_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22216_45929696d1_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("")
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_10530__28f40c1009(state, value_3, value_7, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22216_45929696d1_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_7290d77f41(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_7290d77f41, invoke, clone, state._function_code(unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_7290d77f41), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_90a99f0190 = False
def fn_t2p_main_apps_desktop_src_web_document_t_90a99f0190(state, local_t2p_l22238_22c6baf88b_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_90a99f0190"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_90a99f0190, unit_5168c8e763fe, unit_978244ecfe9e, unit_a28d0c353178, unit_cde0abf33f19
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_90a99f0190:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_8 as unit_5168c8e763fe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_7 as unit_cde0abf33f19
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_90a99f0190 = True
    with state._heap.frame(state, (local_t2p_l22238_22c6baf88b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22238_22c6baf88b_0.get()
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
                        value_7 = local_t2p_l22238_22c6baf88b_0.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return unit_cde0abf33f19.fn_t2p_main_apps_desktop_src_web_document_t_2a0996d024(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(unit_cde0abf33f19.fn_t2p_main_apps_desktop_src_web_document_t_2a0996d024, invoke, clone, state._function_code(unit_cde0abf33f19.fn_t2p_main_apps_desktop_src_web_document_t_2a0996d024), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_8, value_11)
                else:
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l22238_22c6baf88b_0.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15():
                            def invoke(argument0):
                                return unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_4bef70c425(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_4bef70c425, invoke, clone, state._function_code(unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_4bef70c425), (state, ))
                        value_16 = _roots.keep(value_15())
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_142e89ae86 = False
def fn_t2p_main_apps_desktop_src_web_document_t_142e89ae86(state):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_142e89ae86"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_142e89ae86, unit_44c9e58930c8, unit_8bbb157562b1
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_142e89ae86:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_5 as unit_44c9e58930c8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_142e89ae86 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("t2p_main_apps_desktop_src_web_document_ts:4657")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell("forwardWebRequest")
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(3.0)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0, argument1):
                        return unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_9f361a51ac(state, _Cell(argument0), _Cell(argument1))
                    def clone():
                        return value_4()
                    return _Function(unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_9f361a51ac, invoke, clone, state._function_code(unit_44c9e58930c8.fn_t2p_main_apps_desktop_src_web_document_t_9f361a51ac), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleAsyncFunction_610_705955a8dd(state, value_1, value_2, value_3, value_6)
                _roots.operands[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_c10da4475d = False
def fn_t2p_main_apps_desktop_src_web_document_t_c10da4475d(state) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_c10da4475d"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_c10da4475d, unit_cde0abf33f19
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_c10da4475d:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_7 as unit_cde0abf33f19
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_c10da4475d = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_cde0abf33f19.fn_t2p_main_apps_desktop_src_web_document_t_1d133fdeb8(state)
                return value_1
            return None
        except _Return as returned:
            return returned.value
