# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_t2p_main_apps_desktop_src_web_document_t_111398ed92 = False
def fn_t2p_main_apps_desktop_src_web_document_t_111398ed92(state, local_t2p_l22089_290da67623_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_111398ed92"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_111398ed92, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_111398ed92:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_111398ed92 = True
    with state._heap.frame(state, (local_t2p_l22089_290da67623_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22089_290da67623_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = local_t2p_l22089_290da67623_0.get()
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

_linked_fn_t2p_main_apps_desktop_src_web_document_t_2085fe66f4 = False
def fn_t2p_main_apps_desktop_src_web_document_t_2085fe66f4(state, local_t2p_l22146_d56172dcb8_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_2085fe66f4"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_2085fe66f4, unit_232313f05355, unit_5782a712917a, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_2085fe66f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_f as unit_5782a712917a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_2085fe66f4 = True
    with state._heap.frame(state, (local_t2p_l22146_d56172dcb8_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22146_d56172dcb8_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("@t2:async:3294:3302:objectPattern")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22146_d56172dcb8_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_232313f05355.fn_t2p_rt_core_ts_jsDestructurable_284751___f723c11477(state, value_8)
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_6577____e193f51a31(state, value_3, value_4, value_10)
            with _roots.heap.statement_context:
                value_12 = local_t2p_l22146_d56172dcb8_0.get()
                _roots.operands[-1].append(value_12)
                value_13 = _Cell(value_12)
                _roots.operands[-1].append(value_13)
                value_14 = _Cell("@t2:async:3294:3302:excludedKeys")
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewArguments_6752_c2589d141a(state, value_13, value_14)
            with _roots.heap.statement_context:
                value_16 = local_t2p_l22146_d56172dcb8_0.get()
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                def value_18():
                    def invoke(argument0):
                        return unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_2408445973(state, _Cell(argument0))
                    def clone():
                        return value_18()
                    return _Function(unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_2408445973, invoke, clone, state._function_code(unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_2408445973), (state, ))
                value_19 = _roots.keep(value_18())
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_17, value_20)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_9ec1a8216c = False
def fn_t2p_main_apps_desktop_src_web_document_t_9ec1a8216c(state, local_t2p_l22171_d05dcb942f_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_9ec1a8216c"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_9ec1a8216c, unit_232313f05355, unit_5782a712917a, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_9ec1a8216c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_f as unit_5782a712917a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_9ec1a8216c = True
    with state._heap.frame(state, (local_t2p_l22171_d05dcb942f_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l22171_d05dcb942f_0.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell("outgoing_5386")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_3, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l22172_b51f2be600_5 = _roots.bind(_Cell(value_5))
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l22172_b51f2be600_5.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = "set"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_9, value_12)
                        _roots.operands[-1].append(value_13)
                        local_t2p_l22173_4620b91e4c_13 = _roots.bind(_Cell(value_13))
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l22172_b51f2be600_5.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l22173_4620b91e4c_13.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_17, value_20)
                        _roots.operands[-1].append(value_21)
                        local_t2p_l22174_dba5240d49_21 = _roots.bind(_Cell(value_21))
                    value_23 = local_t2p_l22174_dba5240d49_21.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = local_t2p_l22172_b51f2be600_5.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l22173_4620b91e4c_13.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = "cache-control"
                            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_32,))
                            value_34 = _Cell(value_33)
                            value_35 = "no-store"
                            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_35,))
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_34, value_37], 2)
                            local_t2p_l22175_61ea814cdd_38 = _roots.bind(_Cell(value_38))
                        finally:
                            _roots.heap.poll()
                        value_40 = _roots.keep(local_t2p_l22175_61ea814cdd_38)
                        value_41 = _roots.keep(value_40)
                    value_42 = _Cell(value_41)
                    _roots.operands[-1].append(value_42)
                    value_43 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_25, value_28, value_31, value_42)
                    _roots.operands[-1].append(value_43)
                    value_44 = _roots.keep(value_43)
            with _roots.heap.statement_context:
                value_45 = local_t2p_l22171_d05dcb942f_0.get()
                _roots.operands[-1].append(value_45)
                value_46 = _Cell(value_45)
                _roots.operands[-1].append(value_46)
                def value_47():
                    def invoke(argument0):
                        return unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_f78266f3b5(state, _Cell(argument0))
                    def clone():
                        return value_47()
                    return _Function(unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_f78266f3b5, invoke, clone, state._function_code(unit_5782a712917a.fn_t2p_main_apps_desktop_src_web_document_t_f78266f3b5), (state, ))
                value_48 = _roots.keep(value_47())
                value_49 = _Cell(value_48)
                _roots.operands[-1].append(value_49)
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_46, value_49)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_b8c7dd08b1 = False
def fn_t2p_main_apps_desktop_src_web_document_t_b8c7dd08b1(state, local_t2p_l22182_e7f24fc90c_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_b8c7dd08b1"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_b8c7dd08b1, unit_232313f05355, unit_7124c91980c3, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_b8c7dd08b1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_d as unit_7124c91980c3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_b8c7dd08b1 = True
    with state._heap.frame(state, (local_t2p_l22182_e7f24fc90c_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l22182_e7f24fc90c_0.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell("outgoing_5386")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_3, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l22183_df06c4ea00_5 = _roots.bind(_Cell(value_5))
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l22183_df06c4ea00_5.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = "delete"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_9, value_12)
                        _roots.operands[-1].append(value_13)
                        local_t2p_l22184_473e93962b_13 = _roots.bind(_Cell(value_13))
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l22183_df06c4ea00_5.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l22184_473e93962b_13.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_17, value_20)
                        _roots.operands[-1].append(value_21)
                        local_t2p_l22185_6acda2c5f6_21 = _roots.bind(_Cell(value_21))
                    value_23 = local_t2p_l22185_6acda2c5f6_21.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = local_t2p_l22183_df06c4ea00_5.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l22184_473e93962b_13.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_32 = local_t2p_l22182_e7f24fc90c_0.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell("name_5440")
                            _roots.operands[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_33, value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _roots.keep(_Vector([value_36], 1))
                            local_t2p_l22186_2e33b3ab64_37 = _roots.bind(_Cell(value_37))
                        value_39 = _roots.keep(local_t2p_l22186_2e33b3ab64_37)
                        value_40 = _roots.keep(value_39)
                    value_41 = _Cell(value_40)
                    _roots.operands[-1].append(value_41)
                    value_42 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_25, value_28, value_31, value_41)
                    _roots.operands[-1].append(value_42)
                    value_43 = _roots.keep(value_42)
            with _roots.heap.statement_context:
                value_44 = local_t2p_l22182_e7f24fc90c_0.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                def value_46():
                    def invoke(argument0):
                        return unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_309c7a85f4(state, _Cell(argument0))
                    def clone():
                        return value_46()
                    return _Function(unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_309c7a85f4, invoke, clone, state._function_code(unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_309c7a85f4), (state, ))
                value_47 = _roots.keep(value_46())
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_45, value_48)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_2a7aac9471 = False
def fn_t2p_main_apps_desktop_src_web_document_t_2a7aac9471(state, local_t2p_l22194_7bb21a659b_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_2a7aac9471"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_2a7aac9471, unit_7124c91980c3, unit_8bbb157562b1, unit_a28d0c353178, unit_be1e21d1ef0d, unit_de618a50001c
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_2a7aac9471:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_d as unit_7124c91980c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_2a7aac9471 = True
    with state._heap.frame(state, (local_t2p_l22194_7bb21a659b_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22194_7bb21a659b_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("Headers")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell(True)
                _roots.operands[-1].append(value_5)
                value_6 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_jsGlobalRead_9648____15dcfbb72f(state, value_4, value_5)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_8 = local_t2p_l22194_7bb21a659b_0.get()
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = _Cell("response_5341")
                        _roots.operands[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_9, value_10)
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = _Cell("headers")
                        _roots.operands[-1].append(value_13)
                        value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGet_34262____cd33998a50(state, value_12, value_13)
                        _roots.operands[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        value_16 = _roots.keep(_Vector([value_15], 1))
                        local_t2p_l22195_7bd2954fff_16 = _roots.bind(_Cell(value_16))
                    value_18 = _roots.keep(local_t2p_l22195_7bd2954fff_16)
                    value_19 = _roots.keep(value_18)
                value_20 = _Cell(value_19)
                _roots.operands[-1].append(value_20)
                value_21 = unit_de618a50001c.fn_t2p_rt_core_ts_jsConstruct_74847____499d9d6628(state, value_7, value_20)
                _roots.operands[-1].append(value_21)
                value_22 = _Cell(value_21)
                _roots.operands[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_7935____c8e8ad2546(state, value_3, value_22)
            with _roots.heap.statement_context:
                value_24 = local_t2p_l22194_7bb21a659b_0.get()
                _roots.operands[-1].append(value_24)
                value_25 = _Cell(value_24)
                _roots.operands[-1].append(value_25)
                def value_26():
                    def invoke(argument0):
                        return unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_a6534f2c31(state, _Cell(argument0))
                    def clone():
                        return value_26()
                    return _Function(unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_a6534f2c31, invoke, clone, state._function_code(unit_7124c91980c3.fn_t2p_main_apps_desktop_src_web_document_t_a6534f2c31), (state, ))
                value_27 = _roots.keep(value_26())
                value_28 = _Cell(value_27)
                _roots.operands[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_25, value_28)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_0b0272ad3c = False
def fn_t2p_main_apps_desktop_src_web_document_t_0b0272ad3c(state, local_t2p_l22196_b107601adf_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_0b0272ad3c"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_0b0272ad3c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_0b0272ad3c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_0b0272ad3c = True
    with state._heap.frame(state, (local_t2p_l22196_b107601adf_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22196_b107601adf_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("response_5341")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22196_b107601adf_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22196_b107601adf_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return fn_t2p_main_apps_desktop_src_web_document_t_2a7aac9471(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(fn_t2p_main_apps_desktop_src_web_document_t_2a7aac9471, invoke, clone, state._function_code(fn_t2p_main_apps_desktop_src_web_document_t_2a7aac9471), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_48dee685ca = False
def fn_t2p_main_apps_desktop_src_web_document_t_48dee685ca(state, local_t2p_l22208_deb22b803e_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_48dee685ca"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_48dee685ca, unit_0e7b2033a4cd, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_48dee685ca:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_c as unit_0e7b2033a4cd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_48dee685ca = True
    with state._heap.frame(state, (local_t2p_l22208_deb22b803e_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        value_2 = local_t2p_l22208_deb22b803e_0.get()
                        _roots.operands[-1].append(value_2)
                        value_3 = _Cell(value_2)
                        _roots.operands[-1].append(value_3)
                        value_4 = _Cell("headers_5032")
                        _roots.operands[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_3, value_4)
                        _roots.operands[-1].append(value_5)
                        local_t2p_l22209_419707de34_5 = _roots.bind(_Cell(value_5))
                    with _roots.heap.statement_context:
                        value_7 = local_t2p_l22209_419707de34_5.get()
                        _roots.operands[-1].append(value_7)
                        value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                        _roots.operands[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _roots.operands[-1].append(value_9)
                        value_10 = "delete"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_10,))
                        _roots.operands[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _roots.operands[-1].append(value_12)
                        value_13 = unit_232313f05355.fn_t2p_rt_core_ts_jsPreparePropertyKey_9810_4f8d6f60bb(state, value_9, value_12)
                        _roots.operands[-1].append(value_13)
                        local_t2p_l22210_b50688dda5_13 = _roots.bind(_Cell(value_13))
                    with _roots.heap.statement_context:
                        value_15 = local_t2p_l22209_419707de34_5.get()
                        _roots.operands[-1].append(value_15)
                        value_16 = _storage._copy_37f69ecb266d05(value_15, False)
                        _roots.operands[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _roots.operands[-1].append(value_17)
                        value_18 = local_t2p_l22210_b50688dda5_13.get()
                        _roots.operands[-1].append(value_18)
                        value_19 = _storage._copy_37f69ecb266d05(value_18, False)
                        _roots.operands[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        value_21 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsGetProperty_34479____1769e7099f(state, value_17, value_20)
                        _roots.operands[-1].append(value_21)
                        local_t2p_l22211_d0d7eb0be4_21 = _roots.bind(_Cell(value_21))
                    value_23 = local_t2p_l22211_d0d7eb0be4_21.get()
                    _roots.operands[-1].append(value_23)
                    value_24 = _storage._copy_37f69ecb266d05(value_23, False)
                    _roots.operands[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _roots.operands[-1].append(value_25)
                    value_26 = local_t2p_l22209_419707de34_5.get()
                    _roots.operands[-1].append(value_26)
                    value_27 = _storage._copy_37f69ecb266d05(value_26, False)
                    _roots.operands[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _roots.operands[-1].append(value_28)
                    value_29 = local_t2p_l22210_b50688dda5_13.get()
                    _roots.operands[-1].append(value_29)
                    value_30 = _storage._copy_37f69ecb266d05(value_29, False)
                    _roots.operands[-1].append(value_30)
                    value_31 = _Cell(value_30)
                    _roots.operands[-1].append(value_31)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_32 = local_t2p_l22208_deb22b803e_0.get()
                            _roots.operands[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _roots.operands[-1].append(value_33)
                            value_34 = _Cell("name_5084")
                            _roots.operands[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_6298____3d85d8e596(state, value_33, value_34)
                            _roots.operands[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _roots.operands[-1].append(value_36)
                            value_37 = _roots.keep(_Vector([value_36], 1))
                            local_t2p_l22212_192d5a7583_37 = _roots.bind(_Cell(value_37))
                        value_39 = _roots.keep(local_t2p_l22212_192d5a7583_37)
                        value_40 = _roots.keep(value_39)
                    value_41 = _Cell(value_40)
                    _roots.operands[-1].append(value_41)
                    value_42 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsCallPropertyMember_1010_e9d361378b(state, value_25, value_28, value_31, value_41)
                    _roots.operands[-1].append(value_42)
                    value_43 = _roots.keep(value_42)
            with _roots.heap.statement_context:
                value_44 = local_t2p_l22208_deb22b803e_0.get()
                _roots.operands[-1].append(value_44)
                value_45 = _Cell(value_44)
                _roots.operands[-1].append(value_45)
                def value_46():
                    def invoke(argument0):
                        return unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_7290d77f41(state, _Cell(argument0))
                    def clone():
                        return value_46()
                    return _Function(unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_7290d77f41, invoke, clone, state._function_code(unit_0e7b2033a4cd.fn_t2p_main_apps_desktop_src_web_document_t_7290d77f41), (state, ))
                value_47 = _roots.keep(value_46())
                value_48 = _Cell(value_47)
                _roots.operands[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_45, value_48)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_2a45db359a = False
def fn_t2p_main_apps_desktop_src_web_document_t_2a45db359a(state, local_t2p_l22219_2487d68010_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_2a45db359a"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_2a45db359a, unit_5920d7f6a35c, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_2a45db359a:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_9 as unit_5920d7f6a35c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_2a45db359a = True
    with state._heap.frame(state, (local_t2p_l22219_2487d68010_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22219_2487d68010_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("name_5084")
                _roots.operands[-1].append(value_4)
                value_5 = _Cell("name")
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(False)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_4329____2c31de7960(state, value_3, value_4, value_5, value_6)
            with _roots.heap.statement_context:
                value_8 = local_t2p_l22219_2487d68010_0.get()
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return unit_5920d7f6a35c.fn_t2p_main_apps_desktop_src_web_document_t_6d4c1d0f9d(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(unit_5920d7f6a35c.fn_t2p_main_apps_desktop_src_web_document_t_6d4c1d0f9d, invoke, clone, state._function_code(unit_5920d7f6a35c.fn_t2p_main_apps_desktop_src_web_document_t_6d4c1d0f9d), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_9, value_12)
            return None
        except _Return as returned:
            return returned.value

_linked_fn_t2p_main_apps_desktop_src_web_document_t_5c314b2cf9 = False
def fn_t2p_main_apps_desktop_src_web_document_t_5c314b2cf9(state, local_t2p_l22255_3dfb4a277c_0) -> None:
    "Generated function: fn_t2p_main_apps_desktop_src_web_document_t_5c314b2cf9"
    global _linked_fn_t2p_main_apps_desktop_src_web_document_t_5c314b2cf9, unit_652154849734, unit_a28d0c353178
    if not _linked_fn_t2p_main_apps_desktop_src_web_document_t_5c314b2cf9:
        from harness._translated.units.apps.desktop.src.web_document_7be508c1c6.functions import part_e as unit_652154849734
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_t2p_main_apps_desktop_src_web_document_t_5c314b2cf9 = True
    with state._heap.frame(state, (local_t2p_l22255_3dfb4a277c_0,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_2 = local_t2p_l22255_3dfb4a277c_0.get()
                _roots.operands[-1].append(value_2)
                value_3 = _Cell(value_2)
                _roots.operands[-1].append(value_3)
                value_4 = _Cell("request_4675")
                _roots.operands[-1].append(value_4)
                value_5 = local_t2p_l22255_3dfb4a277c_0.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_7757____0942fcdf75(state, value_6)
                _roots.operands[-1].append(value_7)
                value_8 = _Cell(value_7)
                _roots.operands[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_5920___9e33b854ee(state, value_3, value_4, value_8)
            with _roots.heap.statement_context:
                value_10 = local_t2p_l22255_3dfb4a277c_0.get()
                _roots.operands[-1].append(value_10)
                value_11 = _Cell(value_10)
                _roots.operands[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_d6b3e19620(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_d6b3e19620, invoke, clone, state._function_code(unit_652154849734.fn_t2p_main_apps_desktop_src_web_document_t_d6b3e19620), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8034____5c859548bd(state, value_11, value_14)
            return None
        except _Return as returned:
            return returned.value
