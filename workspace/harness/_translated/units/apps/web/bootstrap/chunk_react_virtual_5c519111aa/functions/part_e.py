# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
def fn_chunk_react_virtual_mjs_t2p_module_expor_64027cc170(state):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_module_expor_64027cc170"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l10_bfb1783f2d_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l10_bfb1783f2d_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_1021____e83ca406a9 = False
def fn_chunk_react_virtual_mjs_t2p_call_1021____e83ca406a9(state, local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3, local_t2p_l110_ea352cdc7a_4, local_t2p_l111_90fcc95819_5, local_t2p_l112_d2555c70f0_6, local_t2p_l113_2af19f2002_7, local_t2p_l114_c1b047f1d0_8, local_t2p_l115_7d3eede67d_9):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_1021____e83ca406a9"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_1021____e83ca406a9, unit_e4a160effbf3
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_1021____e83ca406a9:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        _linked_fn_chunk_react_virtual_mjs_t2p_call_1021____e83ca406a9 = True
    with state._heap.frame(state, (local_t2p_l106_ce297db04e_0, local_t2p_l107_4e12ac27c8_1, local_t2p_l108_d9cd7b3475_2, local_t2p_l109_9cb708f1bd_3, local_t2p_l110_ea352cdc7a_4, local_t2p_l111_90fcc95819_5, local_t2p_l112_d2555c70f0_6, local_t2p_l113_2af19f2002_7, local_t2p_l114_c1b047f1d0_8, local_t2p_l115_7d3eede67d_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l106_ce297db04e_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l107_4e12ac27c8_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l108_d9cd7b3475_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l109_9cb708f1bd_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l110_ea352cdc7a_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l111_90fcc95819_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l115_7d3eede67d_9.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l112_d2555c70f0_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l113_2af19f2002_7.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l114_c1b047f1d0_8.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_fn_1021____70595ea25b(state, value_12, value_14, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_1408____426a4e3283 = False
def fn_chunk_react_virtual_mjs_t2p_fn_1408____426a4e3283(state, local_t2p_l147_f90dc91665_0, local_t2p_l148_6d4368a803_1, local_t2p_l149_a3697c3e83_2, local_t2p_l150_e87f8ce08f_3, local_t2p_l151_9fc4f6207a_4, local_t2p_l152_3241db987f_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_1408____426a4e3283"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_1408____426a4e3283, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_1408____426a4e3283:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_1408____426a4e3283 = True
    with state._heap.frame(state, (local_t2p_l147_f90dc91665_0, local_t2p_l148_6d4368a803_1, local_t2p_l149_a3697c3e83_2, local_t2p_l150_e87f8ce08f_3, local_t2p_l151_9fc4f6207a_4, local_t2p_l152_3241db987f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l151_9fc4f6207a_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    try:
                        value_9 = 0.0
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_9,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_11)
                    value_12 = value_11
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_8, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_17)
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("Error")
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(True)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_19, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_23 = "Unexpected undefined"
                                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l152_3241db987f_5.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_27)
                                if value_28:
                                    value_30 = ": "
                                    value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l152_3241db987f_5.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = ""
                                    value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_36, value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_32, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_29 = value_42
                                else:
                                    value_43 = ""
                                    value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                                    _stmt_stack[-1].append(value_44)
                                    value_29 = value_44
                                value_45 = _Cell(value_29)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = ""
                                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_47, value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_25, value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = _roots.keep(_Vector([value_54], 1))
                                local_t2p_l153_32630c5be0_55 = _roots.bind(_Cell(value_55))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_57 = _roots.keep(local_t2p_l153_32630c5be0_55)
                            value_58 = value_57
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_22, value_59)
                        _stmt_stack[-1].append(value_60)
                        raise _Thrown("_exception_e18b50ad06c684", value_60, True)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l151_9fc4f6207a_4.get()
                        _stmt_stack[-1].append(value_61)
                        raise _Return(value_61)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_62)
                raise _Return(value_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_31082____ad329f0f54 = False
def fn_chunk_react_virtual_mjs_t2p_fn_31082____ad329f0f54(state, local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1, local_t2p_l176_e12fe5541c_2, local_t2p_l177_6943ff4e80_3, local_t2p_l178_3fae759af4_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_31082____ad329f0f54"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_31082____ad329f0f54, unit_8bbb157562b1, unit_ac73ed8aef22
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_31082____ad329f0f54:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_31082____ad329f0f54 = True
    with state._heap.frame(state, (local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1, local_t2p_l176_e12fe5541c_2, local_t2p_l177_6943ff4e80_3, local_t2p_l178_3fae759af4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l174_40543aba3e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l178_3fae759af4_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_7, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("start")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_1596____98c6fd7789 = False
def fn_chunk_react_virtual_mjs_t2p_fn_1596____98c6fd7789(state, local_t2p_l691_23161ab220_0, local_t2p_l692_134db50d7d_1, local_t2p_l693_291882e2f9_2, local_t2p_l694_4663863b8a_3, local_t2p_l695_c036deef79_4, local_t2p_l696_cdc11a75b6_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_1596____98c6fd7789"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_1596____98c6fd7789, unit_3d0c4d3b503e, unit_4029e073410b, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_1596____98c6fd7789:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_f as unit_4029e073410b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_1596____98c6fd7789 = True
    with state._heap.frame(state, (local_t2p_l691_23161ab220_0, local_t2p_l692_134db50d7d_1, local_t2p_l693_291882e2f9_2, local_t2p_l694_4663863b8a_3, local_t2p_l695_c036deef79_4, local_t2p_l696_cdc11a75b6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("timeoutId")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l697_7c5a81d2ed_9 = value_9
                _roots.scopes[-1].append(local_t2p_l697_7c5a81d2ed_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l697_7c5a81d2ed_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_16 = _Cell("Object")
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(True)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_16, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l698_842daee19c_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l698_842daee19c_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l698_842daee19c_18
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = "assign"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_21, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l699_7be156771c_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l699_7be156771c_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l698_842daee19c_18
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l699_7be156771c_25
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_28, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l700_7aaa304b72_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l700_7aaa304b72_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = local_t2p_l700_7aaa304b72_31
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l698_842daee19c_18
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l699_7be156771c_25
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_39 = _Cell("")
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(0.0)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell("function(...args){targetWindow.clearTimeout(timeoutId);timeoutId=targetWindow.setTimeout(()=>fn.apply(this,args),ms)}")
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(True)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(True)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l694_4663863b8a_3.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l695_c036deef79_4.get()
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l696_cdc11a75b6_5.get()
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = local_t2p_l697_7c5a81d2ed_9
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            def value_52(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6, argument7):
                                    return unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_1654____80bb844bbc(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                def clone():
                                    value_53 = capture0.get()
                                    value_54 = _storage._copy_e18b50ad06c684(value_53, True)
                                    value_55 = _Cell(value_54)
                                    value_56 = capture1.get()
                                    value_57 = _storage._copy_e18b50ad06c684(value_56, True)
                                    value_58 = _Cell(value_57)
                                    value_59 = capture2.get()
                                    value_60 = _storage._copy_e18b50ad06c684(value_59, True)
                                    value_61 = _Cell(value_60)
                                    value_62 = capture3.get()
                                    value_63 = _Cell(value_62)
                                    return value_52(value_55, value_58, value_61, value_63)
                                return _Function(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_1654____80bb844bbc, invoke, clone, state._function_code(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_1654____80bb844bbc), (state, capture0, capture1, capture2, capture3,))
                            value_64 = _roots.keep(value_52(value_45, value_47, value_49, value_51))
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_39, value_40, value_41, value_42, value_43, value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_68 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_68)
                                    local_t2p_l701_5f794eb7c4_68 = value_68
                                    _roots.scopes[-1].append(local_t2p_l701_5f794eb7c4_68)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_70 = local_t2p_l701_5f794eb7c4_68
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell("cancel")
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell("cancel")
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell("()=>{targetWindow.clearTimeout(timeoutId)}")
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(False)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(True)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = local_t2p_l694_4663863b8a_3.get()
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = local_t2p_l697_7c5a81d2ed_9
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    def value_82(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_1780____cf9297286a(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_83 = capture0.get()
                                            value_84 = _storage._copy_e18b50ad06c684(value_83, True)
                                            value_85 = _Cell(value_84)
                                            value_86 = capture1.get()
                                            value_87 = _Cell(value_86)
                                            return value_82(value_85, value_87)
                                        return _Function(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_1780____cf9297286a, invoke, clone, state._function_code(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_1780____cf9297286a), (state, capture0, capture1,))
                                    value_88 = _roots.keep(value_82(value_79, value_81))
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_73, value_74, value_75, value_76, value_77, value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_71, value_72, value_91)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_93 = local_t2p_l701_5f794eb7c4_68
                                value_94 = value_93
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = _roots.keep(_Vector([value_67, value_95], 2))
                            local_t2p_l702_aeca9e656a_96 = _roots.bind(_Cell(value_96))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_98 = _roots.keep(local_t2p_l702_aeca9e656a_96)
                        value_99 = value_98
                    value_100 = _Cell(value_99)
                    _stmt_stack[-1].append(value_100)
                    value_101 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_34, value_36, value_38, value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = value_101
                _roots.operands[0].append(value_102)
                return value_102
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_103)
                return value_103
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_1596____2346ca5bf6 = False
def fn_chunk_react_virtual_mjs_t2p_call_1596____2346ca5bf6(state, local_t2p_l703_80f3c30de0_0, local_t2p_l704_98633b8250_1, local_t2p_l705_e7f5534963_2, local_t2p_l706_09657225a7_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_1596____2346ca5bf6"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_1596____2346ca5bf6, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_1596____2346ca5bf6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_1596____2346ca5bf6 = True
    with state._heap.frame(state, (local_t2p_l703_80f3c30de0_0, local_t2p_l704_98633b8250_1, local_t2p_l705_e7f5534963_2, local_t2p_l706_09657225a7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l706_09657225a7_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l703_80f3c30de0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l704_98633b8250_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l706_09657225a7_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l706_09657225a7_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l706_09657225a7_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn_chunk_react_virtual_mjs_t2p_fn_1596____98c6fd7789(state, value_6, value_8, value_10, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_2927____a30e09e0ad = False
def fn_chunk_react_virtual_mjs_t2p_call_2927____a30e09e0ad(state, local_t2p_l807_11a7516021_0, local_t2p_l808_fcfd6368a8_1, local_t2p_l809_89e6ac0d34_2, local_t2p_l810_81e3dd0f30_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_2927____a30e09e0ad"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_2927____a30e09e0ad, unit_010ddc700f9b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_2927____a30e09e0ad:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_2927____a30e09e0ad = True
    with state._heap.frame(state, (local_t2p_l807_11a7516021_0, local_t2p_l808_fcfd6368a8_1, local_t2p_l809_89e6ac0d34_2, local_t2p_l810_81e3dd0f30_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l810_81e3dd0f30_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l807_11a7516021_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l808_fcfd6368a8_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_fn_2927____fb9f8def13(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_3340____307783866f = False
def fn_chunk_react_virtual_mjs_t2p_fn_3340____307783866f(state, local_t2p_l851_e0ba5d4a20_0, local_t2p_l852_424eb2d74c_1, local_t2p_l853_a16b08583d_2, local_t2p_l854_15d1a88b43_3, local_t2p_l855_9448e4b991_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_3340____307783866f"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_3340____307783866f, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_3340____307783866f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_3340____307783866f = True
    with state._heap.frame(state, (local_t2p_l851_e0ba5d4a20_0, local_t2p_l852_424eb2d74c_1, local_t2p_l853_a16b08583d_2, local_t2p_l854_15d1a88b43_3, local_t2p_l855_9448e4b991_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l852_424eb2d74c_1.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l856_5b0935ece8_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l856_5b0935ece8_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l856_5b0935ece8_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "unobserve"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l857_d26d744a14_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l857_d26d744a14_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l856_5b0935ece8_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l857_d26d744a14_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l858_b94bc366e1_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l858_b94bc366e1_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l858_b94bc366e1_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l856_5b0935ece8_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l857_d26d744a14_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l851_e0ba5d4a20_0.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _roots.keep(_Vector([value_32], 1))
                            local_t2p_l859_766004e18a_33 = _roots.bind(_Cell(value_33))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l859_766004e18a_33)
                        value_36 = value_35
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = value_38
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_40)
                return value_40
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_5017____eeaa52cef6 = False
def fn_chunk_react_virtual_mjs_t2p_fn_5017____eeaa52cef6(state, local_t2p_l1104_b2e9ccb814_0, local_t2p_l1105_9b84fb5548_1, local_t2p_l1106_9c8d00aa3c_2, local_t2p_l1107_9cec19b6df_3, local_t2p_l1108_afe448de57_4, local_t2p_l1109_d7d3661532_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_5017____eeaa52cef6"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_5017____eeaa52cef6, unit_232313f05355, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_5017____eeaa52cef6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_5017____eeaa52cef6 = True
    with state._heap.frame(state, (local_t2p_l1104_b2e9ccb814_0, local_t2p_l1105_9b84fb5548_1, local_t2p_l1106_9c8d00aa3c_2, local_t2p_l1107_9cec19b6df_3, local_t2p_l1108_afe448de57_4, local_t2p_l1109_d7d3661532_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1109_d7d3661532_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("options")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("useCachedMeasurements")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_14)
                if value_15:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_16 = _Cell("index")
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(False)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                            _stmt_stack[-1].append(value_18)
                            local_t2p_l1110_fb1984120f_18 = _roots.bind(_Cell(value_18))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_20 = _Cell("key")
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(False)
                            _stmt_stack[-1].append(value_21)
                            value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                            _stmt_stack[-1].append(value_22)
                            local_t2p_l1111_d7942d751b_22 = _roots.bind(_Cell(value_22))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_24 = local_t2p_l1110_fb1984120f_18.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            with _roots.heap.scope_context:
                                try:
                                    value_26 = local_t2p_l1109_d7d3661532_5.get()
                                    local_t2p_l1112_37cf3d75dc_26 = value_26
                                    _roots.scopes[-1].append(local_t2p_l1112_37cf3d75dc_26)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l1112_37cf3d75dc_26
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = "indexFromElement"
                                    value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                                    _stmt_stack[-1].append(value_33)
                                    local_t2p_l1113_b2a2107126_33 = value_33
                                    _roots.scopes[-1].append(local_t2p_l1113_b2a2107126_33)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_35 = local_t2p_l1112_37cf3d75dc_26
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = local_t2p_l1113_b2a2107126_33
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    local_t2p_l1114_b0fac9944d_39 = value_39
                                    _roots.scopes[-1].append(local_t2p_l1114_b0fac9944d_39)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_41 = local_t2p_l1114_b0fac9944d_39
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l1112_37cf3d75dc_26
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = local_t2p_l1113_b2a2107126_33
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                with _roots.heap.scope_context:
                                    try:
                                        value_47 = local_t2p_l1107_9cec19b6df_3.get()
                                        value_48 = _Cell(value_47)
                                        value_49 = _Vector([value_48], 1)
                                        local_t2p_l1115_dbd1b89ee8_49 = _roots.bind(_Cell(value_49))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_51 = _roots.keep(local_t2p_l1115_dbd1b89ee8_49)
                                    value_52 = value_51
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_42, value_44, value_46, value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = value_54
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_56)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_58 = local_t2p_l1111_d7942d751b_22.get()
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_60 = local_t2p_l1109_d7d3661532_5.get()
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell("options")
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_61, value_62)
                                    _stmt_stack[-1].append(value_63)
                                    local_t2p_l1116_2736728410_63 = value_63
                                    _roots.scopes[-1].append(local_t2p_l1116_2736728410_63)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_65 = local_t2p_l1116_2736728410_63
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = "getItemKey"
                                    value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_66, value_69)
                                    _stmt_stack[-1].append(value_70)
                                    local_t2p_l1117_af23be2dfd_70 = value_70
                                    _roots.scopes[-1].append(local_t2p_l1117_af23be2dfd_70)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_72 = local_t2p_l1116_2736728410_63
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = local_t2p_l1117_af23be2dfd_70
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_73, value_75)
                                    _stmt_stack[-1].append(value_76)
                                    local_t2p_l1118_aebb9bd0d5_76 = value_76
                                    _roots.scopes[-1].append(local_t2p_l1118_aebb9bd0d5_76)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_78 = local_t2p_l1118_aebb9bd0d5_76
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = local_t2p_l1116_2736728410_63
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = local_t2p_l1117_af23be2dfd_70
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_84 = local_t2p_l1110_fb1984120f_18.get()
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = _Cell(value_84)
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85)
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = _Cell(value_86)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = _roots.keep(_Vector([value_87], 1))
                                        local_t2p_l1119_a7f4635d43_88 = _roots.bind(_Cell(value_88))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_90 = _roots.keep(local_t2p_l1119_a7f4635d43_88)
                                    value_91 = value_90
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_79, value_81, value_83, value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = value_93
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_59, value_95)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_97 = local_t2p_l1109_d7d3661532_5.get()
                                            _stmt_stack[-1].append(value_97)
                                            value_98 = _Cell(value_97)
                                            _stmt_stack[-1].append(value_98)
                                            value_99 = _Cell("itemSizeCache")
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_98, value_99)
                                            _stmt_stack[-1].append(value_100)
                                            local_t2p_l1120_c39107b961_100 = value_100
                                            _roots.scopes[-1].append(local_t2p_l1120_c39107b961_100)
                                        with _roots.heap.statement_context:
                                            value_102 = local_t2p_l1120_c39107b961_100
                                            value_103 = _Cell(value_102)
                                            _stmt_stack[-1].append(value_103)
                                            value_104 = "get"
                                            value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = _Cell(value_105)
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_103, value_106)
                                            _stmt_stack[-1].append(value_107)
                                            local_t2p_l1121_bb05cbfa67_107 = value_107
                                            _roots.scopes[-1].append(local_t2p_l1121_bb05cbfa67_107)
                                        with _roots.heap.statement_context:
                                            value_109 = local_t2p_l1120_c39107b961_100
                                            value_110 = _Cell(value_109)
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = local_t2p_l1121_bb05cbfa67_107
                                            value_112 = _Cell(value_111)
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_110, value_112)
                                            _stmt_stack[-1].append(value_113)
                                            local_t2p_l1122_b3c1f89f72_113 = value_113
                                            _roots.scopes[-1].append(local_t2p_l1122_b3c1f89f72_113)
                                        value_115 = local_t2p_l1122_b3c1f89f72_113
                                        value_116 = _Cell(value_115)
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = local_t2p_l1120_c39107b961_100
                                        value_118 = _Cell(value_117)
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = local_t2p_l1121_bb05cbfa67_107
                                        value_120 = _Cell(value_119)
                                        _stmt_stack[-1].append(value_120)
                                        def value_121():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_122 = local_t2p_l1111_d7942d751b_22.get()
                                                    _stmt_stack[-1].append(value_122)
                                                    value_123 = _Cell(value_122)
                                                    _stmt_stack[-1].append(value_123)
                                                    value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123)
                                                    _stmt_stack[-1].append(value_124)
                                                    value_125 = _Cell(value_124)
                                                    _stmt_stack[-1].append(value_125)
                                                    value_126 = _roots.keep(_Vector([value_125], 1))
                                                    local_t2p_l1123_ac5b5e871f_126 = _roots.bind(_Cell(value_126))
                                                value_128 = _roots.keep(local_t2p_l1123_ac5b5e871f_126)
                                                value_129 = value_128
                                            return value_129
                                        value_130 = _roots.keep(value_121())
                                        value_131 = _Cell(value_130)
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_116, value_118, value_120, value_131)
                                        _stmt_stack[-1].append(value_132)
                                        value_133 = value_132
                                    local_t2p_l1124_23445257a5_133 = value_133
                                    _roots.scopes[-1].append(local_t2p_l1124_23445257a5_133)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_135 = local_t2p_l1124_23445257a5_133
                                value_136 = value_135.tag
                                value_137 = value_136 == 0
                                value_138 = value_137
                                if not value_137:
                                    value_139 = local_t2p_l1124_23445257a5_133
                                    value_140 = value_139.tag
                                    value_141 = value_140 == 1
                                    value_138 = value_141
                                if value_138:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_143 = local_t2p_l1109_d7d3661532_5.get()
                                            _stmt_stack[-1].append(value_143)
                                            value_144 = _Cell(value_143)
                                            _stmt_stack[-1].append(value_144)
                                            value_145 = _Cell("options")
                                            _stmt_stack[-1].append(value_145)
                                            value_146 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_144, value_145)
                                            _stmt_stack[-1].append(value_146)
                                            local_t2p_l1125_d5b13939e9_146 = value_146
                                            _roots.scopes[-1].append(local_t2p_l1125_d5b13939e9_146)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_148 = local_t2p_l1125_d5b13939e9_146
                                            value_149 = _Cell(value_148)
                                            _stmt_stack[-1].append(value_149)
                                            value_150 = "estimateSize"
                                            value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
                                            _stmt_stack[-1].append(value_151)
                                            value_152 = _Cell(value_151)
                                            _stmt_stack[-1].append(value_152)
                                            value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_149, value_152)
                                            _stmt_stack[-1].append(value_153)
                                            local_t2p_l1126_0bb08889cf_153 = value_153
                                            _roots.scopes[-1].append(local_t2p_l1126_0bb08889cf_153)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_155 = local_t2p_l1125_d5b13939e9_146
                                            value_156 = _Cell(value_155)
                                            _stmt_stack[-1].append(value_156)
                                            value_157 = local_t2p_l1126_0bb08889cf_153
                                            value_158 = _Cell(value_157)
                                            _stmt_stack[-1].append(value_158)
                                            value_159 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_156, value_158)
                                            _stmt_stack[-1].append(value_159)
                                            local_t2p_l1127_4f25995696_159 = value_159
                                            _roots.scopes[-1].append(local_t2p_l1127_4f25995696_159)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_161 = local_t2p_l1127_4f25995696_159
                                        value_162 = _Cell(value_161)
                                        _stmt_stack[-1].append(value_162)
                                        value_163 = local_t2p_l1125_d5b13939e9_146
                                        value_164 = _Cell(value_163)
                                        _stmt_stack[-1].append(value_164)
                                        value_165 = local_t2p_l1126_0bb08889cf_153
                                        value_166 = _Cell(value_165)
                                        _stmt_stack[-1].append(value_166)
                                        def value_167():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_168 = local_t2p_l1110_fb1984120f_18.get()
                                                    _stmt_stack[-1].append(value_168)
                                                    value_169 = _Cell(value_168)
                                                    _stmt_stack[-1].append(value_169)
                                                    value_170 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_169)
                                                    _stmt_stack[-1].append(value_170)
                                                    value_171 = _Cell(value_170)
                                                    _stmt_stack[-1].append(value_171)
                                                    value_172 = _roots.keep(_Vector([value_171], 1))
                                                    local_t2p_l1128_a1f5f07b7e_172 = _roots.bind(_Cell(value_172))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_174 = _roots.keep(local_t2p_l1128_a1f5f07b7e_172)
                                                value_175 = value_174
                                            return value_175
                                        value_176 = _roots.keep(value_167())
                                        value_177 = _Cell(value_176)
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_162, value_164, value_166, value_177)
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = value_178
                                    value_142 = value_179
                                else:
                                    value_180 = local_t2p_l1124_23445257a5_133
                                    value_142 = value_180
                                value_181 = _roots.keep(value_142)
                            _roots.operands[0].append(value_181)
                            return value_181
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_182 = local_t2p_l1108_afe448de57_4.get()
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_183, value_185)
                value_187 = value_186
                value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_187,))
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_189)
                if value_190:
                    with _roots.heap.scope_context:
                        try:
                            value_192 = 0.0
                            value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_192,))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_194)
                        value_195 = value_194
                    value_191 = value_195
                else:
                    value_196 = local_t2p_l1108_afe448de57_4.get()
                    _stmt_stack[-1].append(value_196)
                    value_197 = _Cell(value_196)
                    _stmt_stack[-1].append(value_197)
                    value_198 = _Cell("borderBoxSize")
                    _stmt_stack[-1].append(value_198)
                    value_199 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_197, value_198)
                    _stmt_stack[-1].append(value_199)
                    value_191 = value_199
                value_200 = _Cell(value_191)
                _stmt_stack[-1].append(value_200)
                value_201 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_200)
                if value_201:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_202 = _Cell("box")
                            _stmt_stack[-1].append(value_202)
                            value_203 = _Cell(False)
                            _stmt_stack[-1].append(value_203)
                            value_204 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_202, value_203)
                            _stmt_stack[-1].append(value_204)
                            local_t2p_l1129_24b8944fa4_204 = _roots.bind(_Cell(value_204))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_206 = local_t2p_l1129_24b8944fa4_204.get()
                            _stmt_stack[-1].append(value_206)
                            value_207 = _Cell(value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = local_t2p_l1108_afe448de57_4.get()
                            _stmt_stack[-1].append(value_208)
                            value_209 = _Cell(value_208)
                            _stmt_stack[-1].append(value_209)
                            value_210 = _Cell("borderBoxSize")
                            _stmt_stack[-1].append(value_210)
                            value_211 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_209, value_210)
                            _stmt_stack[-1].append(value_211)
                            value_212 = _Cell(value_211)
                            _stmt_stack[-1].append(value_212)
                            value_213 = 0.0
                            value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_213,))
                            _stmt_stack[-1].append(value_214)
                            value_215 = _Cell(value_214)
                            _stmt_stack[-1].append(value_215)
                            value_216 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_212, value_215)
                            _stmt_stack[-1].append(value_216)
                            value_217 = _Cell(value_216)
                            _stmt_stack[-1].append(value_217)
                            value_218 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_207, value_217)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_219 = local_t2p_l1129_24b8944fa4_204.get()
                            _stmt_stack[-1].append(value_219)
                            value_220 = _Cell(value_219)
                            _stmt_stack[-1].append(value_220)
                            value_221 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_220)
                            _stmt_stack[-1].append(value_221)
                            value_222 = _Cell(value_221)
                            _stmt_stack[-1].append(value_222)
                            value_223 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_222)
                            if value_223:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_224 = _Cell("Math")
                                            _stmt_stack[-1].append(value_224)
                                            value_225 = _Cell(True)
                                            _stmt_stack[-1].append(value_225)
                                            value_226 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_224, value_225)
                                            _stmt_stack[-1].append(value_226)
                                            local_t2p_l1130_1245eab668_226 = value_226
                                            _roots.scopes[-1].append(local_t2p_l1130_1245eab668_226)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_228 = local_t2p_l1130_1245eab668_226
                                            value_229 = _Cell(value_228)
                                            _stmt_stack[-1].append(value_229)
                                            value_230 = "round"
                                            value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_230,))
                                            _stmt_stack[-1].append(value_231)
                                            value_232 = _Cell(value_231)
                                            _stmt_stack[-1].append(value_232)
                                            value_233 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_229, value_232)
                                            _stmt_stack[-1].append(value_233)
                                            local_t2p_l1131_ecf8788dfa_233 = value_233
                                            _roots.scopes[-1].append(local_t2p_l1131_ecf8788dfa_233)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_235 = local_t2p_l1130_1245eab668_226
                                            value_236 = _Cell(value_235)
                                            _stmt_stack[-1].append(value_236)
                                            value_237 = local_t2p_l1131_ecf8788dfa_233
                                            value_238 = _Cell(value_237)
                                            _stmt_stack[-1].append(value_238)
                                            value_239 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_236, value_238)
                                            _stmt_stack[-1].append(value_239)
                                            local_t2p_l1132_4570ac54ee_239 = value_239
                                            _roots.scopes[-1].append(local_t2p_l1132_4570ac54ee_239)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_241 = local_t2p_l1132_4570ac54ee_239
                                        value_242 = _Cell(value_241)
                                        _stmt_stack[-1].append(value_242)
                                        value_243 = local_t2p_l1130_1245eab668_226
                                        value_244 = _Cell(value_243)
                                        _stmt_stack[-1].append(value_244)
                                        value_245 = local_t2p_l1131_ecf8788dfa_233
                                        value_246 = _Cell(value_245)
                                        _stmt_stack[-1].append(value_246)
                                        def value_247():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_248 = local_t2p_l1129_24b8944fa4_204.get()
                                                    _stmt_stack[-1].append(value_248)
                                                    value_249 = _Cell(value_248)
                                                    _stmt_stack[-1].append(value_249)
                                                    value_250 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_249)
                                                    _stmt_stack[-1].append(value_250)
                                                    value_251 = _Cell(value_250)
                                                    _stmt_stack[-1].append(value_251)
                                                    value_252 = local_t2p_l1109_d7d3661532_5.get()
                                                    _stmt_stack[-1].append(value_252)
                                                    value_253 = _Cell(value_252)
                                                    _stmt_stack[-1].append(value_253)
                                                    value_254 = _Cell("options")
                                                    _stmt_stack[-1].append(value_254)
                                                    value_255 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_253, value_254)
                                                    _stmt_stack[-1].append(value_255)
                                                    value_256 = _Cell(value_255)
                                                    _stmt_stack[-1].append(value_256)
                                                    value_257 = _Cell("horizontal")
                                                    _stmt_stack[-1].append(value_257)
                                                    value_258 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_256, value_257)
                                                    _stmt_stack[-1].append(value_258)
                                                    value_259 = _Cell(value_258)
                                                    _stmt_stack[-1].append(value_259)
                                                    value_260 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_259)
                                                    if value_260:
                                                        value_262 = "inlineSize"
                                                        value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_262,))
                                                        _stmt_stack[-1].append(value_263)
                                                        value_261 = value_263
                                                    else:
                                                        value_264 = "blockSize"
                                                        value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_264,))
                                                        _stmt_stack[-1].append(value_265)
                                                        value_261 = value_265
                                                    value_266 = _Cell(value_261)
                                                    _stmt_stack[-1].append(value_266)
                                                    value_267 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_251, value_266)
                                                    _stmt_stack[-1].append(value_267)
                                                    value_268 = _Cell(value_267)
                                                    _stmt_stack[-1].append(value_268)
                                                    value_269 = _roots.keep(_Vector([value_268], 1))
                                                    local_t2p_l1133_0ef4a9882e_269 = _roots.bind(_Cell(value_269))
                                                value_271 = _roots.keep(local_t2p_l1133_0ef4a9882e_269)
                                                value_272 = value_271
                                            return value_272
                                        value_273 = _roots.keep(value_247())
                                        value_274 = _Cell(value_273)
                                        _stmt_stack[-1].append(value_274)
                                        value_275 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_242, value_244, value_246, value_274)
                                        _stmt_stack[-1].append(value_275)
                                        value_276 = value_275
                                    _roots.operands[0].append(value_276)
                                    return value_276
                            else:
                                pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_277 = local_t2p_l1108_afe448de57_4.get()
                _stmt_stack[-1].append(value_277)
                value_278 = _Cell(value_277)
                _stmt_stack[-1].append(value_278)
                value_279 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_278)
                value_280 = not (value_279)
                value_281 = value_280
                value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_281,))
                _stmt_stack[-1].append(value_282)
                value_283 = _Cell(value_282)
                _stmt_stack[-1].append(value_283)
                value_284 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_283)
                if value_284:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_285 = _Cell("index")
                            _stmt_stack[-1].append(value_285)
                            value_286 = _Cell(False)
                            _stmt_stack[-1].append(value_286)
                            value_287 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_285, value_286)
                            _stmt_stack[-1].append(value_287)
                            local_t2p_l1134_0760a10d62_287 = value_287
                            _roots.scopes[-1].append(local_t2p_l1134_0760a10d62_287)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_289 = _Cell("key")
                            _stmt_stack[-1].append(value_289)
                            value_290 = _Cell(False)
                            _stmt_stack[-1].append(value_290)
                            value_291 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_289, value_290)
                            _stmt_stack[-1].append(value_291)
                            local_t2p_l1135_2adecf0759_291 = value_291
                            _roots.scopes[-1].append(local_t2p_l1135_2adecf0759_291)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_293 = _Cell("cachedSize")
                            _stmt_stack[-1].append(value_293)
                            value_294 = _Cell(False)
                            _stmt_stack[-1].append(value_294)
                            value_295 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_293, value_294)
                            _stmt_stack[-1].append(value_295)
                            local_t2p_l1136_47c7ec5d96_295 = value_295
                            _roots.scopes[-1].append(local_t2p_l1136_47c7ec5d96_295)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_297 = local_t2p_l1134_0760a10d62_287
                            value_298 = _Cell(value_297)
                            _stmt_stack[-1].append(value_298)
                            with _roots.heap.scope_context:
                                try:
                                    value_299 = local_t2p_l1109_d7d3661532_5.get()
                                    local_t2p_l1137_12b0df9f81_299 = value_299
                                    _roots.scopes[-1].append(local_t2p_l1137_12b0df9f81_299)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_301 = local_t2p_l1137_12b0df9f81_299
                                    value_302 = _Cell(value_301)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = "indexFromElement"
                                    value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_303,))
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = _Cell(value_304)
                                    _stmt_stack[-1].append(value_305)
                                    value_306 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_302, value_305)
                                    _stmt_stack[-1].append(value_306)
                                    local_t2p_l1138_803c20f5a9_306 = value_306
                                    _roots.scopes[-1].append(local_t2p_l1138_803c20f5a9_306)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_308 = local_t2p_l1137_12b0df9f81_299
                                    value_309 = _Cell(value_308)
                                    _stmt_stack[-1].append(value_309)
                                    value_310 = local_t2p_l1138_803c20f5a9_306
                                    value_311 = _Cell(value_310)
                                    _stmt_stack[-1].append(value_311)
                                    value_312 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_309, value_311)
                                    _stmt_stack[-1].append(value_312)
                                    local_t2p_l1139_adc0719576_312 = value_312
                                    _roots.scopes[-1].append(local_t2p_l1139_adc0719576_312)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_314 = local_t2p_l1139_adc0719576_312
                                value_315 = _Cell(value_314)
                                _stmt_stack[-1].append(value_315)
                                value_316 = local_t2p_l1137_12b0df9f81_299
                                value_317 = _Cell(value_316)
                                _stmt_stack[-1].append(value_317)
                                value_318 = local_t2p_l1138_803c20f5a9_306
                                value_319 = _Cell(value_318)
                                _stmt_stack[-1].append(value_319)
                                with _roots.heap.scope_context:
                                    try:
                                        value_320 = local_t2p_l1107_9cec19b6df_3.get()
                                        value_321 = _Cell(value_320)
                                        value_322 = _Vector([value_321], 1)
                                        local_t2p_l1140_d1dba124eb_322 = _roots.bind(_Cell(value_322))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_324 = _roots.keep(local_t2p_l1140_d1dba124eb_322)
                                    value_325 = value_324
                                value_326 = _Cell(value_325)
                                _stmt_stack[-1].append(value_326)
                                value_327 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_315, value_317, value_319, value_326)
                                _stmt_stack[-1].append(value_327)
                                value_328 = value_327
                            value_329 = _Cell(value_328)
                            _stmt_stack[-1].append(value_329)
                            value_330 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_298, value_329)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_331 = local_t2p_l1135_2adecf0759_291
                            value_332 = _Cell(value_331)
                            _stmt_stack[-1].append(value_332)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_333 = local_t2p_l1109_d7d3661532_5.get()
                                    _stmt_stack[-1].append(value_333)
                                    value_334 = _Cell(value_333)
                                    _stmt_stack[-1].append(value_334)
                                    value_335 = _Cell("options")
                                    _stmt_stack[-1].append(value_335)
                                    value_336 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_334, value_335)
                                    _stmt_stack[-1].append(value_336)
                                    local_t2p_l1141_7fa8b14fcb_336 = value_336
                                    _roots.scopes[-1].append(local_t2p_l1141_7fa8b14fcb_336)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_338 = local_t2p_l1141_7fa8b14fcb_336
                                    value_339 = _Cell(value_338)
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = "getItemKey"
                                    value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_340,))
                                    _stmt_stack[-1].append(value_341)
                                    value_342 = _Cell(value_341)
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_339, value_342)
                                    _stmt_stack[-1].append(value_343)
                                    local_t2p_l1142_1894439895_343 = value_343
                                    _roots.scopes[-1].append(local_t2p_l1142_1894439895_343)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_345 = local_t2p_l1141_7fa8b14fcb_336
                                    value_346 = _Cell(value_345)
                                    _stmt_stack[-1].append(value_346)
                                    value_347 = local_t2p_l1142_1894439895_343
                                    value_348 = _Cell(value_347)
                                    _stmt_stack[-1].append(value_348)
                                    value_349 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_346, value_348)
                                    _stmt_stack[-1].append(value_349)
                                    local_t2p_l1143_8eebfb4069_349 = value_349
                                    _roots.scopes[-1].append(local_t2p_l1143_8eebfb4069_349)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_351 = local_t2p_l1143_8eebfb4069_349
                                value_352 = _Cell(value_351)
                                _stmt_stack[-1].append(value_352)
                                value_353 = local_t2p_l1141_7fa8b14fcb_336
                                value_354 = _Cell(value_353)
                                _stmt_stack[-1].append(value_354)
                                value_355 = local_t2p_l1142_1894439895_343
                                value_356 = _Cell(value_355)
                                _stmt_stack[-1].append(value_356)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_357 = local_t2p_l1134_0760a10d62_287
                                        value_358 = _Cell(value_357)
                                        _stmt_stack[-1].append(value_358)
                                        value_359 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_358)
                                        _stmt_stack[-1].append(value_359)
                                        value_360 = _Cell(value_359)
                                        _stmt_stack[-1].append(value_360)
                                        value_361 = _roots.keep(_Vector([value_360], 1))
                                        local_t2p_l1144_c87b11c899_361 = _roots.bind(_Cell(value_361))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_363 = _roots.keep(local_t2p_l1144_c87b11c899_361)
                                    value_364 = value_363
                                value_365 = _Cell(value_364)
                                _stmt_stack[-1].append(value_365)
                                value_366 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_352, value_354, value_356, value_365)
                                _stmt_stack[-1].append(value_366)
                                value_367 = value_366
                            value_368 = _Cell(value_367)
                            _stmt_stack[-1].append(value_368)
                            value_369 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_332, value_368)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_370 = local_t2p_l1136_47c7ec5d96_295
                            value_371 = _Cell(value_370)
                            _stmt_stack[-1].append(value_371)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_372 = local_t2p_l1109_d7d3661532_5.get()
                                    _stmt_stack[-1].append(value_372)
                                    value_373 = _Cell(value_372)
                                    _stmt_stack[-1].append(value_373)
                                    value_374 = _Cell("itemSizeCache")
                                    _stmt_stack[-1].append(value_374)
                                    value_375 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_373, value_374)
                                    _stmt_stack[-1].append(value_375)
                                    local_t2p_l1145_410750a4d8_375 = value_375
                                    _roots.scopes[-1].append(local_t2p_l1145_410750a4d8_375)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_377 = local_t2p_l1145_410750a4d8_375
                                    value_378 = _Cell(value_377)
                                    _stmt_stack[-1].append(value_378)
                                    value_379 = "get"
                                    value_380 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_379,))
                                    _stmt_stack[-1].append(value_380)
                                    value_381 = _Cell(value_380)
                                    _stmt_stack[-1].append(value_381)
                                    value_382 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_378, value_381)
                                    _stmt_stack[-1].append(value_382)
                                    local_t2p_l1146_cfff42b6f7_382 = value_382
                                    _roots.scopes[-1].append(local_t2p_l1146_cfff42b6f7_382)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_384 = local_t2p_l1145_410750a4d8_375
                                    value_385 = _Cell(value_384)
                                    _stmt_stack[-1].append(value_385)
                                    value_386 = local_t2p_l1146_cfff42b6f7_382
                                    value_387 = _Cell(value_386)
                                    _stmt_stack[-1].append(value_387)
                                    value_388 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_385, value_387)
                                    _stmt_stack[-1].append(value_388)
                                    local_t2p_l1147_0f0441cc3f_388 = value_388
                                    _roots.scopes[-1].append(local_t2p_l1147_0f0441cc3f_388)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_390 = local_t2p_l1147_0f0441cc3f_388
                                value_391 = _Cell(value_390)
                                _stmt_stack[-1].append(value_391)
                                value_392 = local_t2p_l1145_410750a4d8_375
                                value_393 = _Cell(value_392)
                                _stmt_stack[-1].append(value_393)
                                value_394 = local_t2p_l1146_cfff42b6f7_382
                                value_395 = _Cell(value_394)
                                _stmt_stack[-1].append(value_395)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_396 = local_t2p_l1135_2adecf0759_291
                                        value_397 = _Cell(value_396)
                                        _stmt_stack[-1].append(value_397)
                                        value_398 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_397)
                                        _stmt_stack[-1].append(value_398)
                                        value_399 = _Cell(value_398)
                                        _stmt_stack[-1].append(value_399)
                                        value_400 = _roots.keep(_Vector([value_399], 1))
                                        local_t2p_l1148_47a2de92d5_400 = _roots.bind(_Cell(value_400))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_402 = _roots.keep(local_t2p_l1148_47a2de92d5_400)
                                    value_403 = value_402
                                value_404 = _Cell(value_403)
                                _stmt_stack[-1].append(value_404)
                                value_405 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_391, value_393, value_395, value_404)
                                _stmt_stack[-1].append(value_405)
                                value_406 = value_405
                            value_407 = _Cell(value_406)
                            _stmt_stack[-1].append(value_407)
                            value_408 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_371, value_407)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_409 = local_t2p_l1136_47c7ec5d96_295
                            value_410 = _Cell(value_409)
                            _stmt_stack[-1].append(value_410)
                            value_411 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_410)
                            _stmt_stack[-1].append(value_411)
                            value_412 = _Cell(value_411)
                            _stmt_stack[-1].append(value_412)
                            with _roots.heap.scope_context:
                                try:
                                    value_413 = 0.0
                                    value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_413,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_415 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_415)
                                value_416 = value_415
                            value_417 = _Cell(value_416)
                            _stmt_stack[-1].append(value_417)
                            value_418 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_412, value_417)
                            value_419 = not (value_418)
                            value_420 = value_419
                            value_421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_420,))
                            _stmt_stack[-1].append(value_421)
                            value_422 = _Cell(value_421)
                            _stmt_stack[-1].append(value_422)
                            value_423 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_422)
                            if value_423:
                                _stmt_stack.append([])
                                try:
                                    value_424 = local_t2p_l1136_47c7ec5d96_295
                                    value_425 = _Cell(value_424)
                                    _stmt_stack[-1].append(value_425)
                                    value_426 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_425)
                                    _stmt_stack[-1].append(value_426)
                                    _roots.operands[0].append(value_426)
                                    return value_426
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_427 = local_t2p_l1107_9cec19b6df_3.get()
                _stmt_stack[-1].append(value_427)
                value_428 = _Cell(value_427)
                _stmt_stack[-1].append(value_428)
                value_429 = local_t2p_l1109_d7d3661532_5.get()
                _stmt_stack[-1].append(value_429)
                value_430 = _Cell(value_429)
                _stmt_stack[-1].append(value_430)
                value_431 = _Cell("options")
                _stmt_stack[-1].append(value_431)
                value_432 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_430, value_431)
                _stmt_stack[-1].append(value_432)
                value_433 = _Cell(value_432)
                _stmt_stack[-1].append(value_433)
                value_434 = _Cell("horizontal")
                _stmt_stack[-1].append(value_434)
                value_435 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_433, value_434)
                _stmt_stack[-1].append(value_435)
                value_436 = _Cell(value_435)
                _stmt_stack[-1].append(value_436)
                value_437 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_436)
                if value_437:
                    value_439 = "offsetWidth"
                    value_440 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_439,))
                    _stmt_stack[-1].append(value_440)
                    value_438 = value_440
                else:
                    value_441 = "offsetHeight"
                    value_442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_441,))
                    _stmt_stack[-1].append(value_442)
                    value_438 = value_442
                value_443 = _Cell(value_438)
                _stmt_stack[-1].append(value_443)
                value_444 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_428, value_443)
                _stmt_stack[-1].append(value_444)
                _roots.operands[0].append(value_444)
                return value_444
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_445 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_445)
                return value_445
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_7016____aa220b8409 = False
def fn_chunk_react_virtual_mjs_t2p_fn_7016____aa220b8409(state, local_t2p_l1489_0387b22330_0, local_t2p_l1490_39ba8a5477_1, local_t2p_l1491_dd7adf9f24_2, local_t2p_l1492_348720cefc_3, local_t2p_l1493_3e03d262cd_4, local_t2p_l1494_94e871ed7a_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_7016____aa220b8409"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_7016____aa220b8409, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_aeda36f2ade4, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_7016____aa220b8409:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_3 as unit_aeda36f2ade4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_7016____aa220b8409 = True
    with state._heap.frame(state, (local_t2p_l1489_0387b22330_0, local_t2p_l1490_39ba8a5477_1, local_t2p_l1491_dd7adf9f24_2, local_t2p_l1492_348720cefc_3, local_t2p_l1493_3e03d262cd_4, local_t2p_l1494_94e871ed7a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l1494_94e871ed7a_5.get()
                        local_t2p_l1495_4f1b626b35_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1495_4f1b626b35_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l1495_4f1b626b35_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "forEach"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l1496_8947c97303_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l1496_8947c97303_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l1495_4f1b626b35_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l1496_8947c97303_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1497_9cb091352b_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1497_9cb091352b_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l1497_9cb091352b_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l1495_4f1b626b35_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l1496_8947c97303_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = _Cell("")
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(1.0)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("entry=>{const run=()=>{const node=entry.target;const index=this.indexFromElement(node);if(!node.isConnected){this.observer.unobserve(node);for(const[cacheKey,cachedNode]of this.elementsCache)if(cachedNode===node){this.elementsCache.delete(cacheKey);break}return}if(!this.isIndexInRange(index))return;if(this.shouldMeasureDuringScroll(index))this.resizeItem(index,this.options.measureElement(node,entry,this))};this.options.useAnimationFrameWithResizeObserver?requestAnimationFrame(run):run()}")
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(False)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(True)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l1489_0387b22330_0.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l1490_39ba8a5477_1.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            def value_37(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_7042____41f930d761(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_38 = capture0.get()
                                    value_39 = _Cell(value_38)
                                    value_40 = capture1.get()
                                    value_41 = _storage._copy_e18b50ad06c684(value_40, True)
                                    value_42 = _Cell(value_41)
                                    return value_37(value_39, value_42)
                                return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_7042____41f930d761, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_7042____41f930d761), (state, capture0, capture1,))
                            value_43 = _roots.keep(value_37(value_34, value_36))
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_28, value_29, value_30, value_31, value_32, value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _roots.keep(_Vector([value_46], 1))
                            local_t2p_l1498_b2674d39a4_47 = _roots.bind(_Cell(value_47))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_49 = _roots.keep(local_t2p_l1498_b2674d39a4_47)
                        value_50 = value_49
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = value_52
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_54)
                return value_54
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_6876____ee3a037063 = False
def fn_chunk_react_virtual_mjs_t2p_call_6876____ee3a037063(state, local_t2p_l1514_fb6db232c5_0, local_t2p_l1515_03dadc0f6a_1, local_t2p_l1516_06f61a9aa2_2, local_t2p_l1517_e1e7112b94_3, local_t2p_l1518_a18278d261_4, local_t2p_l1519_3a6d5b8c39_5, local_t2p_l1520_c39725d8eb_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_6876____ee3a037063"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_6876____ee3a037063, unit_b7330de0a65b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_6876____ee3a037063:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_6876____ee3a037063 = True
    with state._heap.frame(state, (local_t2p_l1514_fb6db232c5_0, local_t2p_l1515_03dadc0f6a_1, local_t2p_l1516_06f61a9aa2_2, local_t2p_l1517_e1e7112b94_3, local_t2p_l1518_a18278d261_4, local_t2p_l1519_3a6d5b8c39_5, local_t2p_l1520_c39725d8eb_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1514_fb6db232c5_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1515_03dadc0f6a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1516_06f61a9aa2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1520_c39725d8eb_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1517_e1e7112b94_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1518_a18278d261_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_fn_6876____debfb2de67(state, value_9, value_11, value_13, value_15, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                _roots.operands[0].append(value_20)
                return value_20
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_10361____705a01f456 = False
def fn_chunk_react_virtual_mjs_t2p_fn_10361____705a01f456(state, local_t2p_l1756_25fbec2ec3_0, local_t2p_l1757_1d9acc1885_1, local_t2p_l1758_fe53652931_2, local_t2p_l1759_d77ab98d2b_3, local_t2p_l1760_a56754c5c5_4, local_t2p_l1761_226bbb179e_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_10361____705a01f456"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_10361____705a01f456, unit_51fda80c043a, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_10361____705a01f456:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_10361____705a01f456 = True
    with state._heap.frame(state, (local_t2p_l1756_25fbec2ec3_0, local_t2p_l1757_1d9acc1885_1, local_t2p_l1758_fe53652931_2, local_t2p_l1759_d77ab98d2b_3, local_t2p_l1760_a56754c5c5_4, local_t2p_l1761_226bbb179e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("_a")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1762_7b5c061821_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1762_7b5c061821_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("_b")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1763_196a0fa073_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1763_196a0fa073_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1763_196a0fa073_18
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        def value_25():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_26 = local_t2p_l1757_1d9acc1885_1.get()
                                                    _stmt_stack[-1].append(value_26)
                                                    value_27 = _Cell(value_26)
                                                    _stmt_stack[-1].append(value_27)
                                                    value_28 = _Cell("options")
                                                    _stmt_stack[-1].append(value_28)
                                                    value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                                    _stmt_stack[-1].append(value_29)
                                                    local_t2p_l1764_761977bbe0_29 = value_29
                                                    _roots.scopes[-1].append(local_t2p_l1764_761977bbe0_29)
                                                with _roots.heap.statement_context:
                                                    value_31 = local_t2p_l1762_7b5c061821_9.get()
                                                    _stmt_stack[-1].append(value_31)
                                                    value_32 = _Cell(value_31)
                                                    _stmt_stack[-1].append(value_32)
                                                    value_33 = local_t2p_l1764_761977bbe0_29
                                                    value_34 = _Cell(value_33)
                                                    _stmt_stack[-1].append(value_34)
                                                    value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_32, value_34)
                                                value_36 = local_t2p_l1764_761977bbe0_29
                                                value_37 = value_36
                                            return value_37
                                        value_38 = _roots.keep(value_25())
                                        value_39 = value_38
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell("onChange")
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_40, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l1765_66a86edfd2_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l1765_66a86edfd2_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l1763_196a0fa073_18
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = local_t2p_l1765_66a86edfd2_42
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_45, value_47)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_49 = local_t2p_l1765_66a86edfd2_42
                                value_50 = value_49
                            value_51 = _roots.keep(value_50)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_52, value_54)
                        value_56 = value_55
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
                        _stmt_stack[-1].append(value_57)
                        local_t2p_l1766_b803a03842_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l1766_b803a03842_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_59 = local_t2p_l1766_b803a03842_57
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_60)
                    if value_61:
                        value_63 = local_t2p_l1766_b803a03842_57
                        value_62 = value_63
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_64 = local_t2p_l1763_196a0fa073_18
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65)
                                _stmt_stack[-1].append(value_66)
                                local_t2p_l1767_da81caf929_66 = value_66
                                _roots.scopes[-1].append(local_t2p_l1767_da81caf929_66)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_68 = local_t2p_l1767_da81caf929_66
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = "call"
                                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                                _stmt_stack[-1].append(value_71)
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_69, value_72)
                                _stmt_stack[-1].append(value_73)
                                local_t2p_l1768_42c9df9c34_73 = value_73
                                _roots.scopes[-1].append(local_t2p_l1768_42c9df9c34_73)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_75 = local_t2p_l1767_da81caf929_66
                                value_76 = _Cell(value_75)
                                _stmt_stack[-1].append(value_76)
                                value_77 = local_t2p_l1768_42c9df9c34_73
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_76, value_78)
                                _stmt_stack[-1].append(value_79)
                                local_t2p_l1769_49d1eccc2f_79 = value_79
                                _roots.scopes[-1].append(local_t2p_l1769_49d1eccc2f_79)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_81 = local_t2p_l1769_49d1eccc2f_79
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = local_t2p_l1767_da81caf929_66
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l1768_42c9df9c34_73
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_87 = local_t2p_l1762_7b5c061821_9.get()
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = local_t2p_l1757_1d9acc1885_1.get()
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = local_t2p_l1761_226bbb179e_5.get()
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _roots.keep(_Vector([value_90, value_92, value_94], 3))
                                    local_t2p_l1770_1bbe12fe52_95 = _roots.bind(_Cell(value_95))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_97 = _roots.keep(local_t2p_l1770_1bbe12fe52_95)
                                value_98 = value_97
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_82, value_84, value_86, value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = value_100
                        value_62 = value_101
                    value_102 = _roots.keep(value_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_103)
                return value_103
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_12605___c4dbe6a418 = False
def fn_chunk_react_virtual_mjs_t2p_call_12605___c4dbe6a418(state, local_t2p_l2022_abd7266ad3_0, local_t2p_l2023_216a383f8e_1, local_t2p_l2024_1b5c157ef9_2, local_t2p_l2025_8c86e5e9eb_3, local_t2p_l2026_c3ce8ca4e1_4, local_t2p_l2027_7b6740b37e_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_12605___c4dbe6a418"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_12605___c4dbe6a418, unit_f5afe0c4ff8d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_12605___c4dbe6a418:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_5 as unit_f5afe0c4ff8d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_12605___c4dbe6a418 = True
    with state._heap.frame(state, (local_t2p_l2022_abd7266ad3_0, local_t2p_l2023_216a383f8e_1, local_t2p_l2024_1b5c157ef9_2, local_t2p_l2025_8c86e5e9eb_3, local_t2p_l2026_c3ce8ca4e1_4, local_t2p_l2027_7b6740b37e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2022_abd7266ad3_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2023_216a383f8e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2027_7b6740b37e_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2024_1b5c157ef9_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2025_8c86e5e9eb_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_fn_12605____c1c8bf4691(state, value_8, value_10, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_11255____5db003e51b = False
def fn_chunk_react_virtual_mjs_t2p_fn_11255____5db003e51b(state, local_t2p_l2110_cc7109ba0f_0, local_t2p_l2111_6ade49251f_1, local_t2p_l2112_efb6af0976_2, local_t2p_l2113_72e716c4eb_3, local_t2p_l2114_3c49b0c4ba_4, local_t2p_l2115_20f3613a15_5, local_t2p_l2116_a66c5806b9_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_11255____5db003e51b"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_11255____5db003e51b, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_aeda36f2ade4, unit_b7330de0a65b, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e42c445a551a, unit_e4a160effbf3, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_11255____5db003e51b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_3 as unit_aeda36f2ade4
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_b as unit_e42c445a551a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_11255____5db003e51b = True
    with state._heap.frame(state, (local_t2p_l2110_cc7109ba0f_0, local_t2p_l2111_6ade49251f_1, local_t2p_l2112_efb6af0976_2, local_t2p_l2113_72e716c4eb_3, local_t2p_l2114_3c49b0c4ba_4, local_t2p_l2115_20f3613a15_5, local_t2p_l2116_a66c5806b9_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("_a")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2117_42f2b061dc_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l2117_42f2b061dc_10.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("scrollElement")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l2118_3a811a72ad_19 = value_19
                _roots.scopes[-1].append(local_t2p_l2118_3a811a72ad_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("anchor")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l2119_d25c22f72e_23 = value_23
                _roots.scopes[-1].append(local_t2p_l2119_d25c22f72e_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l2118_3a811a72ad_19
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l2111_6ade49251f_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("options")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("enabled")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_34)
                if value_35:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_37 = local_t2p_l2111_6ade49251f_1.get()
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("options")
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                            _stmt_stack[-1].append(value_40)
                            local_t2p_l2120_0c71126b93_40 = value_40
                            _roots.scopes[-1].append(local_t2p_l2120_0c71126b93_40)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_42 = local_t2p_l2120_0c71126b93_40
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = "getScrollElement"
                            value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_43, value_46)
                            _stmt_stack[-1].append(value_47)
                            local_t2p_l2121_c76f1d3870_47 = value_47
                            _roots.scopes[-1].append(local_t2p_l2121_c76f1d3870_47)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_49 = local_t2p_l2120_0c71126b93_40
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l2121_c76f1d3870_47
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_50, value_52)
                            _stmt_stack[-1].append(value_53)
                            local_t2p_l2122_6c96736bc2_53 = value_53
                            _roots.scopes[-1].append(local_t2p_l2122_6c96736bc2_53)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_55 = local_t2p_l2122_6c96736bc2_53
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l2120_0c71126b93_40
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l2121_c76f1d3870_47
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = _Vector([], 0)
                                local_t2p_l2123_8a9aa65f75_61 = _roots.bind(_Cell(value_61))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_63 = _roots.keep(local_t2p_l2123_8a9aa65f75_61)
                            value_64 = value_63
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_56, value_58, value_60, value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = value_66
                    value_36 = value_67
                else:
                    value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    _stmt_stack[-1].append(value_68)
                    value_36 = value_68
                value_69 = _Cell(value_36)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_69)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_71 = local_t2p_l2111_6ade49251f_1.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("scrollElement")
                _stmt_stack[-1].append(value_73)
                value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_72, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l2118_3a811a72ad_19
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_75, value_79)
                value_81 = not (value_80)
                value_82 = value_81
                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_82,))
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_84)
                if value_85:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_86 = local_t2p_l2111_6ade49251f_1.get()
                                local_t2p_l2124_0126ad29f4_86 = value_86
                                _roots.scopes[-1].append(local_t2p_l2124_0126ad29f4_86)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_88 = local_t2p_l2124_0126ad29f4_86
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = "cleanup"
                                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_90,))
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_89, value_92)
                                _stmt_stack[-1].append(value_93)
                                local_t2p_l2125_8e365ce96a_93 = value_93
                                _roots.scopes[-1].append(local_t2p_l2125_8e365ce96a_93)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_95 = local_t2p_l2124_0126ad29f4_86
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = local_t2p_l2125_8e365ce96a_93
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_96, value_98)
                                _stmt_stack[-1].append(value_99)
                                local_t2p_l2126_883c1cfee5_99 = value_99
                                _roots.scopes[-1].append(local_t2p_l2126_883c1cfee5_99)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_101 = local_t2p_l2126_883c1cfee5_99
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l2124_0126ad29f4_86
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l2125_8e365ce96a_93
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            with _roots.heap.scope_context:
                                try:
                                    value_107 = _Vector([], 0)
                                    local_t2p_l2127_9e69c2e225_107 = _roots.bind(_Cell(value_107))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_109 = _roots.keep(local_t2p_l2127_9e69c2e225_107)
                                value_110 = value_109
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_102, value_104, value_106, value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = value_112
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_114 = local_t2p_l2118_3a811a72ad_19
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_117)
                        value_119 = not (value_118)
                        value_120 = value_119
                        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_120,))
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_122)
                        if value_123:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_124 = local_t2p_l2111_6ade49251f_1.get()
                                        local_t2p_l2128_b9cd7f34da_124 = value_124
                                        _roots.scopes[-1].append(local_t2p_l2128_b9cd7f34da_124)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_126 = local_t2p_l2128_b9cd7f34da_124
                                        value_127 = _Cell(value_126)
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = "maybeNotify"
                                        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = _Cell(value_129)
                                        _stmt_stack[-1].append(value_130)
                                        value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_127, value_130)
                                        _stmt_stack[-1].append(value_131)
                                        local_t2p_l2129_037c0c526d_131 = value_131
                                        _roots.scopes[-1].append(local_t2p_l2129_037c0c526d_131)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_133 = local_t2p_l2128_b9cd7f34da_124
                                        value_134 = _Cell(value_133)
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = local_t2p_l2129_037c0c526d_131
                                        value_136 = _Cell(value_135)
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_134, value_136)
                                        _stmt_stack[-1].append(value_137)
                                        local_t2p_l2130_58ab0aff0d_137 = value_137
                                        _roots.scopes[-1].append(local_t2p_l2130_58ab0aff0d_137)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_139 = local_t2p_l2130_58ab0aff0d_137
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = local_t2p_l2128_b9cd7f34da_124
                                    value_142 = _Cell(value_141)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = local_t2p_l2129_037c0c526d_131
                                    value_144 = _Cell(value_143)
                                    _stmt_stack[-1].append(value_144)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_145 = _Vector([], 0)
                                            local_t2p_l2131_81d0144348_145 = _roots.bind(_Cell(value_145))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_147 = _roots.keep(local_t2p_l2131_81d0144348_145)
                                        value_148 = value_147
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_140, value_142, value_144, value_149)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = value_150
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_152)
                                raise _Return(value_152)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            pass
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_153 = local_t2p_l2111_6ade49251f_1.get()
                                local_t2p_l2132_a3de062bdb_153 = value_153
                                _roots.scopes[-1].append(local_t2p_l2132_a3de062bdb_153)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_155 = "scrollElement"
                                value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_155,))
                                local_t2p_l2133_a1f614e70a_156 = value_156
                                _roots.scopes[-1].append(local_t2p_l2133_a1f614e70a_156)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_158 = local_t2p_l2118_3a811a72ad_19
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_159)
                                    _stmt_stack[-1].append(value_160)
                                    local_t2p_l2134_d72e05915b_160 = value_160
                                    _roots.scopes[-1].append(local_t2p_l2134_d72e05915b_160)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_162 = local_t2p_l2132_a3de062bdb_153
                                    value_163 = _Cell(value_162)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = local_t2p_l2133_a1f614e70a_156
                                    value_165 = _Cell(value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = local_t2p_l2134_d72e05915b_160
                                    value_167 = _Cell(value_166)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = _Cell(True)
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_163, value_165, value_167, value_168)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_170 = local_t2p_l2134_d72e05915b_160
                                value_171 = value_170
                            value_172 = _roots.keep(value_171)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_173 = local_t2p_l2111_6ade49251f_1.get()
                                _stmt_stack[-1].append(value_173)
                                value_174 = _Cell(value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = _Cell("scrollElement")
                                _stmt_stack[-1].append(value_175)
                                value_176 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_174, value_175)
                                _stmt_stack[-1].append(value_176)
                                local_t2p_l2135_a8c0a85d66_176 = value_176
                                _roots.scopes[-1].append(local_t2p_l2135_a8c0a85d66_176)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_178 = local_t2p_l2135_a8c0a85d66_176
                            value_179 = _Cell(value_178)
                            _stmt_stack[-1].append(value_179)
                            value_180 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_179)
                            if value_180:
                                value_182 = local_t2p_l2111_6ade49251f_1.get()
                                _stmt_stack[-1].append(value_182)
                                value_183 = _Cell(value_182)
                                _stmt_stack[-1].append(value_183)
                                value_184 = _Cell("scrollElement")
                                _stmt_stack[-1].append(value_184)
                                value_185 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_183, value_184)
                                _stmt_stack[-1].append(value_185)
                                value_186 = _Cell(value_185)
                                _stmt_stack[-1].append(value_186)
                                value_187 = "ownerDocument"
                                value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_187,))
                                _stmt_stack[-1].append(value_188)
                                value_189 = _Cell(value_188)
                                _stmt_stack[-1].append(value_189)
                                value_190 = unit_73e301235121.fn_t2p_rt_core_ts_jsIn_394998____501b123f07(state, value_186, value_189)
                                value_191 = value_190
                                value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_191,))
                                _stmt_stack[-1].append(value_192)
                                value_181 = value_192
                            else:
                                value_193 = local_t2p_l2135_a8c0a85d66_176
                                value_181 = value_193
                            value_194 = _roots.keep(value_181)
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_195)
                        if value_196:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_197 = local_t2p_l2111_6ade49251f_1.get()
                                        local_t2p_l2136_a5b7911545_197 = value_197
                                        _roots.scopes[-1].append(local_t2p_l2136_a5b7911545_197)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_199 = "targetWindow"
                                        value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_199,))
                                        local_t2p_l2137_bb41b57ae8_200 = value_200
                                        _roots.scopes[-1].append(local_t2p_l2137_bb41b57ae8_200)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_202 = local_t2p_l2111_6ade49251f_1.get()
                                            _stmt_stack[-1].append(value_202)
                                            value_203 = _Cell(value_202)
                                            _stmt_stack[-1].append(value_203)
                                            value_204 = _Cell("scrollElement")
                                            _stmt_stack[-1].append(value_204)
                                            value_205 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_203, value_204)
                                            _stmt_stack[-1].append(value_205)
                                            value_206 = _Cell(value_205)
                                            _stmt_stack[-1].append(value_206)
                                            value_207 = _Cell("ownerDocument")
                                            _stmt_stack[-1].append(value_207)
                                            value_208 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_206, value_207)
                                            _stmt_stack[-1].append(value_208)
                                            value_209 = _Cell(value_208)
                                            _stmt_stack[-1].append(value_209)
                                            value_210 = _Cell("defaultView")
                                            _stmt_stack[-1].append(value_210)
                                            value_211 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_209, value_210)
                                            _stmt_stack[-1].append(value_211)
                                            local_t2p_l2138_70ba8f31e4_211 = value_211
                                            _roots.scopes[-1].append(local_t2p_l2138_70ba8f31e4_211)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_213 = local_t2p_l2136_a5b7911545_197
                                            value_214 = _Cell(value_213)
                                            _stmt_stack[-1].append(value_214)
                                            value_215 = local_t2p_l2137_bb41b57ae8_200
                                            value_216 = _Cell(value_215)
                                            _stmt_stack[-1].append(value_216)
                                            value_217 = local_t2p_l2138_70ba8f31e4_211
                                            value_218 = _Cell(value_217)
                                            _stmt_stack[-1].append(value_218)
                                            value_219 = _Cell(True)
                                            _stmt_stack[-1].append(value_219)
                                            value_220 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_214, value_216, value_218, value_219)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_221 = local_t2p_l2138_70ba8f31e4_211
                                        value_222 = value_221
                                    value_223 = _roots.keep(value_222)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                        else:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    try:
                                        value_224 = local_t2p_l2111_6ade49251f_1.get()
                                        local_t2p_l2139_af7692fc3a_224 = value_224
                                        _roots.scopes[-1].append(local_t2p_l2139_af7692fc3a_224)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_226 = "targetWindow"
                                        value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
                                        local_t2p_l2140_a332380b36_227 = value_227
                                        _roots.scopes[-1].append(local_t2p_l2140_a332380b36_227)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_229():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_230 = local_t2p_l2111_6ade49251f_1.get()
                                                                    _stmt_stack[-1].append(value_230)
                                                                    value_231 = _Cell(value_230)
                                                                    _stmt_stack[-1].append(value_231)
                                                                    value_232 = _Cell("scrollElement")
                                                                    _stmt_stack[-1].append(value_232)
                                                                    value_233 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_231, value_232)
                                                                    _stmt_stack[-1].append(value_233)
                                                                    local_t2p_l2141_f343ed8047_233 = value_233
                                                                    _roots.scopes[-1].append(local_t2p_l2141_f343ed8047_233)
                                                                with _roots.heap.statement_context:
                                                                    value_235 = local_t2p_l2117_42f2b061dc_10.get()
                                                                    _stmt_stack[-1].append(value_235)
                                                                    value_236 = _Cell(value_235)
                                                                    _stmt_stack[-1].append(value_236)
                                                                    value_237 = local_t2p_l2141_f343ed8047_233
                                                                    value_238 = _Cell(value_237)
                                                                    _stmt_stack[-1].append(value_238)
                                                                    value_239 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_236, value_238)
                                                                value_240 = local_t2p_l2141_f343ed8047_233
                                                                value_241 = value_240
                                                            value_242 = _roots.keep(value_241)
                                                        value_243 = _Cell(value_242)
                                                        _stmt_stack[-1].append(value_243)
                                                        value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                        _stmt_stack[-1].append(value_244)
                                                        value_245 = _Cell(value_244)
                                                        _stmt_stack[-1].append(value_245)
                                                        value_246 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_243, value_245)
                                                        value_247 = value_246
                                                        value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_247,))
                                                        _stmt_stack[-1].append(value_248)
                                                        value_249 = _Cell(value_248)
                                                        _stmt_stack[-1].append(value_249)
                                                        value_250 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_249)
                                                        if value_250:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_252 = 0.0
                                                                    value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_252,))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_254)
                                                                value_255 = value_254
                                                            value_251 = value_255
                                                        else:
                                                            value_256 = local_t2p_l2117_42f2b061dc_10.get()
                                                            _stmt_stack[-1].append(value_256)
                                                            value_257 = _Cell(value_256)
                                                            _stmt_stack[-1].append(value_257)
                                                            value_258 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_257)
                                                            _stmt_stack[-1].append(value_258)
                                                            value_259 = _Cell(value_258)
                                                            _stmt_stack[-1].append(value_259)
                                                            value_260 = _Cell("window")
                                                            _stmt_stack[-1].append(value_260)
                                                            value_261 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_259, value_260)
                                                            _stmt_stack[-1].append(value_261)
                                                            value_251 = value_261
                                                        local_t2p_l2142_9ddc4df635_261 = value_251
                                                        _roots.scopes[-1].append(local_t2p_l2142_9ddc4df635_261)
                                                    value_263 = local_t2p_l2142_9ddc4df635_261
                                                    value_264 = value_263.tag
                                                    value_265 = value_264 == 0
                                                    value_266 = value_265
                                                    if not value_265:
                                                        value_267 = local_t2p_l2142_9ddc4df635_261
                                                        value_268 = value_267.tag
                                                        value_269 = value_268 == 1
                                                        value_266 = value_269
                                                    if value_266:
                                                        value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                        _stmt_stack[-1].append(value_271)
                                                        value_270 = value_271
                                                    else:
                                                        value_272 = local_t2p_l2142_9ddc4df635_261
                                                        value_270 = value_272
                                                    value_273 = _roots.keep(value_270)
                                                return value_273
                                            value_274 = _roots.keep(value_229())
                                            local_t2p_l2143_af3c324277_274 = value_274
                                            _roots.scopes[-1].append(local_t2p_l2143_af3c324277_274)
                                        _stmt_stack.append([])
                                        try:
                                            value_276 = local_t2p_l2139_af7692fc3a_224
                                            value_277 = _Cell(value_276)
                                            _stmt_stack[-1].append(value_277)
                                            value_278 = local_t2p_l2140_a332380b36_227
                                            value_279 = _Cell(value_278)
                                            _stmt_stack[-1].append(value_279)
                                            value_280 = local_t2p_l2143_af3c324277_274
                                            value_281 = _Cell(value_280)
                                            _stmt_stack[-1].append(value_281)
                                            value_282 = _Cell(True)
                                            _stmt_stack[-1].append(value_282)
                                            value_283 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_277, value_279, value_281, value_282)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_284 = local_t2p_l2143_af3c324277_274
                                        value_285 = value_284
                                    value_286 = _roots.keep(value_285)
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_287 = local_t2p_l2111_6ade49251f_1.get()
                                _stmt_stack[-1].append(value_287)
                                value_288 = _Cell(value_287)
                                _stmt_stack[-1].append(value_288)
                                value_289 = _Cell("elementsCache")
                                _stmt_stack[-1].append(value_289)
                                value_290 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_288, value_289)
                                _stmt_stack[-1].append(value_290)
                                local_t2p_l2144_a848b50348_290 = value_290
                                _roots.scopes[-1].append(local_t2p_l2144_a848b50348_290)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_292 = local_t2p_l2144_a848b50348_290
                                value_293 = _Cell(value_292)
                                _stmt_stack[-1].append(value_293)
                                value_294 = "forEach"
                                value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_294,))
                                _stmt_stack[-1].append(value_295)
                                value_296 = _Cell(value_295)
                                _stmt_stack[-1].append(value_296)
                                value_297 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_293, value_296)
                                _stmt_stack[-1].append(value_297)
                                local_t2p_l2145_586903718d_297 = value_297
                                _roots.scopes[-1].append(local_t2p_l2145_586903718d_297)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_299 = local_t2p_l2144_a848b50348_290
                                value_300 = _Cell(value_299)
                                _stmt_stack[-1].append(value_300)
                                value_301 = local_t2p_l2145_586903718d_297
                                value_302 = _Cell(value_301)
                                _stmt_stack[-1].append(value_302)
                                value_303 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_300, value_302)
                                _stmt_stack[-1].append(value_303)
                                local_t2p_l2146_336636d9f4_303 = value_303
                                _roots.scopes[-1].append(local_t2p_l2146_336636d9f4_303)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_305 = local_t2p_l2146_336636d9f4_303
                            value_306 = _Cell(value_305)
                            _stmt_stack[-1].append(value_306)
                            value_307 = local_t2p_l2144_a848b50348_290
                            value_308 = _Cell(value_307)
                            _stmt_stack[-1].append(value_308)
                            value_309 = local_t2p_l2145_586903718d_297
                            value_310 = _Cell(value_309)
                            _stmt_stack[-1].append(value_310)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_311 = _Cell("")
                                    _stmt_stack[-1].append(value_311)
                                    value_312 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_312)
                                    value_313 = _Cell("cached=>{this.observer.observe(cached)}")
                                    _stmt_stack[-1].append(value_313)
                                    value_314 = _Cell(False)
                                    _stmt_stack[-1].append(value_314)
                                    value_315 = _Cell(True)
                                    _stmt_stack[-1].append(value_315)
                                    value_316 = local_t2p_l2110_cc7109ba0f_0.get()
                                    _stmt_stack[-1].append(value_316)
                                    value_317 = _Cell(value_316)
                                    _stmt_stack[-1].append(value_317)
                                    value_318 = local_t2p_l2111_6ade49251f_1.get()
                                    _stmt_stack[-1].append(value_318)
                                    value_319 = _Cell(value_318)
                                    _stmt_stack[-1].append(value_319)
                                    def value_320(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_11705___9f53b7b3e2(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_321 = capture0.get()
                                            value_322 = _Cell(value_321)
                                            value_323 = capture1.get()
                                            value_324 = _storage._copy_e18b50ad06c684(value_323, True)
                                            value_325 = _Cell(value_324)
                                            return value_320(value_322, value_325)
                                        return _Function(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_11705___9f53b7b3e2, invoke, clone, state._function_code(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_11705___9f53b7b3e2), (state, capture0, capture1,))
                                    value_326 = _roots.keep(value_320(value_317, value_319))
                                    value_327 = _Cell(value_326)
                                    _stmt_stack[-1].append(value_327)
                                    value_328 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_311, value_312, value_313, value_314, value_315, value_327)
                                    _stmt_stack[-1].append(value_328)
                                    value_329 = _Cell(value_328)
                                    _stmt_stack[-1].append(value_329)
                                    value_330 = _roots.keep(_Vector([value_329], 1))
                                    local_t2p_l2147_f4b405b5bc_330 = _roots.bind(_Cell(value_330))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_332 = _roots.keep(local_t2p_l2147_f4b405b5bc_330)
                                value_333 = value_332
                            value_334 = _Cell(value_333)
                            _stmt_stack[-1].append(value_334)
                            value_335 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_306, value_308, value_310, value_334)
                            _stmt_stack[-1].append(value_335)
                            value_336 = value_335
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_337 = local_t2p_l2111_6ade49251f_1.get()
                                _stmt_stack[-1].append(value_337)
                                value_338 = _Cell(value_337)
                                _stmt_stack[-1].append(value_338)
                                value_339 = _Cell("unsubs")
                                _stmt_stack[-1].append(value_339)
                                value_340 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_338, value_339)
                                _stmt_stack[-1].append(value_340)
                                local_t2p_l2148_b0c31e9121_340 = value_340
                                _roots.scopes[-1].append(local_t2p_l2148_b0c31e9121_340)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_342 = local_t2p_l2148_b0c31e9121_340
                                value_343 = _Cell(value_342)
                                _stmt_stack[-1].append(value_343)
                                value_344 = "push"
                                value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_344,))
                                _stmt_stack[-1].append(value_345)
                                value_346 = _Cell(value_345)
                                _stmt_stack[-1].append(value_346)
                                value_347 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_343, value_346)
                                _stmt_stack[-1].append(value_347)
                                local_t2p_l2149_7e8e6a5ec7_347 = value_347
                                _roots.scopes[-1].append(local_t2p_l2149_7e8e6a5ec7_347)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_349 = local_t2p_l2148_b0c31e9121_340
                                value_350 = _Cell(value_349)
                                _stmt_stack[-1].append(value_350)
                                value_351 = local_t2p_l2149_7e8e6a5ec7_347
                                value_352 = _Cell(value_351)
                                _stmt_stack[-1].append(value_352)
                                value_353 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_350, value_352)
                                _stmt_stack[-1].append(value_353)
                                local_t2p_l2150_67249b4711_353 = value_353
                                _roots.scopes[-1].append(local_t2p_l2150_67249b4711_353)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_355 = local_t2p_l2150_67249b4711_353
                            value_356 = _Cell(value_355)
                            _stmt_stack[-1].append(value_356)
                            value_357 = local_t2p_l2148_b0c31e9121_340
                            value_358 = _Cell(value_357)
                            _stmt_stack[-1].append(value_358)
                            value_359 = local_t2p_l2149_7e8e6a5ec7_347
                            value_360 = _Cell(value_359)
                            _stmt_stack[-1].append(value_360)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_361 = local_t2p_l2111_6ade49251f_1.get()
                                            _stmt_stack[-1].append(value_361)
                                            value_362 = _Cell(value_361)
                                            _stmt_stack[-1].append(value_362)
                                            value_363 = _Cell("options")
                                            _stmt_stack[-1].append(value_363)
                                            value_364 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_362, value_363)
                                            _stmt_stack[-1].append(value_364)
                                            local_t2p_l2151_c22b369a8e_364 = value_364
                                            _roots.scopes[-1].append(local_t2p_l2151_c22b369a8e_364)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_366 = local_t2p_l2151_c22b369a8e_364
                                            value_367 = _Cell(value_366)
                                            _stmt_stack[-1].append(value_367)
                                            value_368 = "observeElementRect"
                                            value_369 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_368,))
                                            _stmt_stack[-1].append(value_369)
                                            value_370 = _Cell(value_369)
                                            _stmt_stack[-1].append(value_370)
                                            value_371 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_367, value_370)
                                            _stmt_stack[-1].append(value_371)
                                            local_t2p_l2152_c7ee8a98fe_371 = value_371
                                            _roots.scopes[-1].append(local_t2p_l2152_c7ee8a98fe_371)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_373 = local_t2p_l2151_c22b369a8e_364
                                            value_374 = _Cell(value_373)
                                            _stmt_stack[-1].append(value_374)
                                            value_375 = local_t2p_l2152_c7ee8a98fe_371
                                            value_376 = _Cell(value_375)
                                            _stmt_stack[-1].append(value_376)
                                            value_377 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_374, value_376)
                                            _stmt_stack[-1].append(value_377)
                                            local_t2p_l2153_4c8d611b52_377 = value_377
                                            _roots.scopes[-1].append(local_t2p_l2153_4c8d611b52_377)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_379 = local_t2p_l2153_4c8d611b52_377
                                        value_380 = _Cell(value_379)
                                        _stmt_stack[-1].append(value_380)
                                        value_381 = local_t2p_l2151_c22b369a8e_364
                                        value_382 = _Cell(value_381)
                                        _stmt_stack[-1].append(value_382)
                                        value_383 = local_t2p_l2152_c7ee8a98fe_371
                                        value_384 = _Cell(value_383)
                                        _stmt_stack[-1].append(value_384)
                                        def value_385():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_386 = local_t2p_l2111_6ade49251f_1.get()
                                                    _stmt_stack[-1].append(value_386)
                                                    value_387 = _Cell(value_386)
                                                    _stmt_stack[-1].append(value_387)
                                                    value_388 = _Cell("")
                                                    _stmt_stack[-1].append(value_388)
                                                    value_389 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_389)
                                                    value_390 = _Cell("rect=>{this.scrollRect=rect;this.maybeNotify()}")
                                                    _stmt_stack[-1].append(value_390)
                                                    value_391 = _Cell(False)
                                                    _stmt_stack[-1].append(value_391)
                                                    value_392 = _Cell(True)
                                                    _stmt_stack[-1].append(value_392)
                                                    value_393 = local_t2p_l2110_cc7109ba0f_0.get()
                                                    _stmt_stack[-1].append(value_393)
                                                    value_394 = _Cell(value_393)
                                                    _stmt_stack[-1].append(value_394)
                                                    value_395 = local_t2p_l2111_6ade49251f_1.get()
                                                    _stmt_stack[-1].append(value_395)
                                                    value_396 = _Cell(value_395)
                                                    _stmt_stack[-1].append(value_396)
                                                    def value_397(capture0, capture1):
                                                        def invoke(argument2, argument3, argument4, argument5):
                                                            return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_11800___c5fbaa6f49(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                        def clone():
                                                            value_398 = capture0.get()
                                                            value_399 = _Cell(value_398)
                                                            value_400 = capture1.get()
                                                            value_401 = _storage._copy_e18b50ad06c684(value_400, True)
                                                            value_402 = _Cell(value_401)
                                                            return value_397(value_399, value_402)
                                                        return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_11800___c5fbaa6f49, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_11800___c5fbaa6f49), (state, capture0, capture1,))
                                                    value_403 = _roots.keep(value_397(value_394, value_396))
                                                    value_404 = _Cell(value_403)
                                                    _stmt_stack[-1].append(value_404)
                                                    value_405 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_388, value_389, value_390, value_391, value_392, value_404)
                                                    _stmt_stack[-1].append(value_405)
                                                    value_406 = _Cell(value_405)
                                                    _stmt_stack[-1].append(value_406)
                                                    value_407 = _roots.keep(_Vector([value_387, value_406], 2))
                                                    local_t2p_l2154_e34bf3a406_407 = _roots.bind(_Cell(value_407))
                                                value_409 = _roots.keep(local_t2p_l2154_e34bf3a406_407)
                                                value_410 = value_409
                                            return value_410
                                        value_411 = _roots.keep(value_385())
                                        value_412 = _Cell(value_411)
                                        _stmt_stack[-1].append(value_412)
                                        value_413 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_380, value_382, value_384, value_412)
                                        _stmt_stack[-1].append(value_413)
                                        value_414 = value_413
                                    value_415 = _Cell(value_414)
                                    _stmt_stack[-1].append(value_415)
                                    value_416 = _roots.keep(_Vector([value_415], 1))
                                    local_t2p_l2155_4d58ccb075_416 = _roots.bind(_Cell(value_416))
                                value_418 = _roots.keep(local_t2p_l2155_4d58ccb075_416)
                                value_419 = value_418
                            value_420 = _Cell(value_419)
                            _stmt_stack[-1].append(value_420)
                            value_421 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_356, value_358, value_360, value_420)
                            _stmt_stack[-1].append(value_421)
                            value_422 = value_421
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_423 = local_t2p_l2111_6ade49251f_1.get()
                                _stmt_stack[-1].append(value_423)
                                value_424 = _Cell(value_423)
                                _stmt_stack[-1].append(value_424)
                                value_425 = _Cell("unsubs")
                                _stmt_stack[-1].append(value_425)
                                value_426 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_424, value_425)
                                _stmt_stack[-1].append(value_426)
                                local_t2p_l2156_3417de69d5_426 = value_426
                                _roots.scopes[-1].append(local_t2p_l2156_3417de69d5_426)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_428 = local_t2p_l2156_3417de69d5_426
                                value_429 = _Cell(value_428)
                                _stmt_stack[-1].append(value_429)
                                value_430 = "push"
                                value_431 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_430,))
                                _stmt_stack[-1].append(value_431)
                                value_432 = _Cell(value_431)
                                _stmt_stack[-1].append(value_432)
                                value_433 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_429, value_432)
                                _stmt_stack[-1].append(value_433)
                                local_t2p_l2157_93a8b1c3f5_433 = value_433
                                _roots.scopes[-1].append(local_t2p_l2157_93a8b1c3f5_433)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_435 = local_t2p_l2156_3417de69d5_426
                                value_436 = _Cell(value_435)
                                _stmt_stack[-1].append(value_436)
                                value_437 = local_t2p_l2157_93a8b1c3f5_433
                                value_438 = _Cell(value_437)
                                _stmt_stack[-1].append(value_438)
                                value_439 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_436, value_438)
                                _stmt_stack[-1].append(value_439)
                                local_t2p_l2158_8e8c6bef3e_439 = value_439
                                _roots.scopes[-1].append(local_t2p_l2158_8e8c6bef3e_439)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_441 = local_t2p_l2158_8e8c6bef3e_439
                            value_442 = _Cell(value_441)
                            _stmt_stack[-1].append(value_442)
                            value_443 = local_t2p_l2156_3417de69d5_426
                            value_444 = _Cell(value_443)
                            _stmt_stack[-1].append(value_444)
                            value_445 = local_t2p_l2157_93a8b1c3f5_433
                            value_446 = _Cell(value_445)
                            _stmt_stack[-1].append(value_446)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_447 = local_t2p_l2111_6ade49251f_1.get()
                                            _stmt_stack[-1].append(value_447)
                                            value_448 = _Cell(value_447)
                                            _stmt_stack[-1].append(value_448)
                                            value_449 = _Cell("options")
                                            _stmt_stack[-1].append(value_449)
                                            value_450 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_448, value_449)
                                            _stmt_stack[-1].append(value_450)
                                            local_t2p_l2159_dafe2c5c42_450 = value_450
                                            _roots.scopes[-1].append(local_t2p_l2159_dafe2c5c42_450)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_452 = local_t2p_l2159_dafe2c5c42_450
                                            value_453 = _Cell(value_452)
                                            _stmt_stack[-1].append(value_453)
                                            value_454 = "observeElementOffset"
                                            value_455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_454,))
                                            _stmt_stack[-1].append(value_455)
                                            value_456 = _Cell(value_455)
                                            _stmt_stack[-1].append(value_456)
                                            value_457 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_453, value_456)
                                            _stmt_stack[-1].append(value_457)
                                            local_t2p_l2160_492c193f66_457 = value_457
                                            _roots.scopes[-1].append(local_t2p_l2160_492c193f66_457)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_459 = local_t2p_l2159_dafe2c5c42_450
                                            value_460 = _Cell(value_459)
                                            _stmt_stack[-1].append(value_460)
                                            value_461 = local_t2p_l2160_492c193f66_457
                                            value_462 = _Cell(value_461)
                                            _stmt_stack[-1].append(value_462)
                                            value_463 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_460, value_462)
                                            _stmt_stack[-1].append(value_463)
                                            local_t2p_l2161_f4c16a19cc_463 = value_463
                                            _roots.scopes[-1].append(local_t2p_l2161_f4c16a19cc_463)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_465 = local_t2p_l2161_f4c16a19cc_463
                                        value_466 = _Cell(value_465)
                                        _stmt_stack[-1].append(value_466)
                                        value_467 = local_t2p_l2159_dafe2c5c42_450
                                        value_468 = _Cell(value_467)
                                        _stmt_stack[-1].append(value_468)
                                        value_469 = local_t2p_l2160_492c193f66_457
                                        value_470 = _Cell(value_469)
                                        _stmt_stack[-1].append(value_470)
                                        def value_471():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_472 = local_t2p_l2111_6ade49251f_1.get()
                                                    _stmt_stack[-1].append(value_472)
                                                    value_473 = _Cell(value_472)
                                                    _stmt_stack[-1].append(value_473)
                                                    value_474 = _Cell("")
                                                    _stmt_stack[-1].append(value_474)
                                                    value_475 = _Cell(2.0)
                                                    _stmt_stack[-1].append(value_475)
                                                    value_476 = _Cell("(offset,isScrolling)=>{if(isScrolling&&this._intendedScrollOffset===null&&offset===this.scrollOffset)return;if(this._intendedScrollOffset!==null&&Math.abs(offset-this._intendedScrollOffset)<1.5)offset=this._intendedScrollOffset;this._intendedScrollOffset=null;this.scrollAdjustments=0;const prevOffset=this.getScrollOffset();this.scrollDirection=isScrolling?prevOffset===offset?this.scrollDirection:prevOffset<offset?`forward`:`backward`:null;this.scrollOffset=offset;this.isScrolling=isScrolling;this._flushIosDeferredIfReady();if(this.scrollState)this.scheduleScrollReconcile();this.maybeNotify()}")
                                                    _stmt_stack[-1].append(value_476)
                                                    value_477 = _Cell(False)
                                                    _stmt_stack[-1].append(value_477)
                                                    value_478 = _Cell(True)
                                                    _stmt_stack[-1].append(value_478)
                                                    value_479 = local_t2p_l2110_cc7109ba0f_0.get()
                                                    _stmt_stack[-1].append(value_479)
                                                    value_480 = _Cell(value_479)
                                                    _stmt_stack[-1].append(value_480)
                                                    value_481 = local_t2p_l2111_6ade49251f_1.get()
                                                    _stmt_stack[-1].append(value_481)
                                                    value_482 = _Cell(value_481)
                                                    _stmt_stack[-1].append(value_482)
                                                    def value_483(capture0, capture1):
                                                        def invoke(argument2, argument3, argument4, argument5):
                                                            return unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_11906___6ce3c44bc2(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                        def clone():
                                                            value_484 = capture0.get()
                                                            value_485 = _Cell(value_484)
                                                            value_486 = capture1.get()
                                                            value_487 = _storage._copy_e18b50ad06c684(value_486, True)
                                                            value_488 = _Cell(value_487)
                                                            return value_483(value_485, value_488)
                                                        return _Function(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_11906___6ce3c44bc2, invoke, clone, state._function_code(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_11906___6ce3c44bc2), (state, capture0, capture1,))
                                                    value_489 = _roots.keep(value_483(value_480, value_482))
                                                    value_490 = _Cell(value_489)
                                                    _stmt_stack[-1].append(value_490)
                                                    value_491 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_474, value_475, value_476, value_477, value_478, value_490)
                                                    _stmt_stack[-1].append(value_491)
                                                    value_492 = _Cell(value_491)
                                                    _stmt_stack[-1].append(value_492)
                                                    value_493 = _roots.keep(_Vector([value_473, value_492], 2))
                                                    local_t2p_l2162_9f7c4d84a0_493 = _roots.bind(_Cell(value_493))
                                                value_495 = _roots.keep(local_t2p_l2162_9f7c4d84a0_493)
                                                value_496 = value_495
                                            return value_496
                                        value_497 = _roots.keep(value_471())
                                        value_498 = _Cell(value_497)
                                        _stmt_stack[-1].append(value_498)
                                        value_499 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_466, value_468, value_470, value_498)
                                        _stmt_stack[-1].append(value_499)
                                        value_500 = value_499
                                    value_501 = _Cell(value_500)
                                    _stmt_stack[-1].append(value_501)
                                    value_502 = _roots.keep(_Vector([value_501], 1))
                                    local_t2p_l2163_6d3055cabd_502 = _roots.bind(_Cell(value_502))
                                value_504 = _roots.keep(local_t2p_l2163_6d3055cabd_502)
                                value_505 = value_504
                            value_506 = _Cell(value_505)
                            _stmt_stack[-1].append(value_506)
                            value_507 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_442, value_444, value_446, value_506)
                            _stmt_stack[-1].append(value_507)
                            value_508 = value_507
                    with _roots.heap.statement_context:
                        value_509 = local_t2p_l2111_6ade49251f_1.get()
                        _stmt_stack[-1].append(value_509)
                        value_510 = _Cell(value_509)
                        _stmt_stack[-1].append(value_510)
                        value_511 = _Cell("scrollElement")
                        _stmt_stack[-1].append(value_511)
                        value_512 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_510, value_511)
                        _stmt_stack[-1].append(value_512)
                        value_513 = _Cell(value_512)
                        _stmt_stack[-1].append(value_513)
                        value_514 = "addEventListener"
                        value_515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_514,))
                        _stmt_stack[-1].append(value_515)
                        value_516 = _Cell(value_515)
                        _stmt_stack[-1].append(value_516)
                        value_517 = unit_73e301235121.fn_t2p_rt_core_ts_jsIn_394998____501b123f07(state, value_513, value_516)
                        value_518 = value_517
                        value_519 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_518,))
                        _stmt_stack[-1].append(value_519)
                        value_520 = _Cell(value_519)
                        _stmt_stack[-1].append(value_520)
                        value_521 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_520)
                        if value_521:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_522 = _Cell("scrollEl")
                                    _stmt_stack[-1].append(value_522)
                                    value_523 = _Cell(False)
                                    _stmt_stack[-1].append(value_523)
                                    value_524 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_522, value_523)
                                    _stmt_stack[-1].append(value_524)
                                    local_t2p_l2164_d42d538b08_524 = _roots.bind(_Cell(value_524))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_526 = _Cell("onTouchStart")
                                    _stmt_stack[-1].append(value_526)
                                    value_527 = _Cell(False)
                                    _stmt_stack[-1].append(value_527)
                                    value_528 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_526, value_527)
                                    _stmt_stack[-1].append(value_528)
                                    local_t2p_l2165_2db45e4e8b_528 = _roots.bind(_Cell(value_528))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_530 = _Cell("onTouchEnd")
                                    _stmt_stack[-1].append(value_530)
                                    value_531 = _Cell(False)
                                    _stmt_stack[-1].append(value_531)
                                    value_532 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_530, value_531)
                                    _stmt_stack[-1].append(value_532)
                                    local_t2p_l2166_d0676de4a1_532 = _roots.bind(_Cell(value_532))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_534 = local_t2p_l2164_d42d538b08_524.get()
                                    _stmt_stack[-1].append(value_534)
                                    value_535 = _Cell(value_534)
                                    _stmt_stack[-1].append(value_535)
                                    value_536 = local_t2p_l2111_6ade49251f_1.get()
                                    _stmt_stack[-1].append(value_536)
                                    value_537 = _Cell(value_536)
                                    _stmt_stack[-1].append(value_537)
                                    value_538 = _Cell("scrollElement")
                                    _stmt_stack[-1].append(value_538)
                                    value_539 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_537, value_538)
                                    _stmt_stack[-1].append(value_539)
                                    value_540 = _Cell(value_539)
                                    _stmt_stack[-1].append(value_540)
                                    value_541 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_535, value_540)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_542 = local_t2p_l2165_2db45e4e8b_528.get()
                                    _stmt_stack[-1].append(value_542)
                                    value_543 = _Cell(value_542)
                                    _stmt_stack[-1].append(value_543)
                                    value_544 = _Cell("onTouchStart")
                                    _stmt_stack[-1].append(value_544)
                                    value_545 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_545)
                                    value_546 = _Cell("()=>{this._iosTouching=true;this._iosJustTouchEnded=false;if(this._iosTouchEndTimerId!==null&&this.targetWindow!=null){this.targetWindow.clearTimeout(this._iosTouchEndTimerId);this._iosTouchEndTimerId=null}}")
                                    _stmt_stack[-1].append(value_546)
                                    value_547 = _Cell(False)
                                    _stmt_stack[-1].append(value_547)
                                    value_548 = _Cell(True)
                                    _stmt_stack[-1].append(value_548)
                                    value_549 = local_t2p_l2110_cc7109ba0f_0.get()
                                    _stmt_stack[-1].append(value_549)
                                    value_550 = _Cell(value_549)
                                    _stmt_stack[-1].append(value_550)
                                    value_551 = local_t2p_l2111_6ade49251f_1.get()
                                    _stmt_stack[-1].append(value_551)
                                    value_552 = _Cell(value_551)
                                    _stmt_stack[-1].append(value_552)
                                    def value_553(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return fn_chunk_react_virtual_mjs_t2p_call_12605___c4dbe6a418(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_554 = capture0.get()
                                            value_555 = _Cell(value_554)
                                            value_556 = capture1.get()
                                            value_557 = _storage._copy_e18b50ad06c684(value_556, True)
                                            value_558 = _Cell(value_557)
                                            return value_553(value_555, value_558)
                                        return _Function(fn_chunk_react_virtual_mjs_t2p_call_12605___c4dbe6a418, invoke, clone, state._function_code(fn_chunk_react_virtual_mjs_t2p_call_12605___c4dbe6a418), (state, capture0, capture1,))
                                    value_559 = _roots.keep(value_553(value_550, value_552))
                                    value_560 = _Cell(value_559)
                                    _stmt_stack[-1].append(value_560)
                                    value_561 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_544, value_545, value_546, value_547, value_548, value_560)
                                    _stmt_stack[-1].append(value_561)
                                    value_562 = _Cell(value_561)
                                    _stmt_stack[-1].append(value_562)
                                    value_563 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_543, value_562)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_564 = local_t2p_l2166_d0676de4a1_532.get()
                                    _stmt_stack[-1].append(value_564)
                                    value_565 = _Cell(value_564)
                                    _stmt_stack[-1].append(value_565)
                                    value_566 = _Cell("onTouchEnd")
                                    _stmt_stack[-1].append(value_566)
                                    value_567 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_567)
                                    value_568 = _Cell("()=>{this._iosTouching=false;if(!isIOSWebKit()||this.targetWindow==null)return;this._iosJustTouchEnded=true;this._iosTouchEndTimerId=this.targetWindow.setTimeout(()=>{this._iosJustTouchEnded=false;this._iosTouchEndTimerId=null;this._flushIosDeferredIfReady()},150)}")
                                    _stmt_stack[-1].append(value_568)
                                    value_569 = _Cell(False)
                                    _stmt_stack[-1].append(value_569)
                                    value_570 = _Cell(True)
                                    _stmt_stack[-1].append(value_570)
                                    value_571 = local_t2p_l2110_cc7109ba0f_0.get()
                                    _stmt_stack[-1].append(value_571)
                                    value_572 = _Cell(value_571)
                                    _stmt_stack[-1].append(value_572)
                                    value_573 = local_t2p_l2111_6ade49251f_1.get()
                                    _stmt_stack[-1].append(value_573)
                                    value_574 = _Cell(value_573)
                                    _stmt_stack[-1].append(value_574)
                                    value_575 = local_t2p_l2112_efb6af0976_2.get()
                                    _stmt_stack[-1].append(value_575)
                                    value_576 = _Cell(value_575)
                                    _stmt_stack[-1].append(value_576)
                                    def value_577(capture0, capture1, capture2):
                                        def invoke(argument3, argument4, argument5, argument6):
                                            return unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_12830___56aa17f215(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                        def clone():
                                            value_578 = capture0.get()
                                            value_579 = _Cell(value_578)
                                            value_580 = capture1.get()
                                            value_581 = _storage._copy_e18b50ad06c684(value_580, True)
                                            value_582 = _Cell(value_581)
                                            value_583 = capture2.get()
                                            value_584 = _Cell(value_583)
                                            return value_577(value_579, value_582, value_584)
                                        return _Function(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_12830___56aa17f215, invoke, clone, state._function_code(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_12830___56aa17f215), (state, capture0, capture1, capture2,))
                                    value_585 = _roots.keep(value_577(value_572, value_574, value_576))
                                    value_586 = _Cell(value_585)
                                    _stmt_stack[-1].append(value_586)
                                    value_587 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_566, value_567, value_568, value_569, value_570, value_586)
                                    _stmt_stack[-1].append(value_587)
                                    value_588 = _Cell(value_587)
                                    _stmt_stack[-1].append(value_588)
                                    value_589 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_565, value_588)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_590 = local_t2p_l2164_d42d538b08_524.get()
                                            _stmt_stack[-1].append(value_590)
                                            value_591 = _Cell(value_590)
                                            _stmt_stack[-1].append(value_591)
                                            value_592 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_591)
                                            _stmt_stack[-1].append(value_592)
                                            local_t2p_l2167_87c3888e67_592 = value_592
                                            _roots.scopes[-1].append(local_t2p_l2167_87c3888e67_592)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_594 = local_t2p_l2167_87c3888e67_592
                                            value_595 = _Cell(value_594)
                                            _stmt_stack[-1].append(value_595)
                                            value_596 = "addEventListener"
                                            value_597 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_596,))
                                            _stmt_stack[-1].append(value_597)
                                            value_598 = _Cell(value_597)
                                            _stmt_stack[-1].append(value_598)
                                            value_599 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_595, value_598)
                                            _stmt_stack[-1].append(value_599)
                                            local_t2p_l2168_ed4a0afd03_599 = value_599
                                            _roots.scopes[-1].append(local_t2p_l2168_ed4a0afd03_599)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_601 = local_t2p_l2167_87c3888e67_592
                                            value_602 = _Cell(value_601)
                                            _stmt_stack[-1].append(value_602)
                                            value_603 = local_t2p_l2168_ed4a0afd03_599
                                            value_604 = _Cell(value_603)
                                            _stmt_stack[-1].append(value_604)
                                            value_605 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_602, value_604)
                                            _stmt_stack[-1].append(value_605)
                                            local_t2p_l2169_c902aa9eac_605 = value_605
                                            _roots.scopes[-1].append(local_t2p_l2169_c902aa9eac_605)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_607 = local_t2p_l2169_c902aa9eac_605
                                        value_608 = _Cell(value_607)
                                        _stmt_stack[-1].append(value_608)
                                        value_609 = local_t2p_l2167_87c3888e67_592
                                        value_610 = _Cell(value_609)
                                        _stmt_stack[-1].append(value_610)
                                        value_611 = local_t2p_l2168_ed4a0afd03_599
                                        value_612 = _Cell(value_611)
                                        _stmt_stack[-1].append(value_612)
                                        def value_613():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_614 = "touchstart"
                                                    value_615 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_614,))
                                                    _stmt_stack[-1].append(value_615)
                                                    value_616 = _Cell(value_615)
                                                    _stmt_stack[-1].append(value_616)
                                                    value_617 = local_t2p_l2165_2db45e4e8b_528.get()
                                                    _stmt_stack[-1].append(value_617)
                                                    value_618 = _Cell(value_617)
                                                    _stmt_stack[-1].append(value_618)
                                                    value_619 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_618)
                                                    _stmt_stack[-1].append(value_619)
                                                    value_620 = _Cell(value_619)
                                                    _stmt_stack[-1].append(value_620)
                                                    value_621 = local_t2p_l2113_72e716c4eb_3.get()
                                                    _stmt_stack[-1].append(value_621)
                                                    value_622 = _Cell(value_621)
                                                    _stmt_stack[-1].append(value_622)
                                                    value_623 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_622)
                                                    _stmt_stack[-1].append(value_623)
                                                    value_624 = _Cell(value_623)
                                                    _stmt_stack[-1].append(value_624)
                                                    value_625 = _roots.keep(_Vector([value_616, value_620, value_624], 3))
                                                    local_t2p_l2170_7df8a7419c_625 = _roots.bind(_Cell(value_625))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_627 = _roots.keep(local_t2p_l2170_7df8a7419c_625)
                                                value_628 = value_627
                                            return value_628
                                        value_629 = _roots.keep(value_613())
                                        value_630 = _Cell(value_629)
                                        _stmt_stack[-1].append(value_630)
                                        value_631 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_608, value_610, value_612, value_630)
                                        _stmt_stack[-1].append(value_631)
                                        value_632 = value_631
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_633 = local_t2p_l2164_d42d538b08_524.get()
                                            _stmt_stack[-1].append(value_633)
                                            value_634 = _Cell(value_633)
                                            _stmt_stack[-1].append(value_634)
                                            value_635 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_634)
                                            _stmt_stack[-1].append(value_635)
                                            local_t2p_l2171_ce8cce2c40_635 = value_635
                                            _roots.scopes[-1].append(local_t2p_l2171_ce8cce2c40_635)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_637 = local_t2p_l2171_ce8cce2c40_635
                                            value_638 = _Cell(value_637)
                                            _stmt_stack[-1].append(value_638)
                                            value_639 = "addEventListener"
                                            value_640 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_639,))
                                            _stmt_stack[-1].append(value_640)
                                            value_641 = _Cell(value_640)
                                            _stmt_stack[-1].append(value_641)
                                            value_642 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_638, value_641)
                                            _stmt_stack[-1].append(value_642)
                                            local_t2p_l2172_eb77ed1e84_642 = value_642
                                            _roots.scopes[-1].append(local_t2p_l2172_eb77ed1e84_642)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_644 = local_t2p_l2171_ce8cce2c40_635
                                            value_645 = _Cell(value_644)
                                            _stmt_stack[-1].append(value_645)
                                            value_646 = local_t2p_l2172_eb77ed1e84_642
                                            value_647 = _Cell(value_646)
                                            _stmt_stack[-1].append(value_647)
                                            value_648 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_645, value_647)
                                            _stmt_stack[-1].append(value_648)
                                            local_t2p_l2173_c718be7f16_648 = value_648
                                            _roots.scopes[-1].append(local_t2p_l2173_c718be7f16_648)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_650 = local_t2p_l2173_c718be7f16_648
                                        value_651 = _Cell(value_650)
                                        _stmt_stack[-1].append(value_651)
                                        value_652 = local_t2p_l2171_ce8cce2c40_635
                                        value_653 = _Cell(value_652)
                                        _stmt_stack[-1].append(value_653)
                                        value_654 = local_t2p_l2172_eb77ed1e84_642
                                        value_655 = _Cell(value_654)
                                        _stmt_stack[-1].append(value_655)
                                        def value_656():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_657 = "touchend"
                                                    value_658 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_657,))
                                                    _stmt_stack[-1].append(value_658)
                                                    value_659 = _Cell(value_658)
                                                    _stmt_stack[-1].append(value_659)
                                                    value_660 = local_t2p_l2166_d0676de4a1_532.get()
                                                    _stmt_stack[-1].append(value_660)
                                                    value_661 = _Cell(value_660)
                                                    _stmt_stack[-1].append(value_661)
                                                    value_662 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_661)
                                                    _stmt_stack[-1].append(value_662)
                                                    value_663 = _Cell(value_662)
                                                    _stmt_stack[-1].append(value_663)
                                                    value_664 = local_t2p_l2113_72e716c4eb_3.get()
                                                    _stmt_stack[-1].append(value_664)
                                                    value_665 = _Cell(value_664)
                                                    _stmt_stack[-1].append(value_665)
                                                    value_666 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_665)
                                                    _stmt_stack[-1].append(value_666)
                                                    value_667 = _Cell(value_666)
                                                    _stmt_stack[-1].append(value_667)
                                                    value_668 = _roots.keep(_Vector([value_659, value_663, value_667], 3))
                                                    local_t2p_l2174_e12d54565e_668 = _roots.bind(_Cell(value_668))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_670 = _roots.keep(local_t2p_l2174_e12d54565e_668)
                                                value_671 = value_670
                                            return value_671
                                        value_672 = _roots.keep(value_656())
                                        value_673 = _Cell(value_672)
                                        _stmt_stack[-1].append(value_673)
                                        value_674 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_651, value_653, value_655, value_673)
                                        _stmt_stack[-1].append(value_674)
                                        value_675 = value_674
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_676 = local_t2p_l2111_6ade49251f_1.get()
                                            _stmt_stack[-1].append(value_676)
                                            value_677 = _Cell(value_676)
                                            _stmt_stack[-1].append(value_677)
                                            value_678 = _Cell("unsubs")
                                            _stmt_stack[-1].append(value_678)
                                            value_679 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_677, value_678)
                                            _stmt_stack[-1].append(value_679)
                                            local_t2p_l2175_b072bcca05_679 = value_679
                                            _roots.scopes[-1].append(local_t2p_l2175_b072bcca05_679)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_681 = local_t2p_l2175_b072bcca05_679
                                            value_682 = _Cell(value_681)
                                            _stmt_stack[-1].append(value_682)
                                            value_683 = "push"
                                            value_684 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_683,))
                                            _stmt_stack[-1].append(value_684)
                                            value_685 = _Cell(value_684)
                                            _stmt_stack[-1].append(value_685)
                                            value_686 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_682, value_685)
                                            _stmt_stack[-1].append(value_686)
                                            local_t2p_l2176_62e1e9d264_686 = value_686
                                            _roots.scopes[-1].append(local_t2p_l2176_62e1e9d264_686)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_688 = local_t2p_l2175_b072bcca05_679
                                            value_689 = _Cell(value_688)
                                            _stmt_stack[-1].append(value_689)
                                            value_690 = local_t2p_l2176_62e1e9d264_686
                                            value_691 = _Cell(value_690)
                                            _stmt_stack[-1].append(value_691)
                                            value_692 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_689, value_691)
                                            _stmt_stack[-1].append(value_692)
                                            local_t2p_l2177_1529e6bfb8_692 = value_692
                                            _roots.scopes[-1].append(local_t2p_l2177_1529e6bfb8_692)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_694 = local_t2p_l2177_1529e6bfb8_692
                                        value_695 = _Cell(value_694)
                                        _stmt_stack[-1].append(value_695)
                                        value_696 = local_t2p_l2175_b072bcca05_679
                                        value_697 = _Cell(value_696)
                                        _stmt_stack[-1].append(value_697)
                                        value_698 = local_t2p_l2176_62e1e9d264_686
                                        value_699 = _Cell(value_698)
                                        _stmt_stack[-1].append(value_699)
                                        def value_700():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_701 = _Cell("")
                                                    _stmt_stack[-1].append(value_701)
                                                    value_702 = _Cell(0.0)
                                                    _stmt_stack[-1].append(value_702)
                                                    value_703 = _Cell("()=>{scrollEl.removeEventListener(`touchstart`,onTouchStart);scrollEl.removeEventListener(`touchend`,onTouchEnd);if(this._iosTouchEndTimerId!==null&&this.targetWindow!=null){this.targetWindow.clearTimeout(this._iosTouchEndTimerId);this._iosTouchEndTimerId=null}}")
                                                    _stmt_stack[-1].append(value_703)
                                                    value_704 = _Cell(False)
                                                    _stmt_stack[-1].append(value_704)
                                                    value_705 = _Cell(True)
                                                    _stmt_stack[-1].append(value_705)
                                                    value_706 = local_t2p_l2110_cc7109ba0f_0.get()
                                                    _stmt_stack[-1].append(value_706)
                                                    value_707 = _Cell(value_706)
                                                    _stmt_stack[-1].append(value_707)
                                                    value_708 = local_t2p_l2111_6ade49251f_1.get()
                                                    _stmt_stack[-1].append(value_708)
                                                    value_709 = _Cell(value_708)
                                                    _stmt_stack[-1].append(value_709)
                                                    value_710 = local_t2p_l2164_d42d538b08_524.get()
                                                    _stmt_stack[-1].append(value_710)
                                                    value_711 = _Cell(value_710)
                                                    _stmt_stack[-1].append(value_711)
                                                    value_712 = local_t2p_l2165_2db45e4e8b_528.get()
                                                    _stmt_stack[-1].append(value_712)
                                                    value_713 = _Cell(value_712)
                                                    _stmt_stack[-1].append(value_713)
                                                    value_714 = local_t2p_l2166_d0676de4a1_532.get()
                                                    _stmt_stack[-1].append(value_714)
                                                    value_715 = _Cell(value_714)
                                                    _stmt_stack[-1].append(value_715)
                                                    def value_716(capture0, capture1, capture2, capture3, capture4):
                                                        def invoke(argument5, argument6, argument7, argument8):
                                                            return unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_13263___65bbd76ad9(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                                        def clone():
                                                            value_717 = capture0.get()
                                                            value_718 = _Cell(value_717)
                                                            value_719 = capture1.get()
                                                            value_720 = _storage._copy_e18b50ad06c684(value_719, True)
                                                            value_721 = _Cell(value_720)
                                                            value_722 = capture2.get()
                                                            value_723 = _Cell(value_722)
                                                            value_724 = capture3.get()
                                                            value_725 = _Cell(value_724)
                                                            value_726 = capture4.get()
                                                            value_727 = _Cell(value_726)
                                                            return value_716(value_718, value_721, value_723, value_725, value_727)
                                                        return _Function(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_13263___65bbd76ad9, invoke, clone, state._function_code(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_13263___65bbd76ad9), (state, capture0, capture1, capture2, capture3, capture4,))
                                                    value_728 = _roots.keep(value_716(value_707, value_709, value_711, value_713, value_715))
                                                    value_729 = _Cell(value_728)
                                                    _stmt_stack[-1].append(value_729)
                                                    value_730 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_701, value_702, value_703, value_704, value_705, value_729)
                                                    _stmt_stack[-1].append(value_730)
                                                    value_731 = _Cell(value_730)
                                                    _stmt_stack[-1].append(value_731)
                                                    value_732 = _roots.keep(_Vector([value_731], 1))
                                                    local_t2p_l2178_38b58ab1e0_732 = _roots.bind(_Cell(value_732))
                                                value_734 = _roots.keep(local_t2p_l2178_38b58ab1e0_732)
                                                value_735 = value_734
                                            return value_735
                                        value_736 = _roots.keep(value_700())
                                        value_737 = _Cell(value_736)
                                        _stmt_stack[-1].append(value_737)
                                        value_738 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_695, value_697, value_699, value_737)
                                        _stmt_stack[-1].append(value_738)
                                        value_739 = value_738
                        else:
                            pass
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_740 = local_t2p_l2111_6ade49251f_1.get()
                                local_t2p_l2179_f924bfa8a1_740 = value_740
                                _roots.scopes[-1].append(local_t2p_l2179_f924bfa8a1_740)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_742 = local_t2p_l2179_f924bfa8a1_740
                                value_743 = _Cell(value_742)
                                _stmt_stack[-1].append(value_743)
                                value_744 = "_scrollToOffset"
                                value_745 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_744,))
                                _stmt_stack[-1].append(value_745)
                                value_746 = _Cell(value_745)
                                _stmt_stack[-1].append(value_746)
                                value_747 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_743, value_746)
                                _stmt_stack[-1].append(value_747)
                                local_t2p_l2180_de97ee5f90_747 = value_747
                                _roots.scopes[-1].append(local_t2p_l2180_de97ee5f90_747)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_749 = local_t2p_l2179_f924bfa8a1_740
                                value_750 = _Cell(value_749)
                                _stmt_stack[-1].append(value_750)
                                value_751 = local_t2p_l2180_de97ee5f90_747
                                value_752 = _Cell(value_751)
                                _stmt_stack[-1].append(value_752)
                                value_753 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_750, value_752)
                                _stmt_stack[-1].append(value_753)
                                local_t2p_l2181_74553be107_753 = value_753
                                _roots.scopes[-1].append(local_t2p_l2181_74553be107_753)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_755 = local_t2p_l2181_74553be107_753
                            value_756 = _Cell(value_755)
                            _stmt_stack[-1].append(value_756)
                            value_757 = local_t2p_l2179_f924bfa8a1_740
                            value_758 = _Cell(value_757)
                            _stmt_stack[-1].append(value_758)
                            value_759 = local_t2p_l2180_de97ee5f90_747
                            value_760 = _Cell(value_759)
                            _stmt_stack[-1].append(value_760)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_761 = local_t2p_l2111_6ade49251f_1.get()
                                            local_t2p_l2182_0f3b409b9e_761 = value_761
                                            _roots.scopes[-1].append(local_t2p_l2182_0f3b409b9e_761)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_763 = local_t2p_l2182_0f3b409b9e_761
                                            value_764 = _Cell(value_763)
                                            _stmt_stack[-1].append(value_764)
                                            value_765 = "getScrollOffset"
                                            value_766 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_765,))
                                            _stmt_stack[-1].append(value_766)
                                            value_767 = _Cell(value_766)
                                            _stmt_stack[-1].append(value_767)
                                            value_768 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_764, value_767)
                                            _stmt_stack[-1].append(value_768)
                                            local_t2p_l2183_8bc93859a1_768 = value_768
                                            _roots.scopes[-1].append(local_t2p_l2183_8bc93859a1_768)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_770 = local_t2p_l2182_0f3b409b9e_761
                                            value_771 = _Cell(value_770)
                                            _stmt_stack[-1].append(value_771)
                                            value_772 = local_t2p_l2183_8bc93859a1_768
                                            value_773 = _Cell(value_772)
                                            _stmt_stack[-1].append(value_773)
                                            value_774 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_771, value_773)
                                            _stmt_stack[-1].append(value_774)
                                            local_t2p_l2184_9f42a4bd69_774 = value_774
                                            _roots.scopes[-1].append(local_t2p_l2184_9f42a4bd69_774)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_776 = local_t2p_l2184_9f42a4bd69_774
                                        value_777 = _Cell(value_776)
                                        _stmt_stack[-1].append(value_777)
                                        value_778 = local_t2p_l2182_0f3b409b9e_761
                                        value_779 = _Cell(value_778)
                                        _stmt_stack[-1].append(value_779)
                                        value_780 = local_t2p_l2183_8bc93859a1_768
                                        value_781 = _Cell(value_780)
                                        _stmt_stack[-1].append(value_781)
                                        def value_782():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_783 = _Vector([], 0)
                                                    local_t2p_l2185_58c475bb7c_783 = _roots.bind(_Cell(value_783))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_785 = _roots.keep(local_t2p_l2185_58c475bb7c_783)
                                                value_786 = value_785
                                            return value_786
                                        value_787 = _roots.keep(value_782())
                                        value_788 = _Cell(value_787)
                                        _stmt_stack[-1].append(value_788)
                                        value_789 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_777, value_779, value_781, value_788)
                                        _stmt_stack[-1].append(value_789)
                                        value_790 = value_789
                                    value_791 = _Cell(value_790)
                                    _stmt_stack[-1].append(value_791)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_792 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_792)
                                            local_t2p_l2186_5ac137252b_792 = value_792
                                            _roots.scopes[-1].append(local_t2p_l2186_5ac137252b_792)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_794 = local_t2p_l2186_5ac137252b_792
                                            value_795 = _Cell(value_794)
                                            _stmt_stack[-1].append(value_795)
                                            value_796 = _Cell("adjustments")
                                            _stmt_stack[-1].append(value_796)
                                            def value_797():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_798 = 0.0
                                                        value_799 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_798,))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_800 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_800)
                                                    value_801 = value_800
                                                return value_801
                                            value_802 = _roots.keep(value_797())
                                            value_803 = _Cell(value_802)
                                            _stmt_stack[-1].append(value_803)
                                            value_804 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_795, value_796, value_803)
                                        with _roots.heap.statement_context:
                                            value_805 = local_t2p_l2186_5ac137252b_792
                                            value_806 = _Cell(value_805)
                                            _stmt_stack[-1].append(value_806)
                                            value_807 = _Cell("behavior")
                                            _stmt_stack[-1].append(value_807)
                                            def value_808():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_809 = 0.0
                                                        value_810 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_809,))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_811 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_811)
                                                    value_812 = value_811
                                                return value_812
                                            value_813 = _roots.keep(value_808())
                                            value_814 = _Cell(value_813)
                                            _stmt_stack[-1].append(value_814)
                                            value_815 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_806, value_807, value_814)
                                        value_816 = local_t2p_l2186_5ac137252b_792
                                        value_817 = value_816
                                    value_818 = _Cell(value_817)
                                    _stmt_stack[-1].append(value_818)
                                    value_819 = _roots.keep(_Vector([value_791, value_818], 2))
                                    local_t2p_l2187_98a3ab2c70_819 = _roots.bind(_Cell(value_819))
                                value_821 = _roots.keep(local_t2p_l2187_98a3ab2c70_819)
                                value_822 = value_821
                            value_823 = _Cell(value_822)
                            _stmt_stack[-1].append(value_823)
                            value_824 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_756, value_758, value_760, value_823)
                            _stmt_stack[-1].append(value_824)
                            value_825 = value_824
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_826 = local_t2p_l2119_d25c22f72e_23
                value_827 = _Cell(value_826)
                _stmt_stack[-1].append(value_827)
                value_828 = local_t2p_l2111_6ade49251f_1.get()
                _stmt_stack[-1].append(value_828)
                value_829 = _Cell(value_828)
                _stmt_stack[-1].append(value_829)
                value_830 = _Cell("pendingScrollAnchor")
                _stmt_stack[-1].append(value_830)
                value_831 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_829, value_830)
                _stmt_stack[-1].append(value_831)
                value_832 = _Cell(value_831)
                _stmt_stack[-1].append(value_832)
                value_833 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_827, value_832)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_834 = local_t2p_l2111_6ade49251f_1.get()
                        local_t2p_l2188_503b36c4b5_834 = value_834
                        _roots.scopes[-1].append(local_t2p_l2188_503b36c4b5_834)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_836 = "pendingScrollAnchor"
                        value_837 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_836,))
                        local_t2p_l2189_c95ce782d4_837 = value_837
                        _roots.scopes[-1].append(local_t2p_l2189_c95ce782d4_837)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_839 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l2190_68946f6079_839 = value_839
                            _roots.scopes[-1].append(local_t2p_l2190_68946f6079_839)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_841 = local_t2p_l2188_503b36c4b5_834
                            value_842 = _Cell(value_841)
                            _stmt_stack[-1].append(value_842)
                            value_843 = local_t2p_l2189_c95ce782d4_837
                            value_844 = _Cell(value_843)
                            _stmt_stack[-1].append(value_844)
                            value_845 = local_t2p_l2190_68946f6079_839
                            value_846 = _Cell(value_845)
                            _stmt_stack[-1].append(value_846)
                            value_847 = _Cell(True)
                            _stmt_stack[-1].append(value_847)
                            value_848 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_842, value_844, value_846, value_847)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_849 = local_t2p_l2190_68946f6079_839
                        value_850 = value_849
                    value_851 = _roots.keep(value_850)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_852 = local_t2p_l2119_d25c22f72e_23
                        value_853 = _Cell(value_852)
                        _stmt_stack[-1].append(value_853)
                        value_854 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_853)
                        _stmt_stack[-1].append(value_854)
                        local_t2p_l2191_fdd3f9dae6_854 = _roots.bind(_Cell(value_854))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_856 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_856:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_857 = local_t2p_l2191_fdd3f9dae6_854.get()
                                    _stmt_stack[-1].append(value_857)
                                    value_858 = _Cell(value_857)
                                    _stmt_stack[-1].append(value_858)
                                    value_859 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_858)
                                    if value_859:
                                        def value_860():
                                            _stmt_stack.append([])
                                            try:
                                                value_861 = local_t2p_l2111_6ade49251f_1.get()
                                                _stmt_stack[-1].append(value_861)
                                                value_862 = _Cell(value_861)
                                                _stmt_stack[-1].append(value_862)
                                                value_863 = _Cell("scrollElement")
                                                _stmt_stack[-1].append(value_863)
                                                value_864 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_862, value_863)
                                                _stmt_stack[-1].append(value_864)
                                                local_t2p_l2191_fdd3f9dae6_854.value = value_864
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_860()
                                    else:
                                        def value_865():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_865()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_866 = local_t2p_l2191_fdd3f9dae6_854.get()
                                    _stmt_stack[-1].append(value_866)
                                    value_867 = _Cell(value_866)
                                    _stmt_stack[-1].append(value_867)
                                    value_868 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_867)
                                    if value_868:
                                        def value_869():
                                            _stmt_stack.append([])
                                            try:
                                                value_870 = local_t2p_l2111_6ade49251f_1.get()
                                                _stmt_stack[-1].append(value_870)
                                                value_871 = _Cell(value_870)
                                                _stmt_stack[-1].append(value_871)
                                                value_872 = _Cell("options")
                                                _stmt_stack[-1].append(value_872)
                                                value_873 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_871, value_872)
                                                _stmt_stack[-1].append(value_873)
                                                value_874 = _Cell(value_873)
                                                _stmt_stack[-1].append(value_874)
                                                value_875 = _Cell("enabled")
                                                _stmt_stack[-1].append(value_875)
                                                value_876 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_874, value_875)
                                                _stmt_stack[-1].append(value_876)
                                                local_t2p_l2191_fdd3f9dae6_854.value = value_876
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_869()
                                    else:
                                        def value_877():
                                            _stmt_stack.append([])
                                            try:
                                                raise _Break()
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_877()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_878 = local_t2p_l2191_fdd3f9dae6_854.get()
                    _stmt_stack[-1].append(value_878)
                    value_879 = value_878
                value_880 = _Cell(value_879)
                _stmt_stack[-1].append(value_880)
                value_881 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_880)
                if value_881:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_882 = _Cell("key")
                            _stmt_stack[-1].append(value_882)
                            value_883 = _Cell(False)
                            _stmt_stack[-1].append(value_883)
                            value_884 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_882, value_883)
                            _stmt_stack[-1].append(value_884)
                            local_t2p_l2192_5d1ef80db9_884 = value_884
                            _roots.scopes[-1].append(local_t2p_l2192_5d1ef80db9_884)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_886 = _Cell("_offset")
                            _stmt_stack[-1].append(value_886)
                            value_887 = _Cell(False)
                            _stmt_stack[-1].append(value_887)
                            value_888 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_886, value_887)
                            _stmt_stack[-1].append(value_888)
                            local_t2p_l2193_ac1846a32d_888 = value_888
                            _roots.scopes[-1].append(local_t2p_l2193_ac1846a32d_888)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_890 = _Cell("followOnAppend")
                            _stmt_stack[-1].append(value_890)
                            value_891 = _Cell(False)
                            _stmt_stack[-1].append(value_891)
                            value_892 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_890, value_891)
                            _stmt_stack[-1].append(value_892)
                            local_t2p_l2194_af407fae4f_892 = _roots.bind(_Cell(value_892))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_894 = _Cell("anchorDelta")
                            _stmt_stack[-1].append(value_894)
                            value_895 = _Cell(False)
                            _stmt_stack[-1].append(value_895)
                            value_896 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_894, value_895)
                            _stmt_stack[-1].append(value_896)
                            local_t2p_l2195_c3c4fc91dd_896 = _roots.bind(_Cell(value_896))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_898 = local_t2p_l2119_d25c22f72e_23
                            value_899 = _Cell(value_898)
                            _stmt_stack[-1].append(value_899)
                            value_900 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_899)
                            _stmt_stack[-1].append(value_900)
                            value_901 = _Cell(value_900)
                            _stmt_stack[-1].append(value_901)
                            value_902 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayOf_396999____4efb32e275(state, value_901)
                            _stmt_stack[-1].append(value_902)
                            local_t2p_l2196_3c6419624f_902 = _roots.bind(_Cell(value_902))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_904 = local_t2p_l2192_5d1ef80db9_884
                            value_905 = _Cell(value_904)
                            _stmt_stack[-1].append(value_905)
                            with _roots.heap.scope_context:
                                try:
                                    local_t2p_l2197_874d0bf6f4_905 = _roots.bind(_Cell(None, False))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_907 = None
                                    try:
                                        try:
                                            def value_909():
                                                _stmt_stack.append([])
                                                try:
                                                    value_910 = local_t2p_l2196_3c6419624f_902.get()
                                                    _stmt_stack[-1].append(value_910)
                                                    value_911 = _Cell(value_910)
                                                    _stmt_stack[-1].append(value_911)
                                                    value_912 = _Cell(0.0)
                                                    _stmt_stack[-1].append(value_912)
                                                    value_913 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_911, value_912)
                                                    _stmt_stack[-1].append(value_913)
                                                    local_t2p_l2197_874d0bf6f4_905.value = value_913
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_909()
                                        except _Thrown as value_908:
                                            if value_908.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l2198_0cc618c779_913 = _roots.bind(_Cell(value_908.value))
                                                    with _roots.heap.statement_context:
                                                        value_915 = None
                                                        try:
                                                            try:
                                                                def value_917():
                                                                    with _roots.heap.statement_context:
                                                                        value_918 = None
                                                                        try:
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_920 = local_t2p_l2196_3c6419624f_902.get()
                                                                                    _stmt_stack[-1].append(value_920)
                                                                                    value_921 = _Cell(value_920)
                                                                                    _stmt_stack[-1].append(value_921)
                                                                                    value_922 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_921)
                                                                            except _Thrown as value_919:
                                                                                if value_919.type_key == "_exception_e18b50ad06c684":
                                                                                    with _roots.heap.scope_context:
                                                                                        local_t2p_l2199_cf8cf7ed6a_922 = _roots.bind(_Cell(value_919.value))
                                                                                else:
                                                                                    raise
                                                                        except BaseException as value_919:
                                                                            value_918 = value_919
                                                                        if not isinstance(value_918, (_Exit, _Abort)):
                                                                            try:
                                                                                with _Unwinding(state, value_918):
                                                                                    pass
                                                                            except BaseException as value_919:
                                                                                value_918 = value_919
                                                                        if value_918 is not None:
                                                                            raise value_918
                                                                value_917()
                                                            except _Thrown as value_916:
                                                                if value_916.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l2200_6ccf5f0f22_923 = _roots.bind(_Cell(value_916.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_916:
                                                            value_915 = value_916
                                                        if not isinstance(value_915, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_915):
                                                                    pass
                                                            except BaseException as value_916:
                                                                value_915 = value_916
                                                        if value_915 is not None:
                                                            raise value_915
                                                    with _roots.heap.statement_context:
                                                        value_925 = local_t2p_l2198_0cc618c779_913.get()
                                                        _stmt_stack[-1].append(value_925)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_925, True)
                                            else:
                                                raise
                                    except BaseException as value_908:
                                        value_907 = value_908
                                    if not isinstance(value_907, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_907):
                                                pass
                                        except BaseException as value_908:
                                            value_907 = value_908
                                    if value_907 is not None:
                                        raise value_907
                                value_926 = local_t2p_l2197_874d0bf6f4_905.get()
                                _stmt_stack[-1].append(value_926)
                                value_927 = value_926
                            value_928 = _Cell(value_927)
                            _stmt_stack[-1].append(value_928)
                            value_929 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_905, value_928)
                        with _roots.heap.statement_context:
                            value_930 = local_t2p_l2193_ac1846a32d_888
                            value_931 = _Cell(value_930)
                            _stmt_stack[-1].append(value_931)
                            with _roots.heap.scope_context:
                                try:
                                    local_t2p_l2201_f1a41e2beb_931 = _roots.bind(_Cell(None, False))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_933 = None
                                    try:
                                        try:
                                            def value_935():
                                                _stmt_stack.append([])
                                                try:
                                                    value_936 = local_t2p_l2196_3c6419624f_902.get()
                                                    _stmt_stack[-1].append(value_936)
                                                    value_937 = _Cell(value_936)
                                                    _stmt_stack[-1].append(value_937)
                                                    value_938 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_938)
                                                    value_939 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_937, value_938)
                                                    _stmt_stack[-1].append(value_939)
                                                    local_t2p_l2201_f1a41e2beb_931.value = value_939
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_935()
                                        except _Thrown as value_934:
                                            if value_934.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l2202_b1dbdc3107_939 = _roots.bind(_Cell(value_934.value))
                                                    with _roots.heap.statement_context:
                                                        value_941 = None
                                                        try:
                                                            try:
                                                                def value_943():
                                                                    with _roots.heap.statement_context:
                                                                        value_944 = None
                                                                        try:
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_946 = local_t2p_l2196_3c6419624f_902.get()
                                                                                    _stmt_stack[-1].append(value_946)
                                                                                    value_947 = _Cell(value_946)
                                                                                    _stmt_stack[-1].append(value_947)
                                                                                    value_948 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_947)
                                                                            except _Thrown as value_945:
                                                                                if value_945.type_key == "_exception_e18b50ad06c684":
                                                                                    with _roots.heap.scope_context:
                                                                                        local_t2p_l2203_03124d8564_948 = _roots.bind(_Cell(value_945.value))
                                                                                else:
                                                                                    raise
                                                                        except BaseException as value_945:
                                                                            value_944 = value_945
                                                                        if not isinstance(value_944, (_Exit, _Abort)):
                                                                            try:
                                                                                with _Unwinding(state, value_944):
                                                                                    pass
                                                                            except BaseException as value_945:
                                                                                value_944 = value_945
                                                                        if value_944 is not None:
                                                                            raise value_944
                                                                value_943()
                                                            except _Thrown as value_942:
                                                                if value_942.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l2204_b1cee2ea92_949 = _roots.bind(_Cell(value_942.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_942:
                                                            value_941 = value_942
                                                        if not isinstance(value_941, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_941):
                                                                    pass
                                                            except BaseException as value_942:
                                                                value_941 = value_942
                                                        if value_941 is not None:
                                                            raise value_941
                                                    with _roots.heap.statement_context:
                                                        value_951 = local_t2p_l2202_b1dbdc3107_939.get()
                                                        _stmt_stack[-1].append(value_951)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_951, True)
                                            else:
                                                raise
                                    except BaseException as value_934:
                                        value_933 = value_934
                                    if not isinstance(value_933, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_933):
                                                pass
                                        except BaseException as value_934:
                                            value_933 = value_934
                                    if value_933 is not None:
                                        raise value_933
                                value_952 = local_t2p_l2201_f1a41e2beb_931.get()
                                _stmt_stack[-1].append(value_952)
                                value_953 = value_952
                            value_954 = _Cell(value_953)
                            _stmt_stack[-1].append(value_954)
                            value_955 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_931, value_954)
                        with _roots.heap.statement_context:
                            value_956 = local_t2p_l2194_af407fae4f_892.get()
                            _stmt_stack[-1].append(value_956)
                            value_957 = _Cell(value_956)
                            _stmt_stack[-1].append(value_957)
                            with _roots.heap.scope_context:
                                try:
                                    local_t2p_l2205_6b8e7f2aa9_957 = _roots.bind(_Cell(None, False))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_959 = None
                                    try:
                                        try:
                                            def value_961():
                                                _stmt_stack.append([])
                                                try:
                                                    value_962 = local_t2p_l2196_3c6419624f_902.get()
                                                    _stmt_stack[-1].append(value_962)
                                                    value_963 = _Cell(value_962)
                                                    _stmt_stack[-1].append(value_963)
                                                    value_964 = _Cell(2.0)
                                                    _stmt_stack[-1].append(value_964)
                                                    value_965 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_963, value_964)
                                                    _stmt_stack[-1].append(value_965)
                                                    local_t2p_l2205_6b8e7f2aa9_957.value = value_965
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_961()
                                        except _Thrown as value_960:
                                            if value_960.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l2206_50b2a06aa9_965 = _roots.bind(_Cell(value_960.value))
                                                    with _roots.heap.statement_context:
                                                        value_967 = None
                                                        try:
                                                            try:
                                                                def value_969():
                                                                    with _roots.heap.statement_context:
                                                                        value_970 = None
                                                                        try:
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_972 = local_t2p_l2196_3c6419624f_902.get()
                                                                                    _stmt_stack[-1].append(value_972)
                                                                                    value_973 = _Cell(value_972)
                                                                                    _stmt_stack[-1].append(value_973)
                                                                                    value_974 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_973)
                                                                            except _Thrown as value_971:
                                                                                if value_971.type_key == "_exception_e18b50ad06c684":
                                                                                    with _roots.heap.scope_context:
                                                                                        local_t2p_l2207_7e6b794f58_974 = _roots.bind(_Cell(value_971.value))
                                                                                else:
                                                                                    raise
                                                                        except BaseException as value_971:
                                                                            value_970 = value_971
                                                                        if not isinstance(value_970, (_Exit, _Abort)):
                                                                            try:
                                                                                with _Unwinding(state, value_970):
                                                                                    pass
                                                                            except BaseException as value_971:
                                                                                value_970 = value_971
                                                                        if value_970 is not None:
                                                                            raise value_970
                                                                value_969()
                                                            except _Thrown as value_968:
                                                                if value_968.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l2208_2e513eded3_975 = _roots.bind(_Cell(value_968.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_968:
                                                            value_967 = value_968
                                                        if not isinstance(value_967, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_967):
                                                                    pass
                                                            except BaseException as value_968:
                                                                value_967 = value_968
                                                        if value_967 is not None:
                                                            raise value_967
                                                    with _roots.heap.statement_context:
                                                        value_977 = local_t2p_l2206_50b2a06aa9_965.get()
                                                        _stmt_stack[-1].append(value_977)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_977, True)
                                            else:
                                                raise
                                    except BaseException as value_960:
                                        value_959 = value_960
                                    if not isinstance(value_959, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_959):
                                                pass
                                        except BaseException as value_960:
                                            value_959 = value_960
                                    if value_959 is not None:
                                        raise value_959
                                value_978 = local_t2p_l2205_6b8e7f2aa9_957.get()
                                _stmt_stack[-1].append(value_978)
                                value_979 = value_978
                            value_980 = _Cell(value_979)
                            _stmt_stack[-1].append(value_980)
                            value_981 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_957, value_980)
                        with _roots.heap.statement_context:
                            value_982 = local_t2p_l2195_c3c4fc91dd_896.get()
                            _stmt_stack[-1].append(value_982)
                            value_983 = _Cell(value_982)
                            _stmt_stack[-1].append(value_983)
                            with _roots.heap.scope_context:
                                try:
                                    local_t2p_l2209_153e489c1a_983 = _roots.bind(_Cell(None, False))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_985 = None
                                    try:
                                        try:
                                            def value_987():
                                                _stmt_stack.append([])
                                                try:
                                                    value_988 = local_t2p_l2196_3c6419624f_902.get()
                                                    _stmt_stack[-1].append(value_988)
                                                    value_989 = _Cell(value_988)
                                                    _stmt_stack[-1].append(value_989)
                                                    value_990 = _Cell(3.0)
                                                    _stmt_stack[-1].append(value_990)
                                                    value_991 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_989, value_990)
                                                    _stmt_stack[-1].append(value_991)
                                                    local_t2p_l2209_153e489c1a_983.value = value_991
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_987()
                                        except _Thrown as value_986:
                                            if value_986.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l2210_b4a30a906c_991 = _roots.bind(_Cell(value_986.value))
                                                    with _roots.heap.statement_context:
                                                        value_993 = None
                                                        try:
                                                            try:
                                                                def value_995():
                                                                    with _roots.heap.statement_context:
                                                                        value_996 = None
                                                                        try:
                                                                            try:
                                                                                with _roots.heap.statement_context:
                                                                                    value_998 = local_t2p_l2196_3c6419624f_902.get()
                                                                                    _stmt_stack[-1].append(value_998)
                                                                                    value_999 = _Cell(value_998)
                                                                                    _stmt_stack[-1].append(value_999)
                                                                                    value_1000 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_999)
                                                                            except _Thrown as value_997:
                                                                                if value_997.type_key == "_exception_e18b50ad06c684":
                                                                                    with _roots.heap.scope_context:
                                                                                        local_t2p_l2211_88f19e068a_1000 = _roots.bind(_Cell(value_997.value))
                                                                                else:
                                                                                    raise
                                                                        except BaseException as value_997:
                                                                            value_996 = value_997
                                                                        if not isinstance(value_996, (_Exit, _Abort)):
                                                                            try:
                                                                                with _Unwinding(state, value_996):
                                                                                    pass
                                                                            except BaseException as value_997:
                                                                                value_996 = value_997
                                                                        if value_996 is not None:
                                                                            raise value_996
                                                                value_995()
                                                            except _Thrown as value_994:
                                                                if value_994.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l2212_cbd54913f3_1001 = _roots.bind(_Cell(value_994.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_994:
                                                            value_993 = value_994
                                                        if not isinstance(value_993, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_993):
                                                                    pass
                                                            except BaseException as value_994:
                                                                value_993 = value_994
                                                        if value_993 is not None:
                                                            raise value_993
                                                    with _roots.heap.statement_context:
                                                        value_1003 = local_t2p_l2210_b4a30a906c_991.get()
                                                        _stmt_stack[-1].append(value_1003)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_1003, True)
                                            else:
                                                raise
                                    except BaseException as value_986:
                                        value_985 = value_986
                                    if not isinstance(value_985, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_985):
                                                pass
                                        except BaseException as value_986:
                                            value_985 = value_986
                                    if value_985 is not None:
                                        raise value_985
                                value_1004 = local_t2p_l2209_153e489c1a_983.get()
                                _stmt_stack[-1].append(value_1004)
                                value_1005 = value_1004
                            value_1006 = _Cell(value_1005)
                            _stmt_stack[-1].append(value_1006)
                            value_1007 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_983, value_1006)
                        _stmt_stack.append([])
                        try:
                            value_1008 = local_t2p_l2196_3c6419624f_902.get()
                            _stmt_stack[-1].append(value_1008)
                            value_1009 = _Cell(value_1008)
                            _stmt_stack[-1].append(value_1009)
                            value_1010 = _Cell(4.0)
                            _stmt_stack[-1].append(value_1010)
                            value_1011 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsDestructureFinish_39875_9482055e31(state, value_1009, value_1010)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1012 = local_t2p_l2192_5d1ef80db9_884
                                    value_1013 = _Cell(value_1012)
                                    _stmt_stack[-1].append(value_1013)
                                    value_1014 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1013)
                                    _stmt_stack[-1].append(value_1014)
                                    value_1015 = _Cell(value_1014)
                                    _stmt_stack[-1].append(value_1015)
                                    value_1016 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_1016)
                                    value_1017 = _Cell(value_1016)
                                    _stmt_stack[-1].append(value_1017)
                                    value_1018 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1015, value_1017)
                                    value_1019 = not (value_1018)
                                    value_1020 = value_1019
                                    value_1021 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1020,))
                                    _stmt_stack[-1].append(value_1021)
                                    local_t2p_l2213_3f617efb4d_1021 = value_1021
                                    _roots.scopes[-1].append(local_t2p_l2213_3f617efb4d_1021)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1023 = local_t2p_l2213_3f617efb4d_1021
                                value_1024 = _Cell(value_1023)
                                _stmt_stack[-1].append(value_1024)
                                value_1025 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1024)
                                if value_1025:
                                    value_1027 = local_t2p_l2194_af407fae4f_892.get()
                                    _stmt_stack[-1].append(value_1027)
                                    value_1028 = _Cell(value_1027)
                                    _stmt_stack[-1].append(value_1028)
                                    value_1029 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1028)
                                    _stmt_stack[-1].append(value_1029)
                                    value_1030 = _Cell(value_1029)
                                    _stmt_stack[-1].append(value_1030)
                                    value_1031 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1030)
                                    value_1032 = not (value_1031)
                                    value_1033 = value_1032
                                    value_1034 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1033,))
                                    _stmt_stack[-1].append(value_1034)
                                    value_1026 = value_1034
                                else:
                                    value_1035 = local_t2p_l2213_3f617efb4d_1021
                                    value_1026 = value_1035
                                value_1036 = _roots.keep(value_1026)
                            value_1037 = _Cell(value_1036)
                            _stmt_stack[-1].append(value_1037)
                            value_1038 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1037)
                            if value_1038:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1039 = local_t2p_l2112_efb6af0976_2.get()
                                            _stmt_stack[-1].append(value_1039)
                                            value_1040 = _Cell(value_1039)
                                            _stmt_stack[-1].append(value_1040)
                                            value_1041 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1040)
                                            _stmt_stack[-1].append(value_1041)
                                            value_1042 = _Cell(value_1041)
                                            _stmt_stack[-1].append(value_1042)
                                            value_1043 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_1043)
                                            value_1044 = _Cell(value_1043)
                                            _stmt_stack[-1].append(value_1044)
                                            def value_1045():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_1046 = _Vector([], 0)
                                                        local_t2p_l2214_f5d40c78d1_1046 = _roots.bind(_Cell(value_1046))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_1048 = _roots.keep(local_t2p_l2214_f5d40c78d1_1046)
                                                    value_1049 = value_1048
                                                return value_1049
                                            value_1050 = _roots.keep(value_1045())
                                            value_1051 = _Cell(value_1050)
                                            _stmt_stack[-1].append(value_1051)
                                            value_1052 = _Cell("isIOSWebKit")
                                            _stmt_stack[-1].append(value_1052)
                                            value_1053 = _Cell(True)
                                            _stmt_stack[-1].append(value_1053)
                                            value_1054 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1042, value_1044, value_1051, value_1052, value_1053)
                                            _stmt_stack[-1].append(value_1054)
                                            local_t2p_l2215_cc92003ec6_1054 = value_1054
                                            _roots.scopes[-1].append(local_t2p_l2215_cc92003ec6_1054)
                                        value_1056 = local_t2p_l2215_cc92003ec6_1054
                                        value_1057 = _Cell(value_1056)
                                        _stmt_stack[-1].append(value_1057)
                                        value_1058 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1057)
                                        if value_1058:
                                            def value_1060():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1061 = local_t2p_l2111_6ade49251f_1.get()
                                                        _stmt_stack[-1].append(value_1061)
                                                        value_1062 = _Cell(value_1061)
                                                        _stmt_stack[-1].append(value_1062)
                                                        value_1063 = _Cell("isScrolling")
                                                        _stmt_stack[-1].append(value_1063)
                                                        value_1064 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1062, value_1063)
                                                        _stmt_stack[-1].append(value_1064)
                                                        local_t2p_l2216_a79b808d12_1064 = _roots.bind(_Cell(value_1064))
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_1066 = True
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_1066:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_1067 = local_t2p_l2216_a79b808d12_1064.get()
                                                                    _stmt_stack[-1].append(value_1067)
                                                                    value_1068 = _Cell(value_1067)
                                                                    _stmt_stack[-1].append(value_1068)
                                                                    value_1069 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1068)
                                                                    value_1070 = not (value_1069)
                                                                    if value_1070:
                                                                        with _roots.heap.statement_context:
                                                                            value_1071 = local_t2p_l2111_6ade49251f_1.get()
                                                                            _stmt_stack[-1].append(value_1071)
                                                                            value_1072 = _Cell(value_1071)
                                                                            _stmt_stack[-1].append(value_1072)
                                                                            value_1073 = _Cell("_iosTouching")
                                                                            _stmt_stack[-1].append(value_1073)
                                                                            value_1074 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1072, value_1073)
                                                                            _stmt_stack[-1].append(value_1074)
                                                                            local_t2p_l2216_a79b808d12_1064.value = value_1074
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_1075 = local_t2p_l2216_a79b808d12_1064.get()
                                                                    _stmt_stack[-1].append(value_1075)
                                                                    value_1076 = _Cell(value_1075)
                                                                    _stmt_stack[-1].append(value_1076)
                                                                    value_1077 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1076)
                                                                    value_1078 = not (value_1077)
                                                                    if value_1078:
                                                                        with _roots.heap.statement_context:
                                                                            value_1079 = local_t2p_l2111_6ade49251f_1.get()
                                                                            _stmt_stack[-1].append(value_1079)
                                                                            value_1080 = _Cell(value_1079)
                                                                            _stmt_stack[-1].append(value_1080)
                                                                            value_1081 = _Cell("_iosJustTouchEnded")
                                                                            _stmt_stack[-1].append(value_1081)
                                                                            value_1082 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1080, value_1081)
                                                                            _stmt_stack[-1].append(value_1082)
                                                                            local_t2p_l2216_a79b808d12_1064.value = value_1082
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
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
                                                    value_1083 = local_t2p_l2216_a79b808d12_1064.get()
                                                    _stmt_stack[-1].append(value_1083)
                                                    value_1084 = value_1083
                                                return value_1084
                                            value_1085 = _roots.keep(value_1060())
                                            value_1059 = value_1085
                                        else:
                                            value_1086 = local_t2p_l2215_cc92003ec6_1054
                                            value_1059 = value_1086
                                        value_1087 = _roots.keep(value_1059)
                                    value_1088 = _Cell(value_1087)
                                    _stmt_stack[-1].append(value_1088)
                                    value_1089 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1088)
                                    if value_1089:
                                        def value_1090():
                                            with _roots.heap.statement_context:
                                                value_1091 = local_t2p_l2195_c3c4fc91dd_896.get()
                                                _stmt_stack[-1].append(value_1091)
                                                value_1092 = _Cell(value_1091)
                                                _stmt_stack[-1].append(value_1092)
                                                value_1093 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1092)
                                                _stmt_stack[-1].append(value_1093)
                                                value_1094 = _Cell(value_1093)
                                                _stmt_stack[-1].append(value_1094)
                                                value_1095 = 0.0
                                                value_1096 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1095,))
                                                _stmt_stack[-1].append(value_1096)
                                                value_1097 = _Cell(value_1096)
                                                _stmt_stack[-1].append(value_1097)
                                                value_1098 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1094, value_1097)
                                                value_1099 = not (value_1098)
                                                value_1100 = value_1099
                                                value_1101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1100,))
                                                _stmt_stack[-1].append(value_1101)
                                                value_1102 = _Cell(value_1101)
                                                _stmt_stack[-1].append(value_1102)
                                                value_1103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1102)
                                                if value_1103:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_1104 = local_t2p_l2111_6ade49251f_1.get()
                                                                local_t2p_l2217_917c6f84b1_1104 = value_1104
                                                                _roots.scopes[-1].append(local_t2p_l2217_917c6f84b1_1104)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            try:
                                                                value_1106 = "_iosDeferredAdjustment"
                                                                value_1107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1106,))
                                                                local_t2p_l2218_286f39190c_1107 = value_1107
                                                                _roots.scopes[-1].append(local_t2p_l2218_286f39190c_1107)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1109 = local_t2p_l2217_917c6f84b1_1104
                                                                    value_1110 = _Cell(value_1109)
                                                                    _stmt_stack[-1].append(value_1110)
                                                                    value_1111 = local_t2p_l2218_286f39190c_1107
                                                                    value_1112 = _Cell(value_1111)
                                                                    _stmt_stack[-1].append(value_1112)
                                                                    value_1113 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_1110, value_1112)
                                                                    _stmt_stack[-1].append(value_1113)
                                                                    local_t2p_l2219_71a3c29293_1113 = value_1113
                                                                    _roots.scopes[-1].append(local_t2p_l2219_71a3c29293_1113)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1115 = local_t2p_l2219_71a3c29293_1113
                                                                        value_1116 = _Cell(value_1115)
                                                                        _stmt_stack[-1].append(value_1116)
                                                                        value_1117 = local_t2p_l2195_c3c4fc91dd_896.get()
                                                                        _stmt_stack[-1].append(value_1117)
                                                                        value_1118 = _Cell(value_1117)
                                                                        _stmt_stack[-1].append(value_1118)
                                                                        value_1119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1118)
                                                                        _stmt_stack[-1].append(value_1119)
                                                                        value_1120 = _Cell(value_1119)
                                                                        _stmt_stack[-1].append(value_1120)
                                                                        value_1121 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_1116, value_1120)
                                                                        _stmt_stack[-1].append(value_1121)
                                                                        local_t2p_l2220_a1cb645d3d_1121 = value_1121
                                                                        _roots.scopes[-1].append(local_t2p_l2220_a1cb645d3d_1121)
                                                                    with _roots.heap.statement_context:
                                                                        value_1123 = local_t2p_l2217_917c6f84b1_1104
                                                                        value_1124 = _Cell(value_1123)
                                                                        _stmt_stack[-1].append(value_1124)
                                                                        value_1125 = local_t2p_l2218_286f39190c_1107
                                                                        value_1126 = _Cell(value_1125)
                                                                        _stmt_stack[-1].append(value_1126)
                                                                        value_1127 = local_t2p_l2220_a1cb645d3d_1121
                                                                        value_1128 = _Cell(value_1127)
                                                                        _stmt_stack[-1].append(value_1128)
                                                                        value_1129 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_1129)
                                                                        value_1130 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_1124, value_1126, value_1128, value_1129)
                                                                    value_1131 = local_t2p_l2220_a1cb645d3d_1121
                                                                    value_1132 = value_1131
                                                                value_1133 = _roots.keep(value_1132)
                                                            value_1134 = _roots.keep(value_1133)
                                                else:
                                                    pass
                                        value_1090()
                                    else:
                                        def value_1135():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_1136 = local_t2p_l2111_6ade49251f_1.get()
                                                        local_t2p_l2221_8df52da5c4_1136 = value_1136
                                                        _roots.scopes[-1].append(local_t2p_l2221_8df52da5c4_1136)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_1138 = local_t2p_l2221_8df52da5c4_1136
                                                        value_1139 = _Cell(value_1138)
                                                        _stmt_stack[-1].append(value_1139)
                                                        value_1140 = "_scrollToOffset"
                                                        value_1141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1140,))
                                                        _stmt_stack[-1].append(value_1141)
                                                        value_1142 = _Cell(value_1141)
                                                        _stmt_stack[-1].append(value_1142)
                                                        value_1143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1139, value_1142)
                                                        _stmt_stack[-1].append(value_1143)
                                                        local_t2p_l2222_483c1c1ad0_1143 = value_1143
                                                        _roots.scopes[-1].append(local_t2p_l2222_483c1c1ad0_1143)
                                                    with _roots.heap.statement_context:
                                                        value_1145 = local_t2p_l2221_8df52da5c4_1136
                                                        value_1146 = _Cell(value_1145)
                                                        _stmt_stack[-1].append(value_1146)
                                                        value_1147 = local_t2p_l2222_483c1c1ad0_1143
                                                        value_1148 = _Cell(value_1147)
                                                        _stmt_stack[-1].append(value_1148)
                                                        value_1149 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1146, value_1148)
                                                        _stmt_stack[-1].append(value_1149)
                                                        local_t2p_l2223_9cfcc964e7_1149 = value_1149
                                                        _roots.scopes[-1].append(local_t2p_l2223_9cfcc964e7_1149)
                                                    value_1151 = local_t2p_l2223_9cfcc964e7_1149
                                                    value_1152 = _Cell(value_1151)
                                                    _stmt_stack[-1].append(value_1152)
                                                    value_1153 = local_t2p_l2221_8df52da5c4_1136
                                                    value_1154 = _Cell(value_1153)
                                                    _stmt_stack[-1].append(value_1154)
                                                    value_1155 = local_t2p_l2222_483c1c1ad0_1143
                                                    value_1156 = _Cell(value_1155)
                                                    _stmt_stack[-1].append(value_1156)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1157 = local_t2p_l2111_6ade49251f_1.get()
                                                                    local_t2p_l2224_9f4ab76236_1157 = value_1157
                                                                    _roots.scopes[-1].append(local_t2p_l2224_9f4ab76236_1157)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_1159 = local_t2p_l2224_9f4ab76236_1157
                                                                    value_1160 = _Cell(value_1159)
                                                                    _stmt_stack[-1].append(value_1160)
                                                                    value_1161 = "getScrollOffset"
                                                                    value_1162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1161,))
                                                                    _stmt_stack[-1].append(value_1162)
                                                                    value_1163 = _Cell(value_1162)
                                                                    _stmt_stack[-1].append(value_1163)
                                                                    value_1164 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1160, value_1163)
                                                                    _stmt_stack[-1].append(value_1164)
                                                                    local_t2p_l2225_53e40170c7_1164 = value_1164
                                                                    _roots.scopes[-1].append(local_t2p_l2225_53e40170c7_1164)
                                                                with _roots.heap.statement_context:
                                                                    value_1166 = local_t2p_l2224_9f4ab76236_1157
                                                                    value_1167 = _Cell(value_1166)
                                                                    _stmt_stack[-1].append(value_1167)
                                                                    value_1168 = local_t2p_l2225_53e40170c7_1164
                                                                    value_1169 = _Cell(value_1168)
                                                                    _stmt_stack[-1].append(value_1169)
                                                                    value_1170 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1167, value_1169)
                                                                    _stmt_stack[-1].append(value_1170)
                                                                    local_t2p_l2226_f180f521b0_1170 = value_1170
                                                                    _roots.scopes[-1].append(local_t2p_l2226_f180f521b0_1170)
                                                                value_1172 = local_t2p_l2226_f180f521b0_1170
                                                                value_1173 = _Cell(value_1172)
                                                                _stmt_stack[-1].append(value_1173)
                                                                value_1174 = local_t2p_l2224_9f4ab76236_1157
                                                                value_1175 = _Cell(value_1174)
                                                                _stmt_stack[-1].append(value_1175)
                                                                value_1176 = local_t2p_l2225_53e40170c7_1164
                                                                value_1177 = _Cell(value_1176)
                                                                _stmt_stack[-1].append(value_1177)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_1178 = _Vector([], 0)
                                                                        local_t2p_l2227_2bd3d90331_1178 = _roots.bind(_Cell(value_1178))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_1180 = _roots.keep(local_t2p_l2227_2bd3d90331_1178)
                                                                    value_1181 = value_1180
                                                                value_1182 = _Cell(value_1181)
                                                                _stmt_stack[-1].append(value_1182)
                                                                value_1183 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1173, value_1175, value_1177, value_1182)
                                                                _stmt_stack[-1].append(value_1183)
                                                                value_1184 = value_1183
                                                            value_1185 = _Cell(value_1184)
                                                            _stmt_stack[-1].append(value_1185)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1186 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                    _stmt_stack[-1].append(value_1186)
                                                                    local_t2p_l2228_f8682416b5_1186 = value_1186
                                                                    _roots.scopes[-1].append(local_t2p_l2228_f8682416b5_1186)
                                                                with _roots.heap.statement_context:
                                                                    value_1188 = local_t2p_l2228_f8682416b5_1186
                                                                    value_1189 = _Cell(value_1188)
                                                                    _stmt_stack[-1].append(value_1189)
                                                                    value_1190 = _Cell("adjustments")
                                                                    _stmt_stack[-1].append(value_1190)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_1191 = 0.0
                                                                            value_1192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1191,))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_1193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_1193)
                                                                        value_1194 = value_1193
                                                                    value_1195 = _Cell(value_1194)
                                                                    _stmt_stack[-1].append(value_1195)
                                                                    value_1196 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1189, value_1190, value_1195)
                                                                with _roots.heap.statement_context:
                                                                    value_1197 = local_t2p_l2228_f8682416b5_1186
                                                                    value_1198 = _Cell(value_1197)
                                                                    _stmt_stack[-1].append(value_1198)
                                                                    value_1199 = _Cell("behavior")
                                                                    _stmt_stack[-1].append(value_1199)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_1200 = 0.0
                                                                            value_1201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1200,))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_1202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_1202)
                                                                        value_1203 = value_1202
                                                                    value_1204 = _Cell(value_1203)
                                                                    _stmt_stack[-1].append(value_1204)
                                                                    value_1205 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1198, value_1199, value_1204)
                                                                value_1206 = local_t2p_l2228_f8682416b5_1186
                                                                value_1207 = value_1206
                                                            value_1208 = _Cell(value_1207)
                                                            _stmt_stack[-1].append(value_1208)
                                                            value_1209 = _roots.keep(_Vector([value_1185, value_1208], 2))
                                                            local_t2p_l2229_0b4e5c2943_1209 = _roots.bind(_Cell(value_1209))
                                                        value_1211 = _roots.keep(local_t2p_l2229_0b4e5c2943_1209)
                                                        value_1212 = value_1211
                                                    value_1213 = _Cell(value_1212)
                                                    _stmt_stack[-1].append(value_1213)
                                                    value_1214 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1152, value_1154, value_1156, value_1213)
                                                    _stmt_stack[-1].append(value_1214)
                                                    value_1215 = value_1214
                                        value_1135()
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_1216 = local_t2p_l2194_af407fae4f_892.get()
                            _stmt_stack[-1].append(value_1216)
                            value_1217 = _Cell(value_1216)
                            _stmt_stack[-1].append(value_1217)
                            value_1218 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1217)
                            _stmt_stack[-1].append(value_1218)
                            value_1219 = _Cell(value_1218)
                            _stmt_stack[-1].append(value_1219)
                            value_1220 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1219)
                            if value_1220:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_1221 = local_t2p_l2111_6ade49251f_1.get()
                                            local_t2p_l2230_93866a0b9b_1221 = value_1221
                                            _roots.scopes[-1].append(local_t2p_l2230_93866a0b9b_1221)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_1223 = local_t2p_l2230_93866a0b9b_1221
                                            value_1224 = _Cell(value_1223)
                                            _stmt_stack[-1].append(value_1224)
                                            value_1225 = "scrollToEnd"
                                            value_1226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1225,))
                                            _stmt_stack[-1].append(value_1226)
                                            value_1227 = _Cell(value_1226)
                                            _stmt_stack[-1].append(value_1227)
                                            value_1228 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1224, value_1227)
                                            _stmt_stack[-1].append(value_1228)
                                            local_t2p_l2231_9b2a490b24_1228 = value_1228
                                            _roots.scopes[-1].append(local_t2p_l2231_9b2a490b24_1228)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_1230 = local_t2p_l2230_93866a0b9b_1221
                                            value_1231 = _Cell(value_1230)
                                            _stmt_stack[-1].append(value_1231)
                                            value_1232 = local_t2p_l2231_9b2a490b24_1228
                                            value_1233 = _Cell(value_1232)
                                            _stmt_stack[-1].append(value_1233)
                                            value_1234 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1231, value_1233)
                                            _stmt_stack[-1].append(value_1234)
                                            local_t2p_l2232_404e9e3f0f_1234 = value_1234
                                            _roots.scopes[-1].append(local_t2p_l2232_404e9e3f0f_1234)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_1236 = local_t2p_l2232_404e9e3f0f_1234
                                        value_1237 = _Cell(value_1236)
                                        _stmt_stack[-1].append(value_1237)
                                        value_1238 = local_t2p_l2230_93866a0b9b_1221
                                        value_1239 = _Cell(value_1238)
                                        _stmt_stack[-1].append(value_1239)
                                        value_1240 = local_t2p_l2231_9b2a490b24_1228
                                        value_1241 = _Cell(value_1240)
                                        _stmt_stack[-1].append(value_1241)
                                        def value_1242():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1243 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                            _stmt_stack[-1].append(value_1243)
                                                            local_t2p_l2233_2bdeed0a57_1243 = value_1243
                                                            _roots.scopes[-1].append(local_t2p_l2233_2bdeed0a57_1243)
                                                        with _roots.heap.statement_context:
                                                            value_1245 = local_t2p_l2233_2bdeed0a57_1243
                                                            value_1246 = _Cell(value_1245)
                                                            _stmt_stack[-1].append(value_1246)
                                                            value_1247 = _Cell("behavior")
                                                            _stmt_stack[-1].append(value_1247)
                                                            value_1248 = local_t2p_l2194_af407fae4f_892.get()
                                                            _stmt_stack[-1].append(value_1248)
                                                            value_1249 = _Cell(value_1248)
                                                            _stmt_stack[-1].append(value_1249)
                                                            value_1250 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1249)
                                                            _stmt_stack[-1].append(value_1250)
                                                            value_1251 = _Cell(value_1250)
                                                            _stmt_stack[-1].append(value_1251)
                                                            value_1252 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1246, value_1247, value_1251)
                                                        value_1253 = local_t2p_l2233_2bdeed0a57_1243
                                                        value_1254 = value_1253
                                                    value_1255 = _Cell(value_1254)
                                                    _stmt_stack[-1].append(value_1255)
                                                    value_1256 = _roots.keep(_Vector([value_1255], 1))
                                                    local_t2p_l2234_5f94661316_1256 = _roots.bind(_Cell(value_1256))
                                                value_1258 = _roots.keep(local_t2p_l2234_5f94661316_1256)
                                                value_1259 = value_1258
                                            return value_1259
                                        value_1260 = _roots.keep(value_1242())
                                        value_1261 = _Cell(value_1260)
                                        _stmt_stack[-1].append(value_1261)
                                        value_1262 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1237, value_1239, value_1241, value_1261)
                                        _stmt_stack[-1].append(value_1262)
                                        value_1263 = value_1262
                            else:
                                pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_1264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1264)
                raise _Return(value_1264)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_14137___da63d5df29 = False
def fn_chunk_react_virtual_mjs_t2p_call_14137___da63d5df29(state, local_t2p_l2276_d5d6ecaea4_0, local_t2p_l2277_ea4ee45495_1, local_t2p_l2278_1ac2de322d_2, local_t2p_l2279_cf686790b4_3, local_t2p_l2280_3e4f9a1b51_4, local_t2p_l2281_1e151c0f9a_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_14137___da63d5df29"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_14137___da63d5df29, unit_4b904c3060f4
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_14137___da63d5df29:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_0 as unit_4b904c3060f4
        _linked_fn_chunk_react_virtual_mjs_t2p_call_14137___da63d5df29 = True
    with state._heap.frame(state, (local_t2p_l2276_d5d6ecaea4_0, local_t2p_l2277_ea4ee45495_1, local_t2p_l2278_1ac2de322d_2, local_t2p_l2279_cf686790b4_3, local_t2p_l2280_3e4f9a1b51_4, local_t2p_l2281_1e151c0f9a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2276_d5d6ecaea4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2277_ea4ee45495_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2281_1e151c0f9a_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2278_1ac2de322d_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2279_cf686790b4_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_fn_14137____e43504b13a(state, value_8, value_10, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_14636___604374d704 = False
def fn_chunk_react_virtual_mjs_t2p_call_14636___604374d704(state, local_t2p_l2294_fa6268923a_0, local_t2p_l2295_2ec9f2604d_1, local_t2p_l2296_d3d0ec5a00_2, local_t2p_l2297_0ef6dc4434_3, local_t2p_l2298_63e6832a76_4, local_t2p_l2299_4284c996c6_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_14636___604374d704"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_14636___604374d704, unit_010ddc700f9b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_14636___604374d704:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_14636___604374d704 = True
    with state._heap.frame(state, (local_t2p_l2294_fa6268923a_0, local_t2p_l2295_2ec9f2604d_1, local_t2p_l2296_d3d0ec5a00_2, local_t2p_l2297_0ef6dc4434_3, local_t2p_l2298_63e6832a76_4, local_t2p_l2299_4284c996c6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2294_fa6268923a_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2295_2ec9f2604d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2299_4284c996c6_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2296_d3d0ec5a00_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2297_0ef6dc4434_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_fn_14636____547b4d2b3d(state, value_8, value_10, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_15105___9868b9a3de = False
def fn_chunk_react_virtual_mjs_t2p_call_15105___9868b9a3de(state, local_t2p_l2328_da0195a850_0, local_t2p_l2329_8e6d2ee034_1, local_t2p_l2330_255b5c6196_2, local_t2p_l2331_76127f7e43_3, local_t2p_l2332_e339670bfa_4, local_t2p_l2333_92c1e304d8_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_15105___9868b9a3de"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_15105___9868b9a3de, unit_8ce6fe68a7a5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_15105___9868b9a3de:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_8 as unit_8ce6fe68a7a5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_15105___9868b9a3de = True
    with state._heap.frame(state, (local_t2p_l2328_da0195a850_0, local_t2p_l2329_8e6d2ee034_1, local_t2p_l2330_255b5c6196_2, local_t2p_l2331_76127f7e43_3, local_t2p_l2332_e339670bfa_4, local_t2p_l2333_92c1e304d8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2328_da0195a850_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2329_8e6d2ee034_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2333_92c1e304d8_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2330_255b5c6196_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2331_76127f7e43_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_fn_15105____64116b68ce(state, value_8, value_10, value_12, value_14, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_15295____254af85f4c = False
def fn_chunk_react_virtual_mjs_t2p_fn_15295____254af85f4c(state, local_t2p_l2334_7c5c646add_0, local_t2p_l2335_208d976d6f_1, local_t2p_l2336_749f3353a0_2, local_t2p_l2337_9ad04fbb3f_3, local_t2p_l2338_8fc45c7d22_4, local_t2p_l2339_171167be62_5, local_t2p_l2340_8fa05b7b78_6, local_t2p_l2341_083491e715_7, local_t2p_l2342_2f737e7ace_8, local_t2p_l2343_dd5209a7e6_9, local_t2p_l2344_70d877a1d5_10, local_t2p_l2345_cd29fafb41_11, local_t2p_l2346_a1a331084c_12):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_15295____254af85f4c"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_15295____254af85f4c, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_15295____254af85f4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_15295____254af85f4c = True
    with state._heap.frame(state, (local_t2p_l2334_7c5c646add_0, local_t2p_l2335_208d976d6f_1, local_t2p_l2336_749f3353a0_2, local_t2p_l2337_9ad04fbb3f_3, local_t2p_l2338_8fc45c7d22_4, local_t2p_l2339_171167be62_5, local_t2p_l2340_8fa05b7b78_6, local_t2p_l2341_083491e715_7, local_t2p_l2342_2f737e7ace_8, local_t2p_l2343_dd5209a7e6_9, local_t2p_l2344_70d877a1d5_10, local_t2p_l2345_cd29fafb41_11, local_t2p_l2346_a1a331084c_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l2335_208d976d6f_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("prevLanes")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        with _roots.heap.scope_context:
                            try:
                                value_19 = 0.0
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_19,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_21)
                            value_22 = value_21
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_18, value_23)
                        value_25 = not (value_24)
                        value_26 = value_25
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l2347_7bbaf5969e_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l2347_7bbaf5969e_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = local_t2p_l2347_7bbaf5969e_27
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_30)
                    if value_31:
                        value_33 = local_t2p_l2335_208d976d6f_1.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("prevLanes")
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l2344_70d877a1d5_10.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_37, value_39)
                        value_41 = not (value_40)
                        value_42 = value_41
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
                        _stmt_stack[-1].append(value_43)
                        value_32 = value_43
                    else:
                        value_44 = local_t2p_l2347_7bbaf5969e_27
                        value_32 = value_44
                    value_45 = _roots.keep(value_32)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_46)
                if value_47:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_48 = local_t2p_l2335_208d976d6f_1.get()
                                local_t2p_l2348_bc727b0b5f_48 = value_48
                                _roots.scopes[-1].append(local_t2p_l2348_bc727b0b5f_48)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_50 = "lanesChangedFlag"
                                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                                local_t2p_l2349_f13839ddf0_51 = value_51
                                _roots.scopes[-1].append(local_t2p_l2349_f13839ddf0_51)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_53 = True
                                    value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
                                    local_t2p_l2350_da6fda5d85_54 = value_54
                                    _roots.scopes[-1].append(local_t2p_l2350_da6fda5d85_54)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_56 = local_t2p_l2348_bc727b0b5f_48
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = local_t2p_l2349_f13839ddf0_51
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = local_t2p_l2350_da6fda5d85_54
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(True)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_57, value_59, value_61, value_62)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_64 = local_t2p_l2350_da6fda5d85_54
                                value_65 = value_64
                            value_66 = _roots.keep(value_65)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_67 = local_t2p_l2335_208d976d6f_1.get()
                        local_t2p_l2351_6554d40a5d_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l2351_6554d40a5d_67)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_69 = "prevLanes"
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                        local_t2p_l2352_17d3714f0e_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l2352_17d3714f0e_70)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_72 = local_t2p_l2344_70d877a1d5_10.get()
                            local_t2p_l2353_543e622721_72 = value_72
                            _roots.scopes[-1].append(local_t2p_l2353_543e622721_72)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_74 = local_t2p_l2351_6554d40a5d_67
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = local_t2p_l2352_17d3714f0e_70
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = local_t2p_l2353_543e622721_72
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(True)
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_75, value_77, value_79, value_80)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_82 = local_t2p_l2353_543e622721_72
                        value_83 = value_82
                    value_84 = _roots.keep(value_83)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_85 = local_t2p_l2335_208d976d6f_1.get()
                        local_t2p_l2354_660a0812e7_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l2354_660a0812e7_85)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_87 = "pendingMin"
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                        local_t2p_l2355_3bb19a01d8_88 = value_88
                        _roots.scopes[-1].append(local_t2p_l2355_3bb19a01d8_88)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l2356_53befdf30a_90 = value_90
                            _roots.scopes[-1].append(local_t2p_l2356_53befdf30a_90)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_92 = local_t2p_l2354_660a0812e7_85
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = local_t2p_l2355_3bb19a01d8_88
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = local_t2p_l2356_53befdf30a_90
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(True)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_93, value_95, value_97, value_98)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_100 = local_t2p_l2356_53befdf30a_90
                        value_101 = value_100
                    value_102 = _roots.keep(value_101)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_103 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_103)
                        local_t2p_l2357_9b19cb3a78_103 = value_103
                        _roots.scopes[-1].append(local_t2p_l2357_9b19cb3a78_103)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_105 = local_t2p_l2357_9b19cb3a78_103
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell("count")
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l2339_171167be62_5.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_106, value_107, value_109)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_111 = local_t2p_l2357_9b19cb3a78_103
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell("paddingStart")
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l2340_8fa05b7b78_6.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_112, value_113, value_115)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_117 = local_t2p_l2357_9b19cb3a78_103
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell("scrollMargin")
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l2341_083491e715_7.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_118, value_119, value_121)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_123 = local_t2p_l2357_9b19cb3a78_103
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell("getItemKey")
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l2342_2f737e7ace_8.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_124, value_125, value_127)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_129 = local_t2p_l2357_9b19cb3a78_103
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell("enabled")
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l2343_dd5209a7e6_9.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_130, value_131, value_133)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_135 = local_t2p_l2357_9b19cb3a78_103
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell("lanes")
                        _stmt_stack[-1].append(value_137)
                        value_138 = local_t2p_l2344_70d877a1d5_10.get()
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_136, value_137, value_139)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_141 = local_t2p_l2357_9b19cb3a78_103
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell("laneAssignmentMode")
                        _stmt_stack[-1].append(value_143)
                        value_144 = local_t2p_l2345_cd29fafb41_11.get()
                        _stmt_stack[-1].append(value_144)
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_142, value_143, value_145)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_147 = local_t2p_l2357_9b19cb3a78_103
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = _Cell("gap")
                        _stmt_stack[-1].append(value_149)
                        value_150 = local_t2p_l2346_a1a331084c_12.get()
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_148, value_149, value_151)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_153 = local_t2p_l2357_9b19cb3a78_103
                    value_154 = value_153
                _roots.operands[0].append(value_154)
                return value_154
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_155)
                return value_155
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_20200____cb1285f19e = False
def fn_chunk_react_virtual_mjs_t2p_fn_20200____cb1285f19e(state, local_t2p_l2797_785b1071ba_0, local_t2p_l2798_e115780eee_1, local_t2p_l2799_5083a3a16b_2, local_t2p_l2800_89ff6f3a56_3, local_t2p_l2801_c641143c4d_4, local_t2p_l2802_7dd8cf4d89_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_20200____cb1285f19e"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_20200____cb1285f19e, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_20200____cb1285f19e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_20200____cb1285f19e = True
    with state._heap.frame(state, (local_t2p_l2797_785b1071ba_0, local_t2p_l2798_e115780eee_1, local_t2p_l2799_5083a3a16b_2, local_t2p_l2800_89ff6f3a56_3, local_t2p_l2801_c641143c4d_4, local_t2p_l2802_7dd8cf4d89_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("_a")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l2803_0569d49b4d_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2803_0569d49b4d_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l2803_0569d49b4d_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("scrollIndex")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l2804_adede86484_18 = value_18
                _roots.scopes[-1].append(local_t2p_l2804_adede86484_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l2798_e115780eee_1.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("scrollState")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_24)
                        value_26 = not (value_25)
                        value_27 = value_26
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l2805_e6992b8e8d_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l2805_e6992b8e8d_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = local_t2p_l2805_e6992b8e8d_28
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_31)
                    if value_32:
                        value_34 = local_t2p_l2805_e6992b8e8d_28
                        value_33 = value_34
                    else:
                        value_35 = local_t2p_l2798_e115780eee_1.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("scrollState")
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell("behavior")
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_39, value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = "smooth"
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_42, value_45)
                        value_47 = not (value_46)
                        value_48 = value_47
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_48,))
                        _stmt_stack[-1].append(value_49)
                        value_33 = value_49
                    value_50 = _roots.keep(value_33)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_51)
                if value_52:
                    try:
                        value_53 = True
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
                        _roots.operands[0].append(value_54)
                        return value_54
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l2804_adede86484_18
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l2798_e115780eee_1.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("scrollState")
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_58, value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell("index")
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_61, value_62)
                        _stmt_stack[-1].append(value_63)
                        local_t2p_l2806_5ddb714e46_63 = value_63
                        _roots.scopes[-1].append(local_t2p_l2806_5ddb714e46_63)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_65 = local_t2p_l2806_5ddb714e46_63
                    value_66 = value_65.tag
                    value_67 = value_66 == 0
                    value_68 = value_67
                    if not value_67:
                        value_69 = local_t2p_l2806_5ddb714e46_63
                        value_70 = value_69.tag
                        value_71 = value_70 == 1
                        value_68 = value_71
                    if value_68:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_73 = local_t2p_l2798_e115780eee_1.get()
                                            local_t2p_l2807_c88bc5687f_73 = value_73
                                            _roots.scopes[-1].append(local_t2p_l2807_c88bc5687f_73)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_75 = local_t2p_l2807_c88bc5687f_73
                                            value_76 = _Cell(value_75)
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = "getVirtualItemForOffset"
                                            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = _Cell(value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_76, value_79)
                                            _stmt_stack[-1].append(value_80)
                                            local_t2p_l2808_bf6e59b581_80 = value_80
                                            _roots.scopes[-1].append(local_t2p_l2808_bf6e59b581_80)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_82 = local_t2p_l2807_c88bc5687f_73
                                            value_83 = _Cell(value_82)
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = local_t2p_l2808_bf6e59b581_80
                                            value_85 = _Cell(value_84)
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_83, value_85)
                                            _stmt_stack[-1].append(value_86)
                                            local_t2p_l2809_0debf99127_86 = value_86
                                            _roots.scopes[-1].append(local_t2p_l2809_0debf99127_86)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_88 = local_t2p_l2809_0debf99127_86
                                        value_89 = _Cell(value_88)
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = local_t2p_l2807_c88bc5687f_73
                                        value_91 = _Cell(value_90)
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = local_t2p_l2808_bf6e59b581_80
                                        value_93 = _Cell(value_92)
                                        _stmt_stack[-1].append(value_93)
                                        def value_94():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_95 = local_t2p_l2798_e115780eee_1.get()
                                                    _stmt_stack[-1].append(value_95)
                                                    value_96 = _Cell(value_95)
                                                    _stmt_stack[-1].append(value_96)
                                                    value_97 = _Cell("scrollState")
                                                    _stmt_stack[-1].append(value_97)
                                                    value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_96, value_97)
                                                    _stmt_stack[-1].append(value_98)
                                                    value_99 = _Cell(value_98)
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = _Cell("lastTargetOffset")
                                                    _stmt_stack[-1].append(value_100)
                                                    value_101 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_99, value_100)
                                                    _stmt_stack[-1].append(value_101)
                                                    value_102 = _Cell(value_101)
                                                    _stmt_stack[-1].append(value_102)
                                                    value_103 = _roots.keep(_Vector([value_102], 1))
                                                    local_t2p_l2810_ed32808df7_103 = _roots.bind(_Cell(value_103))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_105 = _roots.keep(local_t2p_l2810_ed32808df7_103)
                                                value_106 = value_105
                                            return value_106
                                        value_107 = _roots.keep(value_94())
                                        value_108 = _Cell(value_107)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_89, value_91, value_93, value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = value_109
                                    local_t2p_l2811_8f06773cca_110 = value_110
                                    _roots.scopes[-1].append(local_t2p_l2811_8f06773cca_110)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_112 = local_t2p_l2803_0569d49b4d_9
                                    value_113 = _Cell(value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = local_t2p_l2811_8f06773cca_110
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_113, value_115)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_117 = local_t2p_l2811_8f06773cca_110
                                value_118 = value_117
                            value_119 = _roots.keep(value_118)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_120, value_122)
                        value_124 = value_123
                        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_124,))
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_126)
                        if value_127:
                            with _roots.heap.scope_context:
                                try:
                                    value_129 = 0.0
                                    value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_129,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_131)
                                value_132 = value_131
                            value_128 = value_132
                        else:
                            value_133 = local_t2p_l2803_0569d49b4d_9
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell("index")
                            _stmt_stack[-1].append(value_137)
                            value_138 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_136, value_137)
                            _stmt_stack[-1].append(value_138)
                            value_128 = value_138
                        value_72 = value_128
                    else:
                        value_139 = local_t2p_l2806_5ddb714e46_63
                        value_72 = value_139
                    value_140 = _roots.keep(value_72)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_141)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_143 = local_t2p_l2804_adede86484_18
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        with _roots.heap.scope_context:
                            try:
                                value_147 = 0.0
                                value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_147,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_149)
                            value_150 = value_149
                        value_151 = _Cell(value_150)
                        _stmt_stack[-1].append(value_151)
                        value_152 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_146, value_151)
                        value_153 = not (value_152)
                        value_154 = value_153
                        value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_154,))
                        _stmt_stack[-1].append(value_155)
                        local_t2p_l2812_10c0989933_155 = value_155
                        _roots.scopes[-1].append(local_t2p_l2812_10c0989933_155)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_157 = local_t2p_l2812_10c0989933_155
                    value_158 = _Cell(value_157)
                    _stmt_stack[-1].append(value_158)
                    value_159 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_158)
                    if value_159:
                        value_161 = local_t2p_l2798_e115780eee_1.get()
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell("range")
                        _stmt_stack[-1].append(value_163)
                        value_164 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_162, value_163)
                        _stmt_stack[-1].append(value_164)
                        value_160 = value_164
                    else:
                        value_165 = local_t2p_l2812_10c0989933_155
                        value_160 = value_165
                    value_166 = _roots.keep(value_160)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_167)
                if value_168:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_169 = _Cell("bufferSize")
                            _stmt_stack[-1].append(value_169)
                            value_170 = _Cell(False)
                            _stmt_stack[-1].append(value_170)
                            value_171 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_169, value_170)
                            _stmt_stack[-1].append(value_171)
                            local_t2p_l2813_0e06b263a7_171 = value_171
                            _roots.scopes[-1].append(local_t2p_l2813_0e06b263a7_171)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_173 = _Cell("minIndex")
                            _stmt_stack[-1].append(value_173)
                            value_174 = _Cell(False)
                            _stmt_stack[-1].append(value_174)
                            value_175 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_173, value_174)
                            _stmt_stack[-1].append(value_175)
                            local_t2p_l2814_3423e72b97_175 = value_175
                            _roots.scopes[-1].append(local_t2p_l2814_3423e72b97_175)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_177 = _Cell("maxIndex")
                            _stmt_stack[-1].append(value_177)
                            value_178 = _Cell(False)
                            _stmt_stack[-1].append(value_178)
                            value_179 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_177, value_178)
                            _stmt_stack[-1].append(value_179)
                            local_t2p_l2815_762c15c3b1_179 = value_179
                            _roots.scopes[-1].append(local_t2p_l2815_762c15c3b1_179)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_181 = local_t2p_l2813_0e06b263a7_171
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_183 = _Cell("Math")
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = _Cell(True)
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_183, value_184)
                                    _stmt_stack[-1].append(value_185)
                                    local_t2p_l2816_2b9d7cce37_185 = value_185
                                    _roots.scopes[-1].append(local_t2p_l2816_2b9d7cce37_185)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_187 = local_t2p_l2816_2b9d7cce37_185
                                    value_188 = _Cell(value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = "max"
                                    value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_189,))
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = _Cell(value_190)
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_188, value_191)
                                    _stmt_stack[-1].append(value_192)
                                    local_t2p_l2817_95189fc10e_192 = value_192
                                    _roots.scopes[-1].append(local_t2p_l2817_95189fc10e_192)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_194 = local_t2p_l2816_2b9d7cce37_185
                                    value_195 = _Cell(value_194)
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = local_t2p_l2817_95189fc10e_192
                                    value_197 = _Cell(value_196)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_195, value_197)
                                    _stmt_stack[-1].append(value_198)
                                    local_t2p_l2818_1ece93c328_198 = value_198
                                    _roots.scopes[-1].append(local_t2p_l2818_1ece93c328_198)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_200 = local_t2p_l2818_1ece93c328_198
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = local_t2p_l2816_2b9d7cce37_185
                                value_203 = _Cell(value_202)
                                _stmt_stack[-1].append(value_203)
                                value_204 = local_t2p_l2817_95189fc10e_192
                                value_205 = _Cell(value_204)
                                _stmt_stack[-1].append(value_205)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_206 = local_t2p_l2798_e115780eee_1.get()
                                        _stmt_stack[-1].append(value_206)
                                        value_207 = _Cell(value_206)
                                        _stmt_stack[-1].append(value_207)
                                        value_208 = _Cell("options")
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_207, value_208)
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = _Cell(value_209)
                                        _stmt_stack[-1].append(value_210)
                                        value_211 = _Cell("overscan")
                                        _stmt_stack[-1].append(value_211)
                                        value_212 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_210, value_211)
                                        _stmt_stack[-1].append(value_212)
                                        value_213 = _Cell(value_212)
                                        _stmt_stack[-1].append(value_213)
                                        def value_214():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_215 = _Cell("Math")
                                                    _stmt_stack[-1].append(value_215)
                                                    value_216 = _Cell(True)
                                                    _stmt_stack[-1].append(value_216)
                                                    value_217 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_215, value_216)
                                                    _stmt_stack[-1].append(value_217)
                                                    local_t2p_l2819_d2f4277c5f_217 = value_217
                                                    _roots.scopes[-1].append(local_t2p_l2819_d2f4277c5f_217)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_219 = local_t2p_l2819_d2f4277c5f_217
                                                    value_220 = _Cell(value_219)
                                                    _stmt_stack[-1].append(value_220)
                                                    value_221 = "ceil"
                                                    value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_221,))
                                                    _stmt_stack[-1].append(value_222)
                                                    value_223 = _Cell(value_222)
                                                    _stmt_stack[-1].append(value_223)
                                                    value_224 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_220, value_223)
                                                    _stmt_stack[-1].append(value_224)
                                                    local_t2p_l2820_10ff7550bc_224 = value_224
                                                    _roots.scopes[-1].append(local_t2p_l2820_10ff7550bc_224)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_226 = local_t2p_l2819_d2f4277c5f_217
                                                    value_227 = _Cell(value_226)
                                                    _stmt_stack[-1].append(value_227)
                                                    value_228 = local_t2p_l2820_10ff7550bc_224
                                                    value_229 = _Cell(value_228)
                                                    _stmt_stack[-1].append(value_229)
                                                    value_230 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_227, value_229)
                                                    _stmt_stack[-1].append(value_230)
                                                    local_t2p_l2821_4a8e970189_230 = value_230
                                                    _roots.scopes[-1].append(local_t2p_l2821_4a8e970189_230)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_232 = local_t2p_l2821_4a8e970189_230
                                                value_233 = _Cell(value_232)
                                                _stmt_stack[-1].append(value_233)
                                                value_234 = local_t2p_l2819_d2f4277c5f_217
                                                value_235 = _Cell(value_234)
                                                _stmt_stack[-1].append(value_235)
                                                value_236 = local_t2p_l2820_10ff7550bc_224
                                                value_237 = _Cell(value_236)
                                                _stmt_stack[-1].append(value_237)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_238 = local_t2p_l2798_e115780eee_1.get()
                                                        _stmt_stack[-1].append(value_238)
                                                        value_239 = _Cell(value_238)
                                                        _stmt_stack[-1].append(value_239)
                                                        value_240 = _Cell("range")
                                                        _stmt_stack[-1].append(value_240)
                                                        value_241 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_239, value_240)
                                                        _stmt_stack[-1].append(value_241)
                                                        value_242 = _Cell(value_241)
                                                        _stmt_stack[-1].append(value_242)
                                                        value_243 = _Cell("endIndex")
                                                        _stmt_stack[-1].append(value_243)
                                                        value_244 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_242, value_243)
                                                        _stmt_stack[-1].append(value_244)
                                                        value_245 = _Cell(value_244)
                                                        _stmt_stack[-1].append(value_245)
                                                        value_246 = local_t2p_l2798_e115780eee_1.get()
                                                        _stmt_stack[-1].append(value_246)
                                                        value_247 = _Cell(value_246)
                                                        _stmt_stack[-1].append(value_247)
                                                        value_248 = _Cell("range")
                                                        _stmt_stack[-1].append(value_248)
                                                        value_249 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_247, value_248)
                                                        _stmt_stack[-1].append(value_249)
                                                        value_250 = _Cell(value_249)
                                                        _stmt_stack[-1].append(value_250)
                                                        value_251 = _Cell("startIndex")
                                                        _stmt_stack[-1].append(value_251)
                                                        value_252 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_250, value_251)
                                                        _stmt_stack[-1].append(value_252)
                                                        value_253 = _Cell(value_252)
                                                        _stmt_stack[-1].append(value_253)
                                                        value_254 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSubtract_366123____852cf7ef85(state, value_245, value_253)
                                                        _stmt_stack[-1].append(value_254)
                                                        value_255 = _Cell(value_254)
                                                        _stmt_stack[-1].append(value_255)
                                                        value_256 = 2.0
                                                        value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_256,))
                                                        _stmt_stack[-1].append(value_257)
                                                        value_258 = _Cell(value_257)
                                                        _stmt_stack[-1].append(value_258)
                                                        value_259 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDivide_366596____89dbffa839(state, value_255, value_258)
                                                        _stmt_stack[-1].append(value_259)
                                                        value_260 = _Cell(value_259)
                                                        _stmt_stack[-1].append(value_260)
                                                        value_261 = _roots.keep(_Vector([value_260], 1))
                                                        local_t2p_l2822_87e959a3f5_261 = _roots.bind(_Cell(value_261))
                                                    value_263 = _roots.keep(local_t2p_l2822_87e959a3f5_261)
                                                    value_264 = value_263
                                                value_265 = _Cell(value_264)
                                                _stmt_stack[-1].append(value_265)
                                                value_266 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_233, value_235, value_237, value_265)
                                                _stmt_stack[-1].append(value_266)
                                                value_267 = value_266
                                            return value_267
                                        value_268 = _roots.keep(value_214())
                                        value_269 = _Cell(value_268)
                                        _stmt_stack[-1].append(value_269)
                                        value_270 = _roots.keep(_Vector([value_213, value_269], 2))
                                        local_t2p_l2823_0fa3890b04_270 = _roots.bind(_Cell(value_270))
                                    value_272 = _roots.keep(local_t2p_l2823_0fa3890b04_270)
                                    value_273 = value_272
                                value_274 = _Cell(value_273)
                                _stmt_stack[-1].append(value_274)
                                value_275 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_201, value_203, value_205, value_274)
                                _stmt_stack[-1].append(value_275)
                                value_276 = value_275
                            value_277 = _Cell(value_276)
                            _stmt_stack[-1].append(value_277)
                            value_278 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_182, value_277)
                        _stmt_stack.append([])
                        try:
                            value_279 = local_t2p_l2814_3423e72b97_175
                            value_280 = _Cell(value_279)
                            _stmt_stack[-1].append(value_280)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_281 = _Cell("Math")
                                    _stmt_stack[-1].append(value_281)
                                    value_282 = _Cell(True)
                                    _stmt_stack[-1].append(value_282)
                                    value_283 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_281, value_282)
                                    _stmt_stack[-1].append(value_283)
                                    local_t2p_l2824_d54d396d1b_283 = value_283
                                    _roots.scopes[-1].append(local_t2p_l2824_d54d396d1b_283)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_285 = local_t2p_l2824_d54d396d1b_283
                                    value_286 = _Cell(value_285)
                                    _stmt_stack[-1].append(value_286)
                                    value_287 = "max"
                                    value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_287,))
                                    _stmt_stack[-1].append(value_288)
                                    value_289 = _Cell(value_288)
                                    _stmt_stack[-1].append(value_289)
                                    value_290 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_286, value_289)
                                    _stmt_stack[-1].append(value_290)
                                    local_t2p_l2825_7f01bf7a72_290 = value_290
                                    _roots.scopes[-1].append(local_t2p_l2825_7f01bf7a72_290)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_292 = local_t2p_l2824_d54d396d1b_283
                                    value_293 = _Cell(value_292)
                                    _stmt_stack[-1].append(value_293)
                                    value_294 = local_t2p_l2825_7f01bf7a72_290
                                    value_295 = _Cell(value_294)
                                    _stmt_stack[-1].append(value_295)
                                    value_296 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_293, value_295)
                                    _stmt_stack[-1].append(value_296)
                                    local_t2p_l2826_4d5ee6d41e_296 = value_296
                                    _roots.scopes[-1].append(local_t2p_l2826_4d5ee6d41e_296)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_298 = local_t2p_l2826_4d5ee6d41e_296
                                value_299 = _Cell(value_298)
                                _stmt_stack[-1].append(value_299)
                                value_300 = local_t2p_l2824_d54d396d1b_283
                                value_301 = _Cell(value_300)
                                _stmt_stack[-1].append(value_301)
                                value_302 = local_t2p_l2825_7f01bf7a72_290
                                value_303 = _Cell(value_302)
                                _stmt_stack[-1].append(value_303)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_304 = 0.0
                                        value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_304,))
                                        _stmt_stack[-1].append(value_305)
                                        value_306 = _Cell(value_305)
                                        _stmt_stack[-1].append(value_306)
                                        value_307 = local_t2p_l2804_adede86484_18
                                        value_308 = _Cell(value_307)
                                        _stmt_stack[-1].append(value_308)
                                        value_309 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_308)
                                        _stmt_stack[-1].append(value_309)
                                        value_310 = _Cell(value_309)
                                        _stmt_stack[-1].append(value_310)
                                        value_311 = local_t2p_l2813_0e06b263a7_171
                                        value_312 = _Cell(value_311)
                                        _stmt_stack[-1].append(value_312)
                                        value_313 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_312)
                                        _stmt_stack[-1].append(value_313)
                                        value_314 = _Cell(value_313)
                                        _stmt_stack[-1].append(value_314)
                                        value_315 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSubtract_366123____852cf7ef85(state, value_310, value_314)
                                        _stmt_stack[-1].append(value_315)
                                        value_316 = _Cell(value_315)
                                        _stmt_stack[-1].append(value_316)
                                        value_317 = _roots.keep(_Vector([value_306, value_316], 2))
                                        local_t2p_l2827_437ffdb266_317 = _roots.bind(_Cell(value_317))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_319 = _roots.keep(local_t2p_l2827_437ffdb266_317)
                                    value_320 = value_319
                                value_321 = _Cell(value_320)
                                _stmt_stack[-1].append(value_321)
                                value_322 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_299, value_301, value_303, value_321)
                                _stmt_stack[-1].append(value_322)
                                value_323 = value_322
                            value_324 = _Cell(value_323)
                            _stmt_stack[-1].append(value_324)
                            value_325 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_280, value_324)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_326 = local_t2p_l2815_762c15c3b1_179
                            value_327 = _Cell(value_326)
                            _stmt_stack[-1].append(value_327)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_328 = _Cell("Math")
                                    _stmt_stack[-1].append(value_328)
                                    value_329 = _Cell(True)
                                    _stmt_stack[-1].append(value_329)
                                    value_330 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_328, value_329)
                                    _stmt_stack[-1].append(value_330)
                                    local_t2p_l2828_43e9d7cc39_330 = value_330
                                    _roots.scopes[-1].append(local_t2p_l2828_43e9d7cc39_330)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_332 = local_t2p_l2828_43e9d7cc39_330
                                    value_333 = _Cell(value_332)
                                    _stmt_stack[-1].append(value_333)
                                    value_334 = "min"
                                    value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_334,))
                                    _stmt_stack[-1].append(value_335)
                                    value_336 = _Cell(value_335)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_333, value_336)
                                    _stmt_stack[-1].append(value_337)
                                    local_t2p_l2829_46c3f3d9ea_337 = value_337
                                    _roots.scopes[-1].append(local_t2p_l2829_46c3f3d9ea_337)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_339 = local_t2p_l2828_43e9d7cc39_330
                                    value_340 = _Cell(value_339)
                                    _stmt_stack[-1].append(value_340)
                                    value_341 = local_t2p_l2829_46c3f3d9ea_337
                                    value_342 = _Cell(value_341)
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_340, value_342)
                                    _stmt_stack[-1].append(value_343)
                                    local_t2p_l2830_06e9b8a91d_343 = value_343
                                    _roots.scopes[-1].append(local_t2p_l2830_06e9b8a91d_343)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_345 = local_t2p_l2830_06e9b8a91d_343
                                value_346 = _Cell(value_345)
                                _stmt_stack[-1].append(value_346)
                                value_347 = local_t2p_l2828_43e9d7cc39_330
                                value_348 = _Cell(value_347)
                                _stmt_stack[-1].append(value_348)
                                value_349 = local_t2p_l2829_46c3f3d9ea_337
                                value_350 = _Cell(value_349)
                                _stmt_stack[-1].append(value_350)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_351 = local_t2p_l2798_e115780eee_1.get()
                                        _stmt_stack[-1].append(value_351)
                                        value_352 = _Cell(value_351)
                                        _stmt_stack[-1].append(value_352)
                                        value_353 = _Cell("options")
                                        _stmt_stack[-1].append(value_353)
                                        value_354 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_352, value_353)
                                        _stmt_stack[-1].append(value_354)
                                        value_355 = _Cell(value_354)
                                        _stmt_stack[-1].append(value_355)
                                        value_356 = _Cell("count")
                                        _stmt_stack[-1].append(value_356)
                                        value_357 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_355, value_356)
                                        _stmt_stack[-1].append(value_357)
                                        value_358 = _Cell(value_357)
                                        _stmt_stack[-1].append(value_358)
                                        value_359 = 1.0
                                        value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_359,))
                                        _stmt_stack[-1].append(value_360)
                                        value_361 = _Cell(value_360)
                                        _stmt_stack[-1].append(value_361)
                                        value_362 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSubtract_366123____852cf7ef85(state, value_358, value_361)
                                        _stmt_stack[-1].append(value_362)
                                        value_363 = _Cell(value_362)
                                        _stmt_stack[-1].append(value_363)
                                        value_364 = local_t2p_l2804_adede86484_18
                                        value_365 = _Cell(value_364)
                                        _stmt_stack[-1].append(value_365)
                                        value_366 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_365)
                                        _stmt_stack[-1].append(value_366)
                                        value_367 = _Cell(value_366)
                                        _stmt_stack[-1].append(value_367)
                                        value_368 = local_t2p_l2813_0e06b263a7_171
                                        value_369 = _Cell(value_368)
                                        _stmt_stack[-1].append(value_369)
                                        value_370 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_369)
                                        _stmt_stack[-1].append(value_370)
                                        value_371 = _Cell(value_370)
                                        _stmt_stack[-1].append(value_371)
                                        value_372 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_367, value_371)
                                        _stmt_stack[-1].append(value_372)
                                        value_373 = _Cell(value_372)
                                        _stmt_stack[-1].append(value_373)
                                        value_374 = _roots.keep(_Vector([value_363, value_373], 2))
                                        local_t2p_l2831_ff698e289d_374 = _roots.bind(_Cell(value_374))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_376 = _roots.keep(local_t2p_l2831_ff698e289d_374)
                                    value_377 = value_376
                                value_378 = _Cell(value_377)
                                _stmt_stack[-1].append(value_378)
                                value_379 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_346, value_348, value_350, value_378)
                                _stmt_stack[-1].append(value_379)
                                value_380 = value_379
                            value_381 = _Cell(value_380)
                            _stmt_stack[-1].append(value_381)
                            value_382 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_327, value_381)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_383 = local_t2p_l2802_7dd8cf4d89_5.get()
                                    _stmt_stack[-1].append(value_383)
                                    value_384 = _Cell(value_383)
                                    _stmt_stack[-1].append(value_384)
                                    value_385 = local_t2p_l2814_3423e72b97_175
                                    value_386 = _Cell(value_385)
                                    _stmt_stack[-1].append(value_386)
                                    value_387 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_386)
                                    _stmt_stack[-1].append(value_387)
                                    value_388 = _Cell(value_387)
                                    _stmt_stack[-1].append(value_388)
                                    value_389 = _Cell("Ge")
                                    _stmt_stack[-1].append(value_389)
                                    value_390 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_384, value_388, value_389)
                                    value_391 = value_390
                                    value_392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_391,))
                                    _stmt_stack[-1].append(value_392)
                                    local_t2p_l2832_bc805943a5_392 = value_392
                                    _roots.scopes[-1].append(local_t2p_l2832_bc805943a5_392)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_394 = local_t2p_l2832_bc805943a5_392
                                value_395 = _Cell(value_394)
                                _stmt_stack[-1].append(value_395)
                                value_396 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_395)
                                if value_396:
                                    value_398 = local_t2p_l2802_7dd8cf4d89_5.get()
                                    _stmt_stack[-1].append(value_398)
                                    value_399 = _Cell(value_398)
                                    _stmt_stack[-1].append(value_399)
                                    value_400 = local_t2p_l2815_762c15c3b1_179
                                    value_401 = _Cell(value_400)
                                    _stmt_stack[-1].append(value_401)
                                    value_402 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_401)
                                    _stmt_stack[-1].append(value_402)
                                    value_403 = _Cell(value_402)
                                    _stmt_stack[-1].append(value_403)
                                    value_404 = _Cell("Le")
                                    _stmt_stack[-1].append(value_404)
                                    value_405 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_399, value_403, value_404)
                                    value_406 = value_405
                                    value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_406,))
                                    _stmt_stack[-1].append(value_407)
                                    value_397 = value_407
                                else:
                                    value_408 = local_t2p_l2832_bc805943a5_392
                                    value_397 = value_408
                                value_409 = _roots.keep(value_397)
                            _roots.operands[0].append(value_409)
                            return value_409
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            try:
                value_410 = True
                value_411 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_410,))
                _roots.operands[0].append(value_411)
                return value_411
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_412 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_412)
                return value_412
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_23308____370fba7b46 = False
def fn_chunk_react_virtual_mjs_t2p_fn_23308____370fba7b46(state, local_t2p_l3106_0b7e172603_0, local_t2p_l3107_3d5b985799_1, local_t2p_l3108_67448000dc_2, local_t2p_l3109_29bdcc360c_3, local_t2p_l3110_03467bd73a_4, local_t2p_l3111_24f8cf993e_5, local_t2p_l3112_0f9e52150b_6, local_t2p_l3113_ef9a7a62f9_7):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_23308____370fba7b46"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_23308____370fba7b46, unit_232313f05355, unit_408a44ecdc23, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_aeda36f2ade4, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_23308____370fba7b46:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_3 as unit_aeda36f2ade4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_23308____370fba7b46 = True
    with state._heap.frame(state, (local_t2p_l3106_0b7e172603_0, local_t2p_l3107_3d5b985799_1, local_t2p_l3108_67448000dc_2, local_t2p_l3109_29bdcc360c_3, local_t2p_l3110_03467bd73a_4, local_t2p_l3111_24f8cf993e_5, local_t2p_l3112_0f9e52150b_6, local_t2p_l3113_ef9a7a62f9_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("measurements")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l3114_2b5dd8e47c_11 = value_11
                _roots.scopes[-1].append(local_t2p_l3114_2b5dd8e47c_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("flat")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l3115_b7f9135b16_15 = value_15
                _roots.scopes[-1].append(local_t2p_l3115_b7f9135b16_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("useFlat")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l3116_c5b73a65bf_19 = value_19
                _roots.scopes[-1].append(local_t2p_l3116_c5b73a65bf_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l3114_2b5dd8e47c_11
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    try:
                        value_23 = local_t2p_l3107_3d5b985799_1.get()
                        local_t2p_l3117_5fc5e3bfd6_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l3117_5fc5e3bfd6_23)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l3117_5fc5e3bfd6_23
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = "getMeasurements"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l3118_3b84a237d3_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l3118_3b84a237d3_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l3117_5fc5e3bfd6_23
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l3118_3b84a237d3_30
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l3119_29b6ccba9a_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l3119_29b6ccba9a_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = local_t2p_l3119_29b6ccba9a_36
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l3117_5fc5e3bfd6_23
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l3118_3b84a237d3_30
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    with _roots.heap.scope_context:
                        try:
                            value_44 = _Vector([], 0)
                            local_t2p_l3120_f328fcec97_44 = _roots.bind(_Cell(value_44))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_46 = _roots.keep(local_t2p_l3120_f328fcec97_44)
                        value_47 = value_46
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = value_49
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l3114_2b5dd8e47c_11
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("length")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = 0.0
                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_60,))
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_59, value_62)
                value_64 = value_63
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_64,))
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_66)
                if value_67:
                    try:
                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_68)
                        return value_68
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_69 = local_t2p_l3115_b7f9135b16_15
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l3107_3d5b985799_1.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("_flatMeasurements")
                _stmt_stack[-1].append(value_73)
                value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_72, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_70, value_75)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = local_t2p_l3116_c5b73a65bf_19
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_79 = local_t2p_l3107_3d5b985799_1.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell("options")
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell("lanes")
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_83, value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = 1.0
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_87,))
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_86, value_89)
                        value_91 = value_90
                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_91,))
                        _stmt_stack[-1].append(value_92)
                        local_t2p_l3121_ba47a88579_92 = value_92
                        _roots.scopes[-1].append(local_t2p_l3121_ba47a88579_92)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_94 = local_t2p_l3121_ba47a88579_92
                    value_95 = _Cell(value_94)
                    _stmt_stack[-1].append(value_95)
                    value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_95)
                    if value_96:
                        value_98 = local_t2p_l3115_b7f9135b16_15
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_101, value_103)
                        value_105 = not (value_104)
                        value_106 = value_105
                        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_106,))
                        _stmt_stack[-1].append(value_107)
                        value_97 = value_107
                    else:
                        value_108 = local_t2p_l3121_ba47a88579_92
                        value_97 = value_108
                    value_109 = _roots.keep(value_97)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_78, value_110)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_112 = local_t2p_l3108_67448000dc_2.get()
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_118 = local_t2p_l3114_2b5dd8e47c_11
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l3109_29bdcc360c_3.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_128 = 0.0
                                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_128,))
                                _stmt_stack[-1].append(value_129)
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = local_t2p_l3114_2b5dd8e47c_11
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_132)
                                _stmt_stack[-1].append(value_133)
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = _Cell("length")
                                _stmt_stack[-1].append(value_135)
                                value_136 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_134, value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = _Cell(value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = 1.0
                                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_138,))
                                _stmt_stack[-1].append(value_139)
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSubtract_366123____852cf7ef85(state, value_137, value_140)
                                _stmt_stack[-1].append(value_141)
                                value_142 = _Cell(value_141)
                                _stmt_stack[-1].append(value_142)
                                value_143 = local_t2p_l3116_c5b73a65bf_19
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_144)
                                _stmt_stack[-1].append(value_145)
                                value_146 = _Cell(value_145)
                                _stmt_stack[-1].append(value_146)
                                value_147 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_146)
                                if value_147:
                                    value_149 = _Cell("")
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell("i=>flat[i*2]")
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = _Cell(False)
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell(True)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = local_t2p_l3106_0b7e172603_0.get()
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = _Cell(value_154)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = local_t2p_l3115_b7f9135b16_15
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    def value_158(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_23565___d28d1fbf2c(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_159 = capture0.get()
                                            value_160 = _Cell(value_159)
                                            value_161 = capture1.get()
                                            value_162 = _Cell(value_161)
                                            return value_158(value_160, value_162)
                                        return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_23565___d28d1fbf2c, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_23565___d28d1fbf2c), (state, capture0, capture1,))
                                    value_163 = _roots.keep(value_158(value_155, value_157))
                                    value_164 = _Cell(value_163)
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_149, value_150, value_151, value_152, value_153, value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_148 = value_165
                                else:
                                    value_166 = _Cell("")
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_167)
                                    value_168 = _Cell("i=>notUndefined(measurements[i]).start")
                                    _stmt_stack[-1].append(value_168)
                                    value_169 = _Cell(False)
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _Cell(True)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = local_t2p_l3106_0b7e172603_0.get()
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _Cell(value_171)
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = local_t2p_l3108_67448000dc_2.get()
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = _Cell(value_173)
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = local_t2p_l3114_2b5dd8e47c_11
                                    value_176 = _Cell(value_175)
                                    _stmt_stack[-1].append(value_176)
                                    def value_177(capture0, capture1, capture2):
                                        def invoke(argument3, argument4, argument5, argument6):
                                            return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_23578___d56416f988(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                        def clone():
                                            value_178 = capture0.get()
                                            value_179 = _Cell(value_178)
                                            value_180 = capture1.get()
                                            value_181 = _Cell(value_180)
                                            value_182 = capture2.get()
                                            value_183 = _Cell(value_182)
                                            return value_177(value_179, value_181, value_183)
                                        return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_23578___d56416f988, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_23578___d56416f988), (state, capture0, capture1, capture2,))
                                    value_184 = _roots.keep(value_177(value_172, value_174, value_176))
                                    value_185 = _Cell(value_184)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_166, value_167, value_168, value_169, value_170, value_185)
                                    _stmt_stack[-1].append(value_186)
                                    value_148 = value_186
                                value_187 = _Cell(value_148)
                                _stmt_stack[-1].append(value_187)
                                value_188 = local_t2p_l3113_ef9a7a62f9_7.get()
                                _stmt_stack[-1].append(value_188)
                                value_189 = _Cell(value_188)
                                _stmt_stack[-1].append(value_189)
                                value_190 = _roots.keep(_Vector([value_130, value_142, value_187, value_189], 4))
                                local_t2p_l3122_b8f189c34b_190 = _roots.bind(_Cell(value_190))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_192 = _roots.keep(local_t2p_l3122_b8f189c34b_190)
                            value_193 = value_192
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell("findNearestBinarySearch")
                        _stmt_stack[-1].append(value_195)
                        value_196 = _Cell(True)
                        _stmt_stack[-1].append(value_196)
                        value_197 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_125, value_127, value_194, value_195, value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_121, value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = _roots.keep(_Vector([value_200], 1))
                        local_t2p_l3123_8779e9e419_201 = _roots.bind(_Cell(value_201))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_203 = _roots.keep(local_t2p_l3123_8779e9e419_201)
                    value_204 = value_203
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell("notUndefined")
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(True)
                _stmt_stack[-1].append(value_207)
                value_208 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_115, value_117, value_205, value_206, value_207)
                _stmt_stack[-1].append(value_208)
                _roots.operands[0].append(value_208)
                return value_208
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_209)
                return value_209
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_26864____13ee965b44 = False
def fn_chunk_react_virtual_mjs_t2p_fn_26864____13ee965b44(state, local_t2p_l3518_28d777ea8c_0, local_t2p_l3519_dbdc835dd2_1, local_t2p_l3520_c02420ab6d_2, local_t2p_l3521_fb1c2e12e7_3, local_t2p_l3522_5f6410ea34_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_26864____13ee965b44"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_26864____13ee965b44, unit_232313f05355, unit_30ef3e2726d9, unit_3d0c4d3b503e, unit_408a44ecdc23, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_26864____13ee965b44:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_9 as unit_30ef3e2726d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_26864____13ee965b44 = True
    with state._heap.frame(state, (local_t2p_l3518_28d777ea8c_0, local_t2p_l3519_dbdc835dd2_1, local_t2p_l3520_c02420ab6d_2, local_t2p_l3521_fb1c2e12e7_3, local_t2p_l3522_5f6410ea34_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("_a")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3523_aace615779_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3523_aace615779_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("measurements")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l3524_05413d4bbe_17 = _roots.bind(_Cell(value_17))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = _Cell("end")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l3525_593b4fd010_21 = _roots.bind(_Cell(value_21))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l3524_05413d4bbe_17.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    try:
                        value_25 = local_t2p_l3519_dbdc835dd2_1.get()
                        local_t2p_l3526_27624fa03f_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l3526_27624fa03f_25)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l3526_27624fa03f_25
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = "getMeasurements"
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_28, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l3527_7d4eef1602_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l3527_7d4eef1602_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l3526_27624fa03f_25
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l3527_7d4eef1602_32
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_35, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l3528_9cb06596b3_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l3528_9cb06596b3_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = local_t2p_l3528_9cb06596b3_38
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l3526_27624fa03f_25
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = local_t2p_l3527_7d4eef1602_32
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    with _roots.heap.scope_context:
                        try:
                            value_46 = _Vector([], 0)
                            local_t2p_l3529_5a998bea3f_46 = _roots.bind(_Cell(value_46))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_48 = _roots.keep(local_t2p_l3529_5a998bea3f_46)
                        value_49 = value_48
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_41, value_43, value_45, value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = value_51
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l3525_593b4fd010_21.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_56, value_58)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                value_60 = local_t2p_l3524_05413d4bbe_17.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("length")
                _stmt_stack[-1].append(value_64)
                value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_63, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = 0.0
                value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_67,))
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_66, value_69)
                value_71 = value_70
                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_71,))
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_73)
                if value_74:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_75 = local_t2p_l3519_dbdc835dd2_1.get()
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell("options")
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_76, value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell("paddingStart")
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_79, value_80)
                                    _stmt_stack[-1].append(value_81)
                                    local_t2p_l3530_97c4372161_81 = value_81
                                    _roots.scopes[-1].append(local_t2p_l3530_97c4372161_81)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_83 = local_t2p_l3525_593b4fd010_21.get()
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = local_t2p_l3530_97c4372161_81
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_84, value_86)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_88 = local_t2p_l3530_97c4372161_81
                                value_89 = value_88
                            value_90 = _roots.keep(value_89)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    with _roots.heap.statement_context:
                        value_91 = local_t2p_l3519_dbdc835dd2_1.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell("options")
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_92, value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell("lanes")
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_95, value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = 1.0
                        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_99,))
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_98, value_101)
                        value_103 = value_102
                        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_103,))
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_105)
                        if value_106:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_107 = _Cell("lastIdx")
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(False)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_107, value_108)
                                    _stmt_stack[-1].append(value_109)
                                    local_t2p_l3531_6901c8c4f6_109 = _roots.bind(_Cell(value_109))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_111 = _Cell("flat")
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(False)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_111, value_112)
                                    _stmt_stack[-1].append(value_113)
                                    local_t2p_l3532_2f2c2e7d45_113 = _roots.bind(_Cell(value_113))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_115 = local_t2p_l3531_6901c8c4f6_109.get()
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = local_t2p_l3524_05413d4bbe_17.get()
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell("length")
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_120, value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = 1.0
                                    value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_124,))
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSubtract_366123____852cf7ef85(state, value_123, value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_116, value_128)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_130 = local_t2p_l3532_2f2c2e7d45_113.get()
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = local_t2p_l3519_dbdc835dd2_1.get()
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell("_flatMeasurements")
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_133, value_134)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_131, value_136)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_138 = local_t2p_l3532_2f2c2e7d45_113.get()
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = _Cell(value_142)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_141, value_143)
                                    value_145 = not (value_144)
                                    value_146 = value_145
                                    value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_146,))
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_148)
                                    if value_149:
                                        def value_150():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_151 = local_t2p_l3532_2f2c2e7d45_113.get()
                                                            _stmt_stack[-1].append(value_151)
                                                            value_152 = _Cell(value_151)
                                                            _stmt_stack[-1].append(value_152)
                                                            value_153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_152)
                                                            _stmt_stack[-1].append(value_153)
                                                            value_154 = _Cell(value_153)
                                                            _stmt_stack[-1].append(value_154)
                                                            value_155 = local_t2p_l3531_6901c8c4f6_109.get()
                                                            _stmt_stack[-1].append(value_155)
                                                            value_156 = _Cell(value_155)
                                                            _stmt_stack[-1].append(value_156)
                                                            value_157 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_156)
                                                            _stmt_stack[-1].append(value_157)
                                                            value_158 = _Cell(value_157)
                                                            _stmt_stack[-1].append(value_158)
                                                            value_159 = 2.0
                                                            value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_159,))
                                                            _stmt_stack[-1].append(value_160)
                                                            value_161 = _Cell(value_160)
                                                            _stmt_stack[-1].append(value_161)
                                                            value_162 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsMultiply_366360____681992e08d(state, value_158, value_161)
                                                            _stmt_stack[-1].append(value_162)
                                                            value_163 = _Cell(value_162)
                                                            _stmt_stack[-1].append(value_163)
                                                            value_164 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_154, value_163)
                                                            _stmt_stack[-1].append(value_164)
                                                            value_165 = _Cell(value_164)
                                                            _stmt_stack[-1].append(value_165)
                                                            value_166 = local_t2p_l3532_2f2c2e7d45_113.get()
                                                            _stmt_stack[-1].append(value_166)
                                                            value_167 = _Cell(value_166)
                                                            _stmt_stack[-1].append(value_167)
                                                            value_168 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_167)
                                                            _stmt_stack[-1].append(value_168)
                                                            value_169 = _Cell(value_168)
                                                            _stmt_stack[-1].append(value_169)
                                                            value_170 = local_t2p_l3531_6901c8c4f6_109.get()
                                                            _stmt_stack[-1].append(value_170)
                                                            value_171 = _Cell(value_170)
                                                            _stmt_stack[-1].append(value_171)
                                                            value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_171)
                                                            _stmt_stack[-1].append(value_172)
                                                            value_173 = _Cell(value_172)
                                                            _stmt_stack[-1].append(value_173)
                                                            value_174 = 2.0
                                                            value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_174,))
                                                            _stmt_stack[-1].append(value_175)
                                                            value_176 = _Cell(value_175)
                                                            _stmt_stack[-1].append(value_176)
                                                            value_177 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsMultiply_366360____681992e08d(state, value_173, value_176)
                                                            _stmt_stack[-1].append(value_177)
                                                            value_178 = _Cell(value_177)
                                                            _stmt_stack[-1].append(value_178)
                                                            value_179 = 1.0
                                                            value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_179,))
                                                            _stmt_stack[-1].append(value_180)
                                                            value_181 = _Cell(value_180)
                                                            _stmt_stack[-1].append(value_181)
                                                            value_182 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_178, value_181)
                                                            _stmt_stack[-1].append(value_182)
                                                            value_183 = _Cell(value_182)
                                                            _stmt_stack[-1].append(value_183)
                                                            value_184 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_169, value_183)
                                                            _stmt_stack[-1].append(value_184)
                                                            value_185 = _Cell(value_184)
                                                            _stmt_stack[-1].append(value_185)
                                                            value_186 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_165, value_185)
                                                            _stmt_stack[-1].append(value_186)
                                                            local_t2p_l3533_c798d17733_186 = value_186
                                                            _roots.scopes[-1].append(local_t2p_l3533_c798d17733_186)
                                                        with _roots.heap.statement_context:
                                                            value_188 = local_t2p_l3525_593b4fd010_21.get()
                                                            _stmt_stack[-1].append(value_188)
                                                            value_189 = _Cell(value_188)
                                                            _stmt_stack[-1].append(value_189)
                                                            value_190 = local_t2p_l3533_c798d17733_186
                                                            value_191 = _Cell(value_190)
                                                            _stmt_stack[-1].append(value_191)
                                                            value_192 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_189, value_191)
                                                        value_193 = local_t2p_l3533_c798d17733_186
                                                        value_194 = value_193
                                                    value_195 = _roots.keep(value_194)
                                        value_150()
                                    else:
                                        def value_196():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_197 = local_t2p_l3524_05413d4bbe_17.get()
                                                                                _stmt_stack[-1].append(value_197)
                                                                                value_198 = _Cell(value_197)
                                                                                _stmt_stack[-1].append(value_198)
                                                                                value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198)
                                                                                _stmt_stack[-1].append(value_199)
                                                                                value_200 = _Cell(value_199)
                                                                                _stmt_stack[-1].append(value_200)
                                                                                value_201 = local_t2p_l3531_6901c8c4f6_109.get()
                                                                                _stmt_stack[-1].append(value_201)
                                                                                value_202 = _Cell(value_201)
                                                                                _stmt_stack[-1].append(value_202)
                                                                                value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_202)
                                                                                _stmt_stack[-1].append(value_203)
                                                                                value_204 = _Cell(value_203)
                                                                                _stmt_stack[-1].append(value_204)
                                                                                value_205 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_200, value_204)
                                                                                _stmt_stack[-1].append(value_205)
                                                                                local_t2p_l3534_16c797a44f_205 = value_205
                                                                                _roots.scopes[-1].append(local_t2p_l3534_16c797a44f_205)
                                                                            with _roots.heap.statement_context:
                                                                                value_207 = local_t2p_l3523_aace615779_8.get()
                                                                                _stmt_stack[-1].append(value_207)
                                                                                value_208 = _Cell(value_207)
                                                                                _stmt_stack[-1].append(value_208)
                                                                                value_209 = local_t2p_l3534_16c797a44f_205
                                                                                value_210 = _Cell(value_209)
                                                                                _stmt_stack[-1].append(value_210)
                                                                                value_211 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_208, value_210)
                                                                            value_212 = local_t2p_l3534_16c797a44f_205
                                                                            value_213 = value_212
                                                                        value_214 = _roots.keep(value_213)
                                                                    value_215 = _Cell(value_214)
                                                                    _stmt_stack[-1].append(value_215)
                                                                    value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                    _stmt_stack[-1].append(value_216)
                                                                    value_217 = _Cell(value_216)
                                                                    _stmt_stack[-1].append(value_217)
                                                                    value_218 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_215, value_217)
                                                                    value_219 = value_218
                                                                    value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_219,))
                                                                    _stmt_stack[-1].append(value_220)
                                                                    value_221 = _Cell(value_220)
                                                                    _stmt_stack[-1].append(value_221)
                                                                    value_222 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_221)
                                                                    if value_222:
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_224 = 0.0
                                                                                value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_224,))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_226)
                                                                            value_227 = value_226
                                                                        value_223 = value_227
                                                                    else:
                                                                        value_228 = local_t2p_l3523_aace615779_8.get()
                                                                        _stmt_stack[-1].append(value_228)
                                                                        value_229 = _Cell(value_228)
                                                                        _stmt_stack[-1].append(value_229)
                                                                        value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_229)
                                                                        _stmt_stack[-1].append(value_230)
                                                                        value_231 = _Cell(value_230)
                                                                        _stmt_stack[-1].append(value_231)
                                                                        value_232 = _Cell("end")
                                                                        _stmt_stack[-1].append(value_232)
                                                                        value_233 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_231, value_232)
                                                                        _stmt_stack[-1].append(value_233)
                                                                        value_223 = value_233
                                                                    local_t2p_l3535_8cdb4e2d8a_233 = value_223
                                                                    _roots.scopes[-1].append(local_t2p_l3535_8cdb4e2d8a_233)
                                                                value_235 = local_t2p_l3535_8cdb4e2d8a_233
                                                                value_236 = value_235.tag
                                                                value_237 = value_236 == 0
                                                                value_238 = value_237
                                                                if not value_237:
                                                                    value_239 = local_t2p_l3535_8cdb4e2d8a_233
                                                                    value_240 = value_239.tag
                                                                    value_241 = value_240 == 1
                                                                    value_238 = value_241
                                                                if value_238:
                                                                    value_243 = 0.0
                                                                    value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_243,))
                                                                    _stmt_stack[-1].append(value_244)
                                                                    value_242 = value_244
                                                                else:
                                                                    value_245 = local_t2p_l3535_8cdb4e2d8a_233
                                                                    value_242 = value_245
                                                                value_246 = _roots.keep(value_242)
                                                            local_t2p_l3536_e96ab14ec1_246 = value_246
                                                            _roots.scopes[-1].append(local_t2p_l3536_e96ab14ec1_246)
                                                        with _roots.heap.statement_context:
                                                            value_248 = local_t2p_l3525_593b4fd010_21.get()
                                                            _stmt_stack[-1].append(value_248)
                                                            value_249 = _Cell(value_248)
                                                            _stmt_stack[-1].append(value_249)
                                                            value_250 = local_t2p_l3536_e96ab14ec1_246
                                                            value_251 = _Cell(value_250)
                                                            _stmt_stack[-1].append(value_251)
                                                            value_252 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_249, value_251)
                                                        value_253 = local_t2p_l3536_e96ab14ec1_246
                                                        value_254 = value_253
                                                    value_255 = _roots.keep(value_254)
                                        value_196()
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_256 = _Cell("endByLane")
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = _Cell(False)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_256, value_257)
                                    _stmt_stack[-1].append(value_258)
                                    local_t2p_l3537_4de6216c0f_258 = _roots.bind(_Cell(value_258))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_260 = _Cell("endIndex")
                                    _stmt_stack[-1].append(value_260)
                                    value_261 = _Cell(True)
                                    _stmt_stack[-1].append(value_261)
                                    value_262 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_260, value_261)
                                    _stmt_stack[-1].append(value_262)
                                    local_t2p_l3538_4638d073dd_262 = _roots.bind(_Cell(value_262))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_264 = local_t2p_l3537_4de6216c0f_258.get()
                                    _stmt_stack[-1].append(value_264)
                                    value_265 = _Cell(value_264)
                                    _stmt_stack[-1].append(value_265)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_266 = _Cell("Array")
                                            _stmt_stack[-1].append(value_266)
                                            value_267 = _Cell(True)
                                            _stmt_stack[-1].append(value_267)
                                            value_268 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_266, value_267)
                                            _stmt_stack[-1].append(value_268)
                                            value_269 = _Cell(value_268)
                                            _stmt_stack[-1].append(value_269)
                                            value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_270)
                                            value_271 = _Cell(value_270)
                                            _stmt_stack[-1].append(value_271)
                                            def value_272():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_273 = local_t2p_l3519_dbdc835dd2_1.get()
                                                        _stmt_stack[-1].append(value_273)
                                                        value_274 = _Cell(value_273)
                                                        _stmt_stack[-1].append(value_274)
                                                        value_275 = _Cell("options")
                                                        _stmt_stack[-1].append(value_275)
                                                        value_276 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_274, value_275)
                                                        _stmt_stack[-1].append(value_276)
                                                        value_277 = _Cell(value_276)
                                                        _stmt_stack[-1].append(value_277)
                                                        value_278 = _Cell("lanes")
                                                        _stmt_stack[-1].append(value_278)
                                                        value_279 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_277, value_278)
                                                        _stmt_stack[-1].append(value_279)
                                                        value_280 = _Cell(value_279)
                                                        _stmt_stack[-1].append(value_280)
                                                        value_281 = _roots.keep(_Vector([value_280], 1))
                                                        local_t2p_l3539_4b049d8197_281 = _roots.bind(_Cell(value_281))
                                                    value_283 = _roots.keep(local_t2p_l3539_4b049d8197_281)
                                                    value_284 = value_283
                                                return value_284
                                            value_285 = _roots.keep(value_272())
                                            value_286 = _Cell(value_285)
                                            _stmt_stack[-1].append(value_286)
                                            value_287 = _Cell("Array")
                                            _stmt_stack[-1].append(value_287)
                                            value_288 = _Cell(True)
                                            _stmt_stack[-1].append(value_288)
                                            value_289 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_269, value_271, value_286, value_287, value_288)
                                            _stmt_stack[-1].append(value_289)
                                            local_t2p_l3540_d838e5a9ca_289 = value_289
                                            _roots.scopes[-1].append(local_t2p_l3540_d838e5a9ca_289)
                                        _stmt_stack.append([])
                                        try:
                                            value_291 = local_t2p_l3540_d838e5a9ca_289
                                            value_292 = _Cell(value_291)
                                            _stmt_stack[-1].append(value_292)
                                            value_293 = "fill"
                                            value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_293,))
                                            _stmt_stack[-1].append(value_294)
                                            value_295 = _Cell(value_294)
                                            _stmt_stack[-1].append(value_295)
                                            value_296 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_292, value_295)
                                            _stmt_stack[-1].append(value_296)
                                            local_t2p_l3541_d0822df176_296 = value_296
                                            _roots.scopes[-1].append(local_t2p_l3541_d0822df176_296)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_298 = local_t2p_l3540_d838e5a9ca_289
                                            value_299 = _Cell(value_298)
                                            _stmt_stack[-1].append(value_299)
                                            value_300 = local_t2p_l3541_d0822df176_296
                                            value_301 = _Cell(value_300)
                                            _stmt_stack[-1].append(value_301)
                                            value_302 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_299, value_301)
                                            _stmt_stack[-1].append(value_302)
                                            local_t2p_l3542_fcfa1af462_302 = value_302
                                            _roots.scopes[-1].append(local_t2p_l3542_fcfa1af462_302)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_304 = local_t2p_l3542_fcfa1af462_302
                                        value_305 = _Cell(value_304)
                                        _stmt_stack[-1].append(value_305)
                                        value_306 = local_t2p_l3540_d838e5a9ca_289
                                        value_307 = _Cell(value_306)
                                        _stmt_stack[-1].append(value_307)
                                        value_308 = local_t2p_l3541_d0822df176_296
                                        value_309 = _Cell(value_308)
                                        _stmt_stack[-1].append(value_309)
                                        def value_310():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_311 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                    value_312 = _Cell(value_311)
                                                    value_313 = _Vector([value_312], 1)
                                                    local_t2p_l3543_ede67e72dd_313 = _roots.bind(_Cell(value_313))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_315 = _roots.keep(local_t2p_l3543_ede67e72dd_313)
                                                value_316 = value_315
                                            return value_316
                                        value_317 = _roots.keep(value_310())
                                        value_318 = _Cell(value_317)
                                        _stmt_stack[-1].append(value_318)
                                        value_319 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_305, value_307, value_309, value_318)
                                        _stmt_stack[-1].append(value_319)
                                        value_320 = value_319
                                    value_321 = _Cell(value_320)
                                    _stmt_stack[-1].append(value_321)
                                    value_322 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_265, value_321)
                                _stmt_stack.append([])
                                try:
                                    value_323 = local_t2p_l3538_4638d073dd_262.get()
                                    _stmt_stack[-1].append(value_323)
                                    value_324 = _Cell(value_323)
                                    _stmt_stack[-1].append(value_324)
                                    value_325 = local_t2p_l3524_05413d4bbe_17.get()
                                    _stmt_stack[-1].append(value_325)
                                    value_326 = _Cell(value_325)
                                    _stmt_stack[-1].append(value_326)
                                    value_327 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_326)
                                    _stmt_stack[-1].append(value_327)
                                    value_328 = _Cell(value_327)
                                    _stmt_stack[-1].append(value_328)
                                    value_329 = _Cell("length")
                                    _stmt_stack[-1].append(value_329)
                                    value_330 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_328, value_329)
                                    _stmt_stack[-1].append(value_330)
                                    value_331 = _Cell(value_330)
                                    _stmt_stack[-1].append(value_331)
                                    value_332 = 1.0
                                    value_333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_332,))
                                    _stmt_stack[-1].append(value_333)
                                    value_334 = _Cell(value_333)
                                    _stmt_stack[-1].append(value_334)
                                    value_335 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSubtract_366123____852cf7ef85(state, value_331, value_334)
                                    _stmt_stack[-1].append(value_335)
                                    value_336 = _Cell(value_335)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_324, value_336)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        with _roots.heap.statement_context:
                                            def value_338():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_339 = local_t2p_l3538_4638d073dd_262.get()
                                                        _stmt_stack[-1].append(value_339)
                                                        value_340 = _Cell(value_339)
                                                        _stmt_stack[-1].append(value_340)
                                                        value_341 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_340)
                                                        _stmt_stack[-1].append(value_341)
                                                        value_342 = _Cell(value_341)
                                                        _stmt_stack[-1].append(value_342)
                                                        value_343 = 0.0
                                                        value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_343,))
                                                        _stmt_stack[-1].append(value_344)
                                                        value_345 = _Cell(value_344)
                                                        _stmt_stack[-1].append(value_345)
                                                        value_346 = _Cell("Ge")
                                                        _stmt_stack[-1].append(value_346)
                                                        value_347 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsRelational_367211____fb2c8eb75e(state, value_342, value_345, value_346)
                                                        value_348 = value_347
                                                        value_349 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_348,))
                                                        _stmt_stack[-1].append(value_349)
                                                        local_t2p_l3544_2be246cb3f_349 = value_349
                                                        _roots.scopes[-1].append(local_t2p_l3544_2be246cb3f_349)
                                                    value_351 = local_t2p_l3544_2be246cb3f_349
                                                    value_352 = _Cell(value_351)
                                                    _stmt_stack[-1].append(value_352)
                                                    value_353 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_352)
                                                    if value_353:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_355 = local_t2p_l3537_4de6216c0f_258.get()
                                                                _stmt_stack[-1].append(value_355)
                                                                value_356 = _Cell(value_355)
                                                                _stmt_stack[-1].append(value_356)
                                                                value_357 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_356)
                                                                _stmt_stack[-1].append(value_357)
                                                                local_t2p_l3545_d4b5320335_357 = value_357
                                                                _roots.scopes[-1].append(local_t2p_l3545_d4b5320335_357)
                                                            with _roots.heap.statement_context:
                                                                value_359 = local_t2p_l3545_d4b5320335_357
                                                                value_360 = _Cell(value_359)
                                                                _stmt_stack[-1].append(value_360)
                                                                value_361 = "some"
                                                                value_362 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_361,))
                                                                _stmt_stack[-1].append(value_362)
                                                                value_363 = _Cell(value_362)
                                                                _stmt_stack[-1].append(value_363)
                                                                value_364 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_360, value_363)
                                                                _stmt_stack[-1].append(value_364)
                                                                local_t2p_l3546_2874e08891_364 = value_364
                                                                _roots.scopes[-1].append(local_t2p_l3546_2874e08891_364)
                                                            with _roots.heap.statement_context:
                                                                value_366 = local_t2p_l3545_d4b5320335_357
                                                                value_367 = _Cell(value_366)
                                                                _stmt_stack[-1].append(value_367)
                                                                value_368 = local_t2p_l3546_2874e08891_364
                                                                value_369 = _Cell(value_368)
                                                                _stmt_stack[-1].append(value_369)
                                                                value_370 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_367, value_369)
                                                                _stmt_stack[-1].append(value_370)
                                                                local_t2p_l3547_e330ba1c89_370 = value_370
                                                                _roots.scopes[-1].append(local_t2p_l3547_e330ba1c89_370)
                                                            value_372 = local_t2p_l3547_e330ba1c89_370
                                                            value_373 = _Cell(value_372)
                                                            _stmt_stack[-1].append(value_373)
                                                            value_374 = local_t2p_l3545_d4b5320335_357
                                                            value_375 = _Cell(value_374)
                                                            _stmt_stack[-1].append(value_375)
                                                            value_376 = local_t2p_l3546_2874e08891_364
                                                            value_377 = _Cell(value_376)
                                                            _stmt_stack[-1].append(value_377)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_378 = _Cell("")
                                                                    _stmt_stack[-1].append(value_378)
                                                                    value_379 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_379)
                                                                    value_380 = _Cell("val=>val===null")
                                                                    _stmt_stack[-1].append(value_380)
                                                                    value_381 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_381)
                                                                    value_382 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_382)
                                                                    value_383 = local_t2p_l3518_28d777ea8c_0.get()
                                                                    _stmt_stack[-1].append(value_383)
                                                                    value_384 = _Cell(value_383)
                                                                    _stmt_stack[-1].append(value_384)
                                                                    def value_385(capture0):
                                                                        def invoke(argument1, argument2, argument3, argument4):
                                                                            return unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_27325___76f62922cf(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                        def clone():
                                                                            value_386 = capture0.get()
                                                                            value_387 = _Cell(value_386)
                                                                            return value_385(value_387)
                                                                        return _Function(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_27325___76f62922cf, invoke, clone, state._function_code(unit_30ef3e2726d9.fn_chunk_react_virtual_mjs_t2p_call_27325___76f62922cf), (state, capture0,))
                                                                    value_388 = _roots.keep(value_385(value_384))
                                                                    value_389 = _Cell(value_388)
                                                                    _stmt_stack[-1].append(value_389)
                                                                    value_390 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_378, value_379, value_380, value_381, value_382, value_389)
                                                                    _stmt_stack[-1].append(value_390)
                                                                    value_391 = _Cell(value_390)
                                                                    _stmt_stack[-1].append(value_391)
                                                                    value_392 = _roots.keep(_Vector([value_391], 1))
                                                                    local_t2p_l3548_d73aa34c1f_392 = _roots.bind(_Cell(value_392))
                                                                value_394 = _roots.keep(local_t2p_l3548_d73aa34c1f_392)
                                                                value_395 = value_394
                                                            value_396 = _Cell(value_395)
                                                            _stmt_stack[-1].append(value_396)
                                                            value_397 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_373, value_375, value_377, value_396)
                                                            _stmt_stack[-1].append(value_397)
                                                            value_398 = value_397
                                                        value_354 = value_398
                                                    else:
                                                        value_399 = local_t2p_l3544_2be246cb3f_349
                                                        value_354 = value_399
                                                    value_400 = _roots.keep(value_354)
                                                return value_400
                                            value_401 = _roots.keep(value_338())
                                            value_402 = _Cell(value_401)
                                            _stmt_stack[-1].append(value_402)
                                            value_403 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_402)
                                            value_404 = value_403
                                        if not value_404:
                                            break
                                        try:
                                            def value_405():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_406 = _Cell("item")
                                                        _stmt_stack[-1].append(value_406)
                                                        value_407 = _Cell(False)
                                                        _stmt_stack[-1].append(value_407)
                                                        value_408 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_406, value_407)
                                                        _stmt_stack[-1].append(value_408)
                                                        local_t2p_l3549_ce3a1af4fc_408 = value_408
                                                        _roots.scopes[-1].append(local_t2p_l3549_ce3a1af4fc_408)
                                                    with _roots.heap.statement_context:
                                                        value_410 = local_t2p_l3549_ce3a1af4fc_408
                                                        value_411 = _Cell(value_410)
                                                        _stmt_stack[-1].append(value_411)
                                                        value_412 = local_t2p_l3524_05413d4bbe_17.get()
                                                        _stmt_stack[-1].append(value_412)
                                                        value_413 = _Cell(value_412)
                                                        _stmt_stack[-1].append(value_413)
                                                        value_414 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_413)
                                                        _stmt_stack[-1].append(value_414)
                                                        value_415 = _Cell(value_414)
                                                        _stmt_stack[-1].append(value_415)
                                                        value_416 = local_t2p_l3538_4638d073dd_262.get()
                                                        _stmt_stack[-1].append(value_416)
                                                        value_417 = _Cell(value_416)
                                                        _stmt_stack[-1].append(value_417)
                                                        value_418 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_417)
                                                        _stmt_stack[-1].append(value_418)
                                                        value_419 = _Cell(value_418)
                                                        _stmt_stack[-1].append(value_419)
                                                        value_420 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_415, value_419)
                                                        _stmt_stack[-1].append(value_420)
                                                        value_421 = _Cell(value_420)
                                                        _stmt_stack[-1].append(value_421)
                                                        value_422 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_411, value_421)
                                                    with _roots.heap.statement_context:
                                                        value_423 = local_t2p_l3537_4de6216c0f_258.get()
                                                        _stmt_stack[-1].append(value_423)
                                                        value_424 = _Cell(value_423)
                                                        _stmt_stack[-1].append(value_424)
                                                        value_425 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_424)
                                                        _stmt_stack[-1].append(value_425)
                                                        value_426 = _Cell(value_425)
                                                        _stmt_stack[-1].append(value_426)
                                                        value_427 = local_t2p_l3549_ce3a1af4fc_408
                                                        value_428 = _Cell(value_427)
                                                        _stmt_stack[-1].append(value_428)
                                                        value_429 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_428)
                                                        _stmt_stack[-1].append(value_429)
                                                        value_430 = _Cell(value_429)
                                                        _stmt_stack[-1].append(value_430)
                                                        value_431 = _Cell("lane")
                                                        _stmt_stack[-1].append(value_431)
                                                        value_432 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_430, value_431)
                                                        _stmt_stack[-1].append(value_432)
                                                        value_433 = _Cell(value_432)
                                                        _stmt_stack[-1].append(value_433)
                                                        value_434 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetKey_354607____529dbf8150(state, value_426, value_433)
                                                        _stmt_stack[-1].append(value_434)
                                                        value_435 = _Cell(value_434)
                                                        _stmt_stack[-1].append(value_435)
                                                        value_436 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                        _stmt_stack[-1].append(value_436)
                                                        value_437 = _Cell(value_436)
                                                        _stmt_stack[-1].append(value_437)
                                                        value_438 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_435, value_437)
                                                        value_439 = value_438
                                                        value_440 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_439,))
                                                        _stmt_stack[-1].append(value_440)
                                                        value_441 = _Cell(value_440)
                                                        _stmt_stack[-1].append(value_441)
                                                        value_442 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_441)
                                                        if value_442:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_443 = local_t2p_l3537_4de6216c0f_258.get()
                                                                        _stmt_stack[-1].append(value_443)
                                                                        value_444 = _Cell(value_443)
                                                                        _stmt_stack[-1].append(value_444)
                                                                        value_445 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_444)
                                                                        _stmt_stack[-1].append(value_445)
                                                                        local_t2p_l3550_609913fe4d_445 = value_445
                                                                        _roots.scopes[-1].append(local_t2p_l3550_609913fe4d_445)
                                                                    with _roots.heap.statement_context:
                                                                        value_447 = local_t2p_l3549_ce3a1af4fc_408
                                                                        value_448 = _Cell(value_447)
                                                                        _stmt_stack[-1].append(value_448)
                                                                        value_449 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_448)
                                                                        _stmt_stack[-1].append(value_449)
                                                                        value_450 = _Cell(value_449)
                                                                        _stmt_stack[-1].append(value_450)
                                                                        value_451 = _Cell("lane")
                                                                        _stmt_stack[-1].append(value_451)
                                                                        value_452 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_450, value_451)
                                                                        _stmt_stack[-1].append(value_452)
                                                                        local_t2p_l3551_4f9f5f909a_452 = value_452
                                                                        _roots.scopes[-1].append(local_t2p_l3551_4f9f5f909a_452)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_454 = local_t2p_l3549_ce3a1af4fc_408
                                                                            value_455 = _Cell(value_454)
                                                                            _stmt_stack[-1].append(value_455)
                                                                            value_456 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_455)
                                                                            _stmt_stack[-1].append(value_456)
                                                                            value_457 = _Cell(value_456)
                                                                            _stmt_stack[-1].append(value_457)
                                                                            value_458 = _Cell("end")
                                                                            _stmt_stack[-1].append(value_458)
                                                                            value_459 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_457, value_458)
                                                                            _stmt_stack[-1].append(value_459)
                                                                            local_t2p_l3552_4dad09ffde_459 = value_459
                                                                            _roots.scopes[-1].append(local_t2p_l3552_4dad09ffde_459)
                                                                        with _roots.heap.statement_context:
                                                                            value_461 = local_t2p_l3550_609913fe4d_445
                                                                            value_462 = _Cell(value_461)
                                                                            _stmt_stack[-1].append(value_462)
                                                                            value_463 = local_t2p_l3551_4f9f5f909a_452
                                                                            value_464 = _Cell(value_463)
                                                                            _stmt_stack[-1].append(value_464)
                                                                            value_465 = local_t2p_l3552_4dad09ffde_459
                                                                            value_466 = _Cell(value_465)
                                                                            _stmt_stack[-1].append(value_466)
                                                                            value_467 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_467)
                                                                            value_468 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSetKeyMode_350339____2fb91fc3d3(state, value_462, value_464, value_466, value_467)
                                                                        value_469 = local_t2p_l3552_4dad09ffde_459
                                                                        value_470 = value_469
                                                                    value_471 = _roots.keep(value_470)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_472 = local_t2p_l3538_4638d073dd_262.get()
                                                                _stmt_stack[-1].append(value_472)
                                                                value_473 = _Cell(value_472)
                                                                _stmt_stack[-1].append(value_473)
                                                                value_474 = _Cell("endIndex")
                                                                _stmt_stack[-1].append(value_474)
                                                                value_475 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_473, value_474)
                                                                _stmt_stack[-1].append(value_475)
                                                                value_476 = _Cell(value_475)
                                                                _stmt_stack[-1].append(value_476)
                                                                value_477 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_476)
                                                                _stmt_stack[-1].append(value_477)
                                                                local_t2p_l3553_e54d6aaa1b_477 = value_477
                                                                _roots.scopes[-1].append(local_t2p_l3553_e54d6aaa1b_477)
                                                            with _roots.heap.statement_context:
                                                                value_479 = local_t2p_l3553_e54d6aaa1b_477
                                                                value_480 = _Cell(value_479)
                                                                _stmt_stack[-1].append(value_480)
                                                                value_481 = _Cell(-1.0)
                                                                _stmt_stack[-1].append(value_481)
                                                                value_482 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_480, value_481)
                                                                _stmt_stack[-1].append(value_482)
                                                                local_t2p_l3554_884b109c2d_482 = value_482
                                                                _roots.scopes[-1].append(local_t2p_l3554_884b109c2d_482)
                                                            with _roots.heap.statement_context:
                                                                value_484 = local_t2p_l3538_4638d073dd_262.get()
                                                                _stmt_stack[-1].append(value_484)
                                                                value_485 = _Cell(value_484)
                                                                _stmt_stack[-1].append(value_485)
                                                                value_486 = local_t2p_l3554_884b109c2d_482
                                                                value_487 = _Cell(value_486)
                                                                _stmt_stack[-1].append(value_487)
                                                                value_488 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_485, value_487)
                                                            value_489 = local_t2p_l3553_e54d6aaa1b_477
                                                            value_490 = value_489
                                            value_405()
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
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        def value_491():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_492 = _Cell("Math")
                                                            _stmt_stack[-1].append(value_492)
                                                            value_493 = _Cell(True)
                                                            _stmt_stack[-1].append(value_493)
                                                            value_494 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_492, value_493)
                                                            _stmt_stack[-1].append(value_494)
                                                            local_t2p_l3555_e1c9dee67b_494 = value_494
                                                            _roots.scopes[-1].append(local_t2p_l3555_e1c9dee67b_494)
                                                        with _roots.heap.statement_context:
                                                            value_496 = local_t2p_l3555_e1c9dee67b_494
                                                            value_497 = _Cell(value_496)
                                                            _stmt_stack[-1].append(value_497)
                                                            value_498 = "max"
                                                            value_499 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_498,))
                                                            _stmt_stack[-1].append(value_499)
                                                            value_500 = _Cell(value_499)
                                                            _stmt_stack[-1].append(value_500)
                                                            value_501 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_497, value_500)
                                                            _stmt_stack[-1].append(value_501)
                                                            local_t2p_l3556_609aa072bd_501 = value_501
                                                            _roots.scopes[-1].append(local_t2p_l3556_609aa072bd_501)
                                                        with _roots.heap.statement_context:
                                                            value_503 = local_t2p_l3555_e1c9dee67b_494
                                                            value_504 = _Cell(value_503)
                                                            _stmt_stack[-1].append(value_504)
                                                            value_505 = local_t2p_l3556_609aa072bd_501
                                                            value_506 = _Cell(value_505)
                                                            _stmt_stack[-1].append(value_506)
                                                            value_507 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_504, value_506)
                                                            _stmt_stack[-1].append(value_507)
                                                            local_t2p_l3557_9f20ba3c7f_507 = value_507
                                                            _roots.scopes[-1].append(local_t2p_l3557_9f20ba3c7f_507)
                                                        value_509 = local_t2p_l3557_9f20ba3c7f_507
                                                        value_510 = _Cell(value_509)
                                                        _stmt_stack[-1].append(value_510)
                                                        value_511 = local_t2p_l3555_e1c9dee67b_494
                                                        value_512 = _Cell(value_511)
                                                        _stmt_stack[-1].append(value_512)
                                                        value_513 = local_t2p_l3556_609aa072bd_501
                                                        value_514 = _Cell(value_513)
                                                        _stmt_stack[-1].append(value_514)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_515 = _Vector([], 0)
                                                                local_t2p_l3558_f02ceb81fd_515 = _roots.bind(_Cell(value_515))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_517 = _roots.keep(local_t2p_l3558_f02ceb81fd_515)
                                                                value_518 = _Cell(value_517)
                                                                _stmt_stack[-1].append(value_518)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_519 = local_t2p_l3537_4de6216c0f_258.get()
                                                                        _stmt_stack[-1].append(value_519)
                                                                        value_520 = _Cell(value_519)
                                                                        _stmt_stack[-1].append(value_520)
                                                                        value_521 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_520)
                                                                        _stmt_stack[-1].append(value_521)
                                                                        local_t2p_l3559_ac8d23812e_521 = value_521
                                                                        _roots.scopes[-1].append(local_t2p_l3559_ac8d23812e_521)
                                                                    with _roots.heap.statement_context:
                                                                        value_523 = local_t2p_l3559_ac8d23812e_521
                                                                        value_524 = _Cell(value_523)
                                                                        _stmt_stack[-1].append(value_524)
                                                                        value_525 = "filter"
                                                                        value_526 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_525,))
                                                                        _stmt_stack[-1].append(value_526)
                                                                        value_527 = _Cell(value_526)
                                                                        _stmt_stack[-1].append(value_527)
                                                                        value_528 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_524, value_527)
                                                                        _stmt_stack[-1].append(value_528)
                                                                        local_t2p_l3560_2dabadeb34_528 = value_528
                                                                        _roots.scopes[-1].append(local_t2p_l3560_2dabadeb34_528)
                                                                    with _roots.heap.statement_context:
                                                                        value_530 = local_t2p_l3559_ac8d23812e_521
                                                                        value_531 = _Cell(value_530)
                                                                        _stmt_stack[-1].append(value_531)
                                                                        value_532 = local_t2p_l3560_2dabadeb34_528
                                                                        value_533 = _Cell(value_532)
                                                                        _stmt_stack[-1].append(value_533)
                                                                        value_534 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_531, value_533)
                                                                        _stmt_stack[-1].append(value_534)
                                                                        local_t2p_l3561_a47e64c0b1_534 = value_534
                                                                        _roots.scopes[-1].append(local_t2p_l3561_a47e64c0b1_534)
                                                                    value_536 = local_t2p_l3561_a47e64c0b1_534
                                                                    value_537 = _Cell(value_536)
                                                                    _stmt_stack[-1].append(value_537)
                                                                    value_538 = local_t2p_l3559_ac8d23812e_521
                                                                    value_539 = _Cell(value_538)
                                                                    _stmt_stack[-1].append(value_539)
                                                                    value_540 = local_t2p_l3560_2dabadeb34_528
                                                                    value_541 = _Cell(value_540)
                                                                    _stmt_stack[-1].append(value_541)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_542 = _Cell("")
                                                                            _stmt_stack[-1].append(value_542)
                                                                            value_543 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_543)
                                                                            value_544 = _Cell("val=>val!==null")
                                                                            _stmt_stack[-1].append(value_544)
                                                                            value_545 = _Cell(False)
                                                                            _stmt_stack[-1].append(value_545)
                                                                            value_546 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_546)
                                                                            value_547 = local_t2p_l3518_28d777ea8c_0.get()
                                                                            _stmt_stack[-1].append(value_547)
                                                                            value_548 = _Cell(value_547)
                                                                            _stmt_stack[-1].append(value_548)
                                                                            def value_549(capture0):
                                                                                def invoke(argument1, argument2, argument3, argument4):
                                                                                    return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_27482___5424751761(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                                def clone():
                                                                                    value_550 = capture0.get()
                                                                                    value_551 = _Cell(value_550)
                                                                                    return value_549(value_551)
                                                                                return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_27482___5424751761, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_27482___5424751761), (state, capture0,))
                                                                            value_552 = _roots.keep(value_549(value_548))
                                                                            value_553 = _Cell(value_552)
                                                                            _stmt_stack[-1].append(value_553)
                                                                            value_554 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_542, value_543, value_544, value_545, value_546, value_553)
                                                                            _stmt_stack[-1].append(value_554)
                                                                            value_555 = _Cell(value_554)
                                                                            _stmt_stack[-1].append(value_555)
                                                                            value_556 = _roots.keep(_Vector([value_555], 1))
                                                                            local_t2p_l3562_9e34bd2753_556 = _roots.bind(_Cell(value_556))
                                                                        value_558 = _roots.keep(local_t2p_l3562_9e34bd2753_556)
                                                                        value_559 = value_558
                                                                    value_560 = _Cell(value_559)
                                                                    _stmt_stack[-1].append(value_560)
                                                                    value_561 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_537, value_539, value_541, value_560)
                                                                    _stmt_stack[-1].append(value_561)
                                                                    value_562 = value_561
                                                                value_563 = _Cell(value_562)
                                                                _stmt_stack[-1].append(value_563)
                                                                value_564 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSpreadInto_288096____98a90c0f8f(state, value_518, value_563)
                                                            value_565 = _roots.keep(local_t2p_l3558_f02ceb81fd_515)
                                                            value_566 = value_565
                                                        value_567 = _Cell(value_566)
                                                        _stmt_stack[-1].append(value_567)
                                                        value_568 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_510, value_512, value_514, value_567)
                                                        _stmt_stack[-1].append(value_568)
                                                        value_569 = value_568
                                                    local_t2p_l3563_01dfb641a8_569 = value_569
                                                    _roots.scopes[-1].append(local_t2p_l3563_01dfb641a8_569)
                                                _stmt_stack.append([])
                                                try:
                                                    value_571 = local_t2p_l3525_593b4fd010_21.get()
                                                    _stmt_stack[-1].append(value_571)
                                                    value_572 = _Cell(value_571)
                                                    _stmt_stack[-1].append(value_572)
                                                    value_573 = local_t2p_l3563_01dfb641a8_569
                                                    value_574 = _Cell(value_573)
                                                    _stmt_stack[-1].append(value_574)
                                                    value_575 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_572, value_574)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_576 = local_t2p_l3563_01dfb641a8_569
                                                value_577 = value_576
                                            return value_577
                                        value_578 = _roots.keep(value_491())
                                        value_579 = value_578
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_580 = _Cell("Math")
                        _stmt_stack[-1].append(value_580)
                        value_581 = _Cell(True)
                        _stmt_stack[-1].append(value_581)
                        value_582 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_580, value_581)
                        _stmt_stack[-1].append(value_582)
                        local_t2p_l3564_6062cf8774_582 = value_582
                        _roots.scopes[-1].append(local_t2p_l3564_6062cf8774_582)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_584 = local_t2p_l3564_6062cf8774_582
                        value_585 = _Cell(value_584)
                        _stmt_stack[-1].append(value_585)
                        value_586 = "max"
                        value_587 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_586,))
                        _stmt_stack[-1].append(value_587)
                        value_588 = _Cell(value_587)
                        _stmt_stack[-1].append(value_588)
                        value_589 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_585, value_588)
                        _stmt_stack[-1].append(value_589)
                        local_t2p_l3565_edc7bc94bb_589 = value_589
                        _roots.scopes[-1].append(local_t2p_l3565_edc7bc94bb_589)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_591 = local_t2p_l3564_6062cf8774_582
                        value_592 = _Cell(value_591)
                        _stmt_stack[-1].append(value_592)
                        value_593 = local_t2p_l3565_edc7bc94bb_589
                        value_594 = _Cell(value_593)
                        _stmt_stack[-1].append(value_594)
                        value_595 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_592, value_594)
                        _stmt_stack[-1].append(value_595)
                        local_t2p_l3566_2e9f5dc92c_595 = value_595
                        _roots.scopes[-1].append(local_t2p_l3566_2e9f5dc92c_595)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_597 = local_t2p_l3566_2e9f5dc92c_595
                    value_598 = _Cell(value_597)
                    _stmt_stack[-1].append(value_598)
                    value_599 = local_t2p_l3564_6062cf8774_582
                    value_600 = _Cell(value_599)
                    _stmt_stack[-1].append(value_600)
                    value_601 = local_t2p_l3565_edc7bc94bb_589
                    value_602 = _Cell(value_601)
                    _stmt_stack[-1].append(value_602)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_603 = local_t2p_l3525_593b4fd010_21.get()
                            _stmt_stack[-1].append(value_603)
                            value_604 = _Cell(value_603)
                            _stmt_stack[-1].append(value_604)
                            value_605 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_604)
                            _stmt_stack[-1].append(value_605)
                            value_606 = _Cell(value_605)
                            _stmt_stack[-1].append(value_606)
                            value_607 = local_t2p_l3519_dbdc835dd2_1.get()
                            _stmt_stack[-1].append(value_607)
                            value_608 = _Cell(value_607)
                            _stmt_stack[-1].append(value_608)
                            value_609 = _Cell("options")
                            _stmt_stack[-1].append(value_609)
                            value_610 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_608, value_609)
                            _stmt_stack[-1].append(value_610)
                            value_611 = _Cell(value_610)
                            _stmt_stack[-1].append(value_611)
                            value_612 = _Cell("scrollMargin")
                            _stmt_stack[-1].append(value_612)
                            value_613 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_611, value_612)
                            _stmt_stack[-1].append(value_613)
                            value_614 = _Cell(value_613)
                            _stmt_stack[-1].append(value_614)
                            value_615 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsSubtract_366123____852cf7ef85(state, value_606, value_614)
                            _stmt_stack[-1].append(value_615)
                            value_616 = _Cell(value_615)
                            _stmt_stack[-1].append(value_616)
                            value_617 = local_t2p_l3519_dbdc835dd2_1.get()
                            _stmt_stack[-1].append(value_617)
                            value_618 = _Cell(value_617)
                            _stmt_stack[-1].append(value_618)
                            value_619 = _Cell("options")
                            _stmt_stack[-1].append(value_619)
                            value_620 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_618, value_619)
                            _stmt_stack[-1].append(value_620)
                            value_621 = _Cell(value_620)
                            _stmt_stack[-1].append(value_621)
                            value_622 = _Cell("paddingEnd")
                            _stmt_stack[-1].append(value_622)
                            value_623 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_621, value_622)
                            _stmt_stack[-1].append(value_623)
                            value_624 = _Cell(value_623)
                            _stmt_stack[-1].append(value_624)
                            value_625 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsAdd_364686____2f524fcd58(state, value_616, value_624)
                            _stmt_stack[-1].append(value_625)
                            value_626 = _Cell(value_625)
                            _stmt_stack[-1].append(value_626)
                            value_627 = 0.0
                            value_628 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_627,))
                            _stmt_stack[-1].append(value_628)
                            value_629 = _Cell(value_628)
                            _stmt_stack[-1].append(value_629)
                            value_630 = _roots.keep(_Vector([value_626, value_629], 2))
                            local_t2p_l3567_d118b66780_630 = _roots.bind(_Cell(value_630))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_632 = _roots.keep(local_t2p_l3567_d118b66780_630)
                        value_633 = value_632
                    value_634 = _Cell(value_633)
                    _stmt_stack[-1].append(value_634)
                    value_635 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_598, value_600, value_602, value_634)
                    _stmt_stack[-1].append(value_635)
                    value_636 = value_635
                _roots.operands[0].append(value_636)
                return value_636
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_637 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_637)
                return value_637
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
