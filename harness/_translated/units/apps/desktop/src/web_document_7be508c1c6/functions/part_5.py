# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_web_document_t_8d08f06669 = False
def fn_t2p_main_apps_desktop_src_web_document_t_8d08f06669(state, local_t2p_l21984_a9ef212be4_0, local_t2p_l21985_c3fa961411_1):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_8d08f06669"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_8d08f06669, unit_978244ecfe9e, unit_a28d0c353178, unit_dab6a25f0a7d
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_8d08f06669:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_2 as unit_dab6a25f0a7d
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_8d08f06669 = True
    with state._heap.frame(state, (local_t2p_l21984_a9ef212be4_0, local_t2p_l21985_c3fa961411_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21984_a9ef212be4_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21985_c3fa961411_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l21986_45a8ae7126_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_12 = local_t2p_l21986_45a8ae7126_8.get()
                            _roots.operands[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _roots.operands[-1].append(value_13)
                            value_14 = _Cell("@t2:async:2136:2147:parameterInput")
                            _roots.operands[-1].append(value_14)
                            value_15 = local_t2p_l21985_c3fa961411_1.get()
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
                            value_21 = local_t2p_l21986_45a8ae7126_8.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell("url_2136")
                            _roots.operands[-1].append(value_23)
                            value_24 = _Cell("url")
                            _roots.operands[-1].append(value_24)
                            value_25 = _Cell(True)
                            _roots.operands[-1].append(value_25)
                            value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_22, value_23, value_24, value_25)
                        with _roots.heap.statement_context:
                            value_27 = local_t2p_l21986_45a8ae7126_8.get()
                            _roots.operands[-1].append(value_27)
                            value_28 = _Cell(value_27)
                            _roots.operands[-1].append(value_28)
                            def value_29():
                                def invoke(argument0):
                                    return unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_1dd97e2280(state, _Cell(argument0))
                                def clone():
                                    return value_29()
                                return _Function(unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_1dd97e2280, invoke, clone, state._function_code(unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_1dd97e2280), (state, ))
                            value_30 = _roots.keep(value_29())
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_28, value_31)
                            _roots.operands[-1].append(value_32)
                            raise _Return(value_32)
                    except _Thrown as value_11:
                        if value_11.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l21987_7e4c7b31dd_32 = _roots.bind(_Cell(value_11.value))
                                with _roots.heap.statement_context:
                                    value_34 = local_t2p_l21986_45a8ae7126_8.get()
                                    _roots.operands[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _roots.operands[-1].append(value_35)
                                    value_36 = local_t2p_l21987_7e4c7b31dd_32.get()
                                    _roots.operands[-1].append(value_36)
                                    value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                                    _roots.operands[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _roots.operands[-1].append(value_38)
                                    value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_35, value_38)
                                with _roots.heap.statement_context:
                                    value_40 = local_t2p_l21986_45a8ae7126_8.get()
                                    _roots.operands[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _roots.operands[-1].append(value_41)
                                    value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_41)
                                    _roots.operands[-1].append(value_42)
                                    raise _Return(value_42)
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

_linked_fn_t2p_main_apps_desktop_src_web_document_t_9f361a51ac = False
def fn_t2p_main_apps_desktop_src_web_document_t_9f361a51ac(state, local_t2p_l21992_7909798336_0, local_t2p_l21993_2c6f4134b0_1):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_9f361a51ac"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_9f361a51ac, unit_7124c91980c3, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_9f361a51ac:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_d as unit_7124c91980c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_9f361a51ac = True
    with state._heap.frame(state, (local_t2p_l21992_7909798336_0, local_t2p_l21993_2c6f4134b0_1,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_3 = local_t2p_l21992_7909798336_0.get()
                _roots.operands[-1].append(value_3)
                value_4 = _storage._copy_37f69ecb266d05(value_3, False)
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = local_t2p_l21993_2c6f4134b0_1.get()
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_3067___a93cfee9ba(state, value_5, value_7)
                _roots.operands[-1].append(value_8)
                local_t2p_l21994_19cee5a041_8 = _roots.bind(_Cell(value_8))
            with _roots.heap.statement_context:
                value_10 = _roots.keep(None)
                try:
                    try:
                        with _roots.heap.statement_context:
                            value_12 = local_t2p_l21994_19cee5a041_8.get()
                            _roots.operands[-1].append(value_12)
                            value_13 = _Cell(value_12)
                            _roots.operands[-1].append(value_13)
                            value_14 = _Cell("@t2:async:4675:4691:parameterInput")
                            _roots.operands[-1].append(value_14)
                            value_15 = local_t2p_l21993_2c6f4134b0_1.get()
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
                            value_21 = local_t2p_l21994_19cee5a041_8.get()
                            _roots.operands[-1].append(value_21)
                            value_22 = _Cell(value_21)
                            _roots.operands[-1].append(value_22)
                            value_23 = _Cell("@t2:async:4693:4705:parameterInput")
                            _roots.operands[-1].append(value_23)
                            value_24 = local_t2p_l21993_2c6f4134b0_1.get()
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
                            value_30 = local_t2p_l21994_19cee5a041_8.get()
                            _roots.operands[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _roots.operands[-1].append(value_31)
                            value_32 = _Cell("@t2:async:4707:4721:parameterInput")
                            _roots.operands[-1].append(value_32)
                            value_33 = local_t2p_l21993_2c6f4134b0_1.get()
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _roots.operands[-1].append(value_34)
                            value_35 = _Cell(2.0)
                            _roots.operands[-1].append(value_35)
                            value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_34, value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _roots.operands[-1].append(value_37)
                            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_31, value_32, value_37)
                        with _roots.heap.statement_context:
                            value_39 = local_t2p_l21994_19cee5a041_8.get()
                            _roots.operands[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _roots.operands[-1].append(value_40)
                            value_41 = _Cell("request_4675")
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell("request")
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell(True)
                            _roots.operands[-1].append(value_43)
                            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_40, value_41, value_42, value_43)
                        with _roots.heap.statement_context:
                            value_45 = local_t2p_l21994_19cee5a041_8.get()
                            _roots.operands[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _roots.operands[-1].append(value_46)
                            value_47 = _Cell("host_4693")
                            _roots.operands[-1].append(value_47)
                            value_48 = _Cell("host")
                            _roots.operands[-1].append(value_48)
                            value_49 = _Cell(True)
                            _roots.operands[-1].append(value_49)
                            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_46, value_47, value_48, value_49)
                        with _roots.heap.statement_context:
                            value_51 = local_t2p_l21994_19cee5a041_8.get()
                            _roots.operands[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _roots.operands[-1].append(value_52)
                            value_53 = _Cell("cookie_4707")
                            _roots.operands[-1].append(value_53)
                            value_54 = _Cell("cookie")
                            _roots.operands[-1].append(value_54)
                            value_55 = _Cell(True)
                            _roots.operands[-1].append(value_55)
                            value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_52, value_53, value_54, value_55)
                        with _roots.heap.statement_context:
                            value_57 = local_t2p_l21994_19cee5a041_8.get()
                            _roots.operands[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _roots.operands[-1].append(value_58)
                            def value_59():
                                def invoke(argument0):
                                    return unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_513c4763d7(state, _Cell(argument0))
                                def clone():
                                    return value_59()
                                return _Function(unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_513c4763d7, invoke, clone, state._function_code(unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_513c4763d7), (state, ))
                            value_60 = _roots.keep(value_59())
                            value_61 = _Cell(value_60)
                            _roots.operands[-1].append(value_61)
                            value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_13793____9b9ea7ff9f(state, value_58, value_61)
                            _roots.operands[-1].append(value_62)
                            raise _Return(value_62)
                    except _Thrown as value_11:
                        if value_11.type_key == "_exception_37f69ecb266d05":
                            with _roots.heap.scope_context:
                                local_t2p_l21995_1f807ca499_62 = _roots.bind(_Cell(value_11.value))
                                with _roots.heap.statement_context:
                                    value_64 = local_t2p_l21994_19cee5a041_8.get()
                                    _roots.operands[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _roots.operands[-1].append(value_65)
                                    value_66 = local_t2p_l21995_1f807ca499_62.get()
                                    _roots.operands[-1].append(value_66)
                                    value_67 = _storage._copy_37f69ecb266d05(value_66, False)
                                    _roots.operands[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _roots.operands[-1].append(value_68)
                                    value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_10108____a5607595b2(state, value_65, value_68)
                                with _roots.heap.statement_context:
                                    value_70 = local_t2p_l21994_19cee5a041_8.get()
                                    _roots.operands[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _roots.operands[-1].append(value_71)
                                    value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_7839____f38b064867(state, value_71)
                                    _roots.operands[-1].append(value_72)
                                    raise _Return(value_72)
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

_linked_fn_t2p_main_apps_desktop_src_web_document_t_d871993031 = False
def fn_t2p_main_apps_desktop_src_web_document_t_d871993031(state, local_t2p_l22002_2892ae8a85_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_d871993031"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_d871993031, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_d871993031:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_d871993031 = True
    with state._heap.frame(state, (local_t2p_l22002_2892ae8a85_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22002_2892ae8a85_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22002_2892ae8a85_0.get()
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

_linked_fn_t2p_main_apps_desktop_src_web_document_t_257e1081b4 = False
def fn_t2p_main_apps_desktop_src_web_document_t_257e1081b4(state, local_t2p_l22041_f95a7cd357_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_257e1081b4"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_257e1081b4, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_257e1081b4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_257e1081b4 = True
    with state._heap.frame(state, (local_t2p_l22041_f95a7cd357_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22041_f95a7cd357_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22041_f95a7cd357_0.get()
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

_linked_fn_t2p_main_apps_desktop_src_web_document_t_0ca2cef9ae = False
def fn_t2p_main_apps_desktop_src_web_document_t_0ca2cef9ae(state, local_t2p_l22062_bc3fc3ffa5_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_0ca2cef9ae"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_0ca2cef9ae, unit_0e7b2033a4cd, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_0ca2cef9ae:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_c as unit_0e7b2033a4cd
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_0ca2cef9ae = True
    with state._heap.frame(state, (local_t2p_l22062_bc3fc3ffa5_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22062_bc3fc3ffa5_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_f67f052642(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_f67f052642, invoke, clone, state._function_code(unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_f67f052642), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_3, value_6)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_b8642a94dd = False
def fn_t2p_main_apps_desktop_src_web_document_t_b8642a94dd(state, local_t2p_l22068_07878c3d1c_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_b8642a94dd"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_b8642a94dd, unit_0016c83a1c07, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_b8642a94dd:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_3 as unit_0016c83a1c07
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_b8642a94dd = True
    with state._heap.frame(state, (local_t2p_l22068_07878c3d1c_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22068_07878c3d1c_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("pathname_1049")
                _roots.operands[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l22068_07878c3d1c_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_d5d6572322(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_d5d6572322, invoke, clone, state._function_code(unit_0016c83a1c07.fn_t2p_main_apps_desktop_src_web_document_t_d5d6572322), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_3c29ba8edb = False
def fn_t2p_main_apps_desktop_src_web_document_t_3c29ba8edb(state, local_t2p_l22125_90a1915906_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_3c29ba8edb"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_3c29ba8edb, unit_5168c8e763fe, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_3c29ba8edb:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_8 as unit_5168c8e763fe
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_3c29ba8edb = True
    with state._heap.frame(state, (local_t2p_l22125_90a1915906_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22125_90a1915906_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("response_2176")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("response")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(False)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_3, value_4, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l22125_90a1915906_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("cookie_2236")
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("cookie")
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(False)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_9, value_10, value_11, value_12)
            with _roots.heap.statement_context:
                value_14 = local_t2p_l22125_90a1915906_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell("end_2424")
                _roots.operands[-1].append(value_16)
                value_17 = _Cell("end")
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(False)
                _roots.operands[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_15, value_16, value_17, value_18)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l22125_90a1915906_0.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                def value_22():
                    def invoke(argument0):
                        return unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_cb2b59da09(state, _Cell(argument0))
                    def clone():
                        return value_22()
                    return _Function(unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_cb2b59da09, invoke, clone, state._function_code(unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_cb2b59da09), (state, ))
                value_23 = _roots.keep(value_22())
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_21, value_24)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_ffc439b48d = False
def fn_t2p_main_apps_desktop_src_web_document_t_ffc439b48d(state, local_t2p_l22126_db9f89c6c2_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_ffc439b48d"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_ffc439b48d, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_ffc439b48d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_ffc439b48d = True
    with state._heap.frame(state, (local_t2p_l22126_db9f89c6c2_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22126_db9f89c6c2_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("url_2136")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22126_db9f89c6c2_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22126_db9f89c6c2_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return fn_t2p_main_apps_desktop_src_web_document_t_3c29ba8edb(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_main_apps_desktop_src_web_document_t_3c29ba8edb, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_web_document_t_3c29ba8edb), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_c531564d5c = False
def fn_t2p_main_apps_desktop_src_web_document_t_c531564d5c(state, local_t2p_l22150_ecd59c37d7_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_c531564d5c"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_c531564d5c, unit_3752c4612e87, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_c531564d5c:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_b as unit_3752c4612e87
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_c531564d5c = True
    with state._heap.frame(state, (local_t2p_l22150_ecd59c37d7_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22150_ecd59c37d7_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22150_ecd59c37d7_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                def value_8():
                    def invoke(argument0):
                        return unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_892047f80e(state, _Cell(argument0))
                    def clone():
                        return value_8()
                    return _Function(unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_892047f80e, invoke, clone, state._function_code(unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_892047f80e), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_13166____59ea1850e2(state, value_3, value_7, value_10)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_8a9f0ce671 = False
def fn_t2p_main_apps_desktop_src_web_document_t_8a9f0ce671(state, local_t2p_l22159_a23904150d_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_8a9f0ce671"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_8a9f0ce671, unit_3752c4612e87, unit_8bbb157562b1, unit_a28d0c353178, unit_be1e21d1ef0d, unit_de618a50001c
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_8a9f0ce671:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_b as unit_3752c4612e87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_8a9f0ce671 = True
    with state._heap.frame(state, (local_t2p_l22159_a23904150d_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22159_a23904150d_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("URL")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(True)
                _roots.operands[-1].append(value_5)
                value_6 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l22159_a23904150d_0.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell("url_3214")
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_9, value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _roots.keep(_Vector([value_12], 1))
                        local_t2p_l22160_0da93f3477_13 = _roots.bind(_Cell(value_13))
                    value_15 = _roots.keep(local_t2p_l22160_0da93f3477_13)
                    value_16 = _roots.keep(value_15)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_7, value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell(value_18)
                _roots.operands[-1].append(value_19)
                value_20 = _Cell("origin")
                _roots.operands[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_19, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_22)
            with _roots.heap.statement_context:
                value_24 = local_t2p_l22159_a23904150d_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26():
                    def invoke(argument0):
                        return unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_cffe5003a7(state, _Cell(argument0))
                    def clone():
                        return value_26()
                    return _Function(unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_cffe5003a7, invoke, clone, state._function_code(unit_3752c4612e87.fn_t2p_main_apps_desktop_src_web_document_t_cffe5003a7), (state, ))
                value_27 = _roots.keep(value_26())
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_25, value_28)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_794e0cb667 = False
def fn_t2p_main_apps_desktop_src_web_document_t_794e0cb667(state, local_t2p_l22241_bc379e43b1_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_794e0cb667"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_794e0cb667, unit_652154849734, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_794e0cb667:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_e as unit_652154849734
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_794e0cb667 = True
    with state._heap.frame(state, (local_t2p_l22241_bc379e43b1_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22241_bc379e43b1_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("origin_4790")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22241_bc379e43b1_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22241_bc379e43b1_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_1d1842d695(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_1d1842d695, invoke, clone, state._function_code(unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_1d1842d695), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_6c93bdbf67 = False
def fn_t2p_main_apps_desktop_src_web_document_t_6c93bdbf67(state):
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_6c93bdbf67"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_6c93bdbf67, unit_5e91689f0f2f
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_6c93bdbf67:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_1 as unit_5e91689f0f2f
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_6c93bdbf67 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_5e91689f0f2f.fn_t2p_main_apps_desktop_src_web_document_t_fa833476f4(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
