# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_web_document_t_2c3cc723e5 = False
def fn_t2p_main_apps_desktop_src_web_document_t_2c3cc723e5(state, local_t2p_l22036_63166b5f0f_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_2c3cc723e5"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_2c3cc723e5, unit_14470ab0363c, unit_8bbb157562b1, unit_a28d0c353178, unit_c9f498e38315, unit_d79bc5f7d0bd
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_2c3cc723e5:
        from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_80a8d06d19 as unit_14470ab0363c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_0 as unit_c9f498e38315
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_2c3cc723e5 = True
    with state._heap.frame(state, (local_t2p_l22036_63166b5f0f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22036_63166b5f0f_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("readFile")
                _roots.operands[-1].append(value_4)
                value_5 = unit_14470ab0363c.fn_t2p_rt_node_filesystem_ts_jsElectronFile_5e711eb7d3(state, value_4)
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_9 = local_t2p_l22036_63166b5f0f_0.get()
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        value_11 = _Cell("target_1181")
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_10, value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _roots.operands[-1].append(value_13)
                        value_14 = _roots.keep(_Vector([value_13], 1))
                        local_t2p_l22037_b2c1e40343_14 = _roots.bind(_Cell(value_14))
                    value_16 = _roots.keep(local_t2p_l22037_b2c1e40343_14)
                    value_17 = _roots.keep(value_16)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = _Cell("readFile")
                _roots.operands[-1].append(value_19)
                value_20 = _Cell(True)
                _roots.operands[-1].append(value_20)
                value_21 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallSource_73343____a4d2a5f4f9(state, value_6, value_8, value_18, value_19, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_22)
            with _roots.heap.statement_context:
                value_24 = local_t2p_l22036_63166b5f0f_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26():
                    def invoke(argument0):
                        return unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_26c40ce779(state, _Cell(argument0))
                    def clone():
                        return value_26()
                    return _Function(unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_26c40ce779, invoke, clone, state._function_code(unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_26c40ce779), (state, ))
                value_27 = _roots.keep(value_26())
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_25, value_28)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_9a47b74572 = False
def fn_t2p_main_apps_desktop_src_web_document_t_9a47b74572(state, local_t2p_l22057_5e8ab7b512_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_9a47b74572"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_9a47b74572, unit_a28d0c353178, unit_c9f498e38315
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_9a47b74572:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_0 as unit_c9f498e38315
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_9a47b74572 = True
    with state._heap.frame(state, (local_t2p_l22057_5e8ab7b512_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22057_5e8ab7b512_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_4fe7a659d9(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_4fe7a659d9, invoke, clone, state._function_code(unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_4fe7a659d9), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(0.0)
                _roots.operands[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_10228____cf41715a02(state, value_3, value_6, value_7)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_2509fe3f69 = False
def fn_t2p_main_apps_desktop_src_web_document_t_2509fe3f69(state, local_t2p_l22077_db10008688_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_2509fe3f69"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_2509fe3f69, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_c5fed1039dd5, unit_c9f498e38315, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_2509fe3f69:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_0 as unit_c9f498e38315
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_2509fe3f69 = True
    with state._heap.frame(state, (local_t2p_l22077_db10008688_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22077_db10008688_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_4 = "GET"
                                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4,))
                                value_6 = _Cell(value_5)
                                value_7 = "HEAD"
                                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_7,))
                                value_9 = _Cell(value_8)
                                value_10 = _Vector([value_6, value_9], 2)
                                local_t2p_l22078_2a2595d6ab_10 = _roots.bind(_Cell(value_10))
                            finally:
                                _roots.heap.poll()
                            value_12 = _roots.keep(local_t2p_l22078_2a2595d6ab_10)
                            value_13 = _roots.keep(value_12)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_53399____e241504756(state, value_14)
                        _roots.operands[-1].append(value_15)
                        local_t2p_l22079_28fd082444_15 = _roots.bind(_Cell(value_15))
                    with _roots.heap.statement_context:
                        value_17 = local_t2p_l22079_28fd082444_15.get()
                        _roots.operands[-1].append(value_17)
                        value_18 = _storage._copy_37f69ecb266d05(value_17, False)
                        _roots.operands[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _roots.operands[-1].append(value_19)
                        value_20 = "includes"
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_20,))
                        _roots.operands[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _roots.operands[-1].append(value_22)
                        value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_19, value_22)
                        _roots.operands[-1].append(value_23)
                        local_t2p_l22080_162a15614c_23 = _roots.bind(_Cell(value_23))
                    with _roots.heap.statement_context:
                        value_25 = local_t2p_l22079_28fd082444_15.get()
                        _roots.operands[-1].append(value_25)
                        value_26 = _storage._copy_37f69ecb266d05(value_25, False)
                        _roots.operands[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _roots.operands[-1].append(value_27)
                        value_28 = local_t2p_l22080_162a15614c_23.get()
                        _roots.operands[-1].append(value_28)
                        value_29 = _storage._copy_37f69ecb266d05(value_28, False)
                        _roots.operands[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        value_31 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_27, value_30)
                        _roots.operands[-1].append(value_31)
                        local_t2p_l22081_eb0137452a_31 = _roots.bind(_Cell(value_31))
                    value_33 = local_t2p_l22081_eb0137452a_31.get()
                    _roots.operands[-1].append(value_33)
                    value_34 = _storage._copy_37f69ecb266d05(value_33, False)
                    _roots.operands[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _roots.operands[-1].append(value_35)
                    value_36 = local_t2p_l22079_28fd082444_15.get()
                    _roots.operands[-1].append(value_36)
                    value_37 = _storage._copy_37f69ecb266d05(value_36, False)
                    _roots.operands[-1].append(value_37)
                    value_38 = _Cell(value_37)
                    _roots.operands[-1].append(value_38)
                    value_39 = local_t2p_l22080_162a15614c_23.get()
                    _roots.operands[-1].append(value_39)
                    value_40 = _storage._copy_37f69ecb266d05(value_39, False)
                    _roots.operands[-1].append(value_40)
                    value_41 = _Cell(value_40)
                    _roots.operands[-1].append(value_41)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_42 = local_t2p_l22077_db10008688_0.get()
                            _roots.operands[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _roots.operands[-1].append(value_43)
                            value_44 = _Cell("request_863")
                            _roots.operands[-1].append(value_44)
                            value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_43, value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _roots.operands[-1].append(value_46)
                            value_47 = _Cell("method")
                            _roots.operands[-1].append(value_47)
                            value_48 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_46, value_47)
                            _roots.operands[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _roots.operands[-1].append(value_49)
                            value_50 = _roots.keep(_Vector([value_49], 1))
                            local_t2p_l22082_e77a7f3dcd_50 = _roots.bind(_Cell(value_50))
                        value_52 = _roots.keep(local_t2p_l22082_e77a7f3dcd_50)
                        value_53 = _roots.keep(value_52)
                    value_54 = _Cell(value_53)
                    _roots.operands[-1].append(value_54)
                    value_55 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_35, value_38, value_41, value_54)
                    _roots.operands[-1].append(value_55)
                    value_56 = _roots.keep(value_55)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_104426____c20df3ab1c(state, value_57)
                value_59 = _roots.keep(not (value_58))
                value_60 = value_59
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(2, (value_60,))
                _roots.operands[-1].append(value_61)
                value_62 = _Cell(value_61)
                _roots.operands[-1].append(value_62)
                value_63 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_62)
            with _roots.heap.statement_context:
                value_64 = local_t2p_l22077_db10008688_0.get()
                _roots.operands[-1].append(value_64)
                value_65 = _Cell(value_64)
                _roots.operands[-1].append(value_65)
                def value_66():
                    def invoke(argument0):
                        return unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_08ab60e165(state, _Cell(argument0))
                    def clone():
                        return value_66()
                    return _Function(unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_08ab60e165, invoke, clone, state._function_code(unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_08ab60e165), (state, ))
                value_67 = _roots.keep(value_66())
                value_68 = _Cell(value_67)
                _roots.operands[-1].append(value_68)
                value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_65, value_68)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_7cbf6d7b08 = False
def fn_t2p_main_apps_desktop_src_web_document_t_7cbf6d7b08(state, local_t2p_l22104_2fe5f9c0bf_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_7cbf6d7b08"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_7cbf6d7b08, unit_5168c8e763fe, unit_652154849734, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_7cbf6d7b08:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_8 as unit_5168c8e763fe
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_e as unit_652154849734
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_7cbf6d7b08 = True
    with state._heap.frame(state, (local_t2p_l22104_2fe5f9c0bf_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22104_2fe5f9c0bf_0.get()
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
                        value_7 = local_t2p_l22104_2fe5f9c0bf_0.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        def value_9():
                            def invoke(argument0):
                                return unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_d8cdaffa05(state, _Cell(argument0))
                            def clone():
                                return value_9()
                            return _Function(unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_d8cdaffa05, invoke, clone, state._function_code(unit_5168c8e763fe.fn_t2p_main_apps_desktop_src_web_document_t_d8cdaffa05), (state, ))
                        value_10 = _roots.keep(value_9())
                        value_11 = _Cell(value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_8, value_11)
                else:
                    with _roots.heap.statement_context:
                        value_13 = local_t2p_l22104_2fe5f9c0bf_0.get()
                        _roots.operands[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _roots.operands[-1].append(value_14)
                        def value_15():
                            def invoke(argument0):
                                return unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_be583eb284(state, _Cell(argument0))
                            def clone():
                                return value_15()
                            return _Function(unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_be583eb284, invoke, clone, state._function_code(unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_be583eb284), (state, ))
                        value_16 = _roots.keep(value_15())
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_14, value_17)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_fcf1438690 = False
def fn_t2p_main_apps_desktop_src_web_document_t_fcf1438690(state, local_t2p_l22108_a2dc676261_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_fcf1438690"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_fcf1438690, unit_232313f05355, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_dab6a25f0a7d, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_fcf1438690:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_2 as unit_dab6a25f0a7d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_fcf1438690 = True
    with state._heap.frame(state, (local_t2p_l22108_a2dc676261_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22108_a2dc676261_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_4 = local_t2p_l22108_a2dc676261_0.get()
                        _roots.operands[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        value_6 = _Cell("response_2176")
                        _roots.operands[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_5, value_6)
                        _roots.operands[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell("body")
                        _roots.operands[-1].append(value_9)
                        value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_8, value_9)
                        _roots.operands[-1].append(value_10)
                        local_t2p_l22109_33ee96cf11_10 = _roots.bind(_Cell(value_10))
                    value_12 = local_t2p_l22109_33ee96cf11_10.get()
                    _roots.operands[-1].append(value_12)
                    value_13 = _storage._read_tag_37f69ecb266d05(value_12, _roots.operands[-1])
                    value_14 = value_13 == 0
                    value_15 = value_14
                    if not value_14:
                        value_16 = local_t2p_l22109_33ee96cf11_10.get()
                        _roots.operands[-1].append(value_16)
                        value_17 = _storage._read_tag_37f69ecb266d05(value_16, _roots.operands[-1])
                        value_18 = value_17 == 1
                        value_15 = value_18
                    if value_15:
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b._empty_0
                        _roots.operands[-1].append(value_20)
                        value_19 = value_20
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_21 = local_t2p_l22109_33ee96cf11_10.get()
                                value_22 = _storage._copy_37f69ecb266d05(value_21, False)
                                local_t2p_l22110_e3b1f3405f_22 = _roots.bind(_Cell(value_22))
                            finally:
                                _roots.heap.poll()
                            with _roots.heap.statement_context:
                                value_24 = local_t2p_l22110_e3b1f3405f_22.get()
                                _roots.operands[-1].append(value_24)
                                value_25 = _storage._copy_37f69ecb266d05(value_24, False)
                                _roots.operands[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _roots.operands[-1].append(value_26)
                                value_27 = "cancel"
                                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_27,))
                                _roots.operands[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _roots.operands[-1].append(value_29)
                                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_26, value_29)
                                _roots.operands[-1].append(value_30)
                                local_t2p_l22111_0111c89919_30 = _roots.bind(_Cell(value_30))
                            with _roots.heap.statement_context:
                                value_32 = local_t2p_l22110_e3b1f3405f_22.get()
                                _roots.operands[-1].append(value_32)
                                value_33 = _storage._copy_37f69ecb266d05(value_32, False)
                                _roots.operands[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _roots.operands[-1].append(value_34)
                                value_35 = local_t2p_l22111_0111c89919_30.get()
                                _roots.operands[-1].append(value_35)
                                value_36 = _storage._copy_37f69ecb266d05(value_35, False)
                                _roots.operands[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _roots.operands[-1].append(value_37)
                                value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_34, value_37)
                                _roots.operands[-1].append(value_38)
                                local_t2p_l22112_8a4c4afe49_38 = _roots.bind(_Cell(value_38))
                            value_40 = local_t2p_l22112_8a4c4afe49_38.get()
                            _roots.operands[-1].append(value_40)
                            value_41 = _storage._copy_37f69ecb266d05(value_40, False)
                            _roots.operands[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _roots.operands[-1].append(value_42)
                            value_43 = local_t2p_l22110_e3b1f3405f_22.get()
                            _roots.operands[-1].append(value_43)
                            value_44 = _storage._copy_37f69ecb266d05(value_43, False)
                            _roots.operands[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _roots.operands[-1].append(value_45)
                            value_46 = local_t2p_l22111_0111c89919_30.get()
                            _roots.operands[-1].append(value_46)
                            value_47 = _storage._copy_37f69ecb266d05(value_46, False)
                            _roots.operands[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _roots.operands[-1].append(value_48)
                            with _roots.heap.scope_context:
                                try:
                                    value_49 = _Vector([], 0)
                                    local_t2p_l22113_ecb2dd521b_49 = _roots.bind(_Cell(value_49))
                                finally:
                                    _roots.heap.poll()
                                value_51 = _roots.keep(local_t2p_l22113_ecb2dd521b_49)
                                value_52 = _roots.keep(value_51)
                            value_53 = _Cell(value_52)
                            _roots.operands[-1].append(value_53)
                            value_54 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_42, value_45, value_48, value_53)
                            _roots.operands[-1].append(value_54)
                            value_55 = _roots.keep(value_54)
                        value_19 = value_55
                    value_56 = _roots.keep(value_19)
                value_57 = _Cell(value_56)
                _roots.operands[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_57)
            with _roots.heap.statement_context:
                value_59 = local_t2p_l22108_a2dc676261_0.get()
                _roots.operands[-1].append(value_59)
                value_60 = _Cell(value_59)
                _roots.operands[-1].append(value_60)
                def value_61():
                    def invoke(argument0):
                        return unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_43498e63b0(state, _Cell(argument0))
                    def clone():
                        return value_61()
                    return _Function(unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_43498e63b0, invoke, clone, state._function_code(unit_dab6a25f0a7d.fn_t2p_main_apps_desktop_src_web_document_t_43498e63b0), (state, ))
                value_62 = _roots.keep(value_61())
                value_63 = _Cell(value_62)
                _roots.operands[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_60, value_63)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_892047f80e = False
def fn_t2p_main_apps_desktop_src_web_document_t_892047f80e(state, local_t2p_l22149_d33faae32a_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_892047f80e"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_892047f80e, unit_18a5f6f2a156, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_892047f80e:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_6 as unit_18a5f6f2a156
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_892047f80e = True
    with state._heap.frame(state, (local_t2p_l22149_d33faae32a_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22149_d33faae32a_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22149_d33faae32a_0.get()
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(value_4)
                _roots.operands[-1].append(value_5)
                value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell("(intermediate value) is not iterable")
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_10530__28f40c1009(state, value_3, value_7, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22149_d33faae32a_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_1e4f159b9e(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_1e4f159b9e, invoke, clone, state._function_code(unit_18a5f6f2a156.fn_t2p_main_apps_desktop_src_web_document_t_1e4f159b9e), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_cffe5003a7 = False
def fn_t2p_main_apps_desktop_src_web_document_t_cffe5003a7(state, local_t2p_l22158_daf58d35ae_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_cffe5003a7"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_cffe5003a7, unit_0e7b2033a4cd, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_cffe5003a7:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_c as unit_0e7b2033a4cd
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_cffe5003a7 = True
    with state._heap.frame(state, (local_t2p_l22158_daf58d35ae_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22158_daf58d35ae_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("origin_3252")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22158_daf58d35ae_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22158_daf58d35ae_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_e536601610(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_e536601610, invoke, clone, state._function_code(unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_e536601610), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_850b07202c = False
def fn_t2p_main_apps_desktop_src_web_document_t_850b07202c(state, local_t2p_l22220_02918a6d55_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_850b07202c"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_850b07202c, unit_89c14bc7799f, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_850b07202c:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_a as unit_89c14bc7799f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_850b07202c = True
    with state._heap.frame(state, (local_t2p_l22220_02918a6d55_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22220_02918a6d55_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("headers_5032")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22220_02918a6d55_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22220_02918a6d55_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_2a45db359a(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_2a45db359a, invoke, clone, state._function_code(unit_89c14bc7799f.fn_t2p_main_apps_desktop_src_web_document_t_2a45db359a), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_652e2e576a = False
def fn_t2p_main_apps_desktop_src_web_document_t_652e2e576a(state, local_t2p_l22250_9eed6e4614_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_652e2e576a"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_652e2e576a, unit_a28d0c353178, unit_c9f498e38315
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_652e2e576a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_0 as unit_c9f498e38315
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_652e2e576a = True
    with state._heap.frame(state, (local_t2p_l22250_9eed6e4614_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22250_9eed6e4614_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("source_4752")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("source")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(False)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_3, value_4, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l22250_9eed6e4614_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell("origin_4790")
                _roots.operands[-1].append(value_10)
                value_11 = _Cell("origin")
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(False)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_9, value_10, value_11, value_12)
            with _roots.heap.statement_context:
                value_14 = local_t2p_l22250_9eed6e4614_0.get()
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(value_14)
                _roots.operands[-1].append(value_15)
                value_16 = _Cell("target_4933")
                _roots.operands[-1].append(value_16)
                value_17 = _Cell("target")
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(False)
                _roots.operands[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_15, value_16, value_17, value_18)
            with _roots.heap.statement_context:
                value_20 = local_t2p_l22250_9eed6e4614_0.get()
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell("headers_5032")
                _roots.operands[-1].append(value_22)
                value_23 = _Cell("headers")
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(False)
                _roots.operands[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_21, value_22, value_23, value_24)
            with _roots.heap.statement_context:
                value_26 = local_t2p_l22250_9eed6e4614_0.get()
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(value_26)
                _roots.operands[-1].append(value_27)
                value_28 = _Cell("init_5201")
                _roots.operands[-1].append(value_28)
                value_29 = _Cell("init")
                _roots.operands[-1].append(value_29)
                value_30 = _Cell(False)
                _roots.operands[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_27, value_28, value_29, value_30)
            with _roots.heap.statement_context:
                value_32 = local_t2p_l22250_9eed6e4614_0.get()
                _roots.operands[-1].append(value_32)
                value_33 = _Cell(value_32)
                _roots.operands[-1].append(value_33)
                value_34 = _Cell("response_5341")
                _roots.operands[-1].append(value_34)
                value_35 = _Cell("response")
                _roots.operands[-1].append(value_35)
                value_36 = _Cell(False)
                _roots.operands[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_33, value_34, value_35, value_36)
            with _roots.heap.statement_context:
                value_38 = local_t2p_l22250_9eed6e4614_0.get()
                _roots.operands[-1].append(value_38)
                value_39 = _Cell(value_38)
                _roots.operands[-1].append(value_39)
                value_40 = _Cell("outgoing_5386")
                _roots.operands[-1].append(value_40)
                value_41 = _Cell("outgoing")
                _roots.operands[-1].append(value_41)
                value_42 = _Cell(False)
                _roots.operands[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_39, value_40, value_41, value_42)
            with _roots.heap.statement_context:
                value_44 = local_t2p_l22250_9eed6e4614_0.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                def value_46():
                    def invoke(argument0):
                        return unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_8747aad6c2(state, _Cell(argument0))
                    def clone():
                        return value_46()
                    return _Function(unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_8747aad6c2, invoke, clone, state._function_code(unit_c9f498e38315.fn_t2p_main_apps_desktop_src_web_document_t_8747aad6c2), (state, ))
                value_47 = _roots.keep(value_46())
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_45, value_48)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_aca246332b = False
def fn_t2p_main_apps_desktop_src_web_document_t_aca246332b(state, local_t2p_l22251_7e49bfe212_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_aca246332b"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_aca246332b, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_aca246332b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_aca246332b = True
    with state._heap.frame(state, (local_t2p_l22251_7e49bfe212_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22251_7e49bfe212_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("cookie_4707")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22251_7e49bfe212_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22251_7e49bfe212_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return fn_t2p_main_apps_desktop_src_web_document_t_652e2e576a(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_main_apps_desktop_src_web_document_t_652e2e576a, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_web_document_t_652e2e576a), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value
