# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_mjs_t2p_fn_3396____8b99d799b3 = False
def fn_chunk_react_mjs_t2p_fn_3396____8b99d799b3(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3, local_t2p_l143_6d81c35155_4, local_t2p_l144_afba9a0f90_5):
    "Generated function: fn_chunk_react_mjs_t2p_fn_3396____8b99d799b3"
    global _linked_fn_chunk_react_mjs_t2p_fn_3396____8b99d799b3, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_3396____8b99d799b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_3396____8b99d799b3 = True
    with state._heap.frame(state, (local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3, local_t2p_l143_6d81c35155_4, local_t2p_l144_afba9a0f90_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l139_5521bc3a57_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l144_afba9a0f90_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsGetKey_353256____a0f529bad7(state, value_10, value_12)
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
            try:
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_14)
                return value_14
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_mjs_t2p_call_1931____dc0ac35d7c = False
def fn_chunk_react_mjs_t2p_call_1931____dc0ac35d7c(state, local_t2p_l619_1075a75d17_0, local_t2p_l620_e3a4465859_1, local_t2p_l621_978a7447ec_2, local_t2p_l622_45ac3b43a3_3):
    "Generated function: fn_chunk_react_mjs_t2p_call_1931____dc0ac35d7c"
    global _linked_fn_chunk_react_mjs_t2p_call_1931____dc0ac35d7c, unit_4d89f1d7a209, unit_c6ab4ad0ba78
    if not _linked_fn_chunk_react_mjs_t2p_call_1931____dc0ac35d7c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_9 as unit_c6ab4ad0ba78
        _linked_fn_chunk_react_mjs_t2p_call_1931____dc0ac35d7c = True
    with state._heap.frame(state, (local_t2p_l619_1075a75d17_0, local_t2p_l620_e3a4465859_1, local_t2p_l621_978a7447ec_2, local_t2p_l622_45ac3b43a3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l622_45ac3b43a3_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l619_1075a75d17_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l620_e3a4465859_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l621_978a7447ec_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l622_45ac3b43a3_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101804____fb0c104eaa(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l622_45ac3b43a3_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101804____fb0c104eaa(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_fn_1931____9e44329e42(state, value_6, value_8, value_10, value_12, value_17, value_22)
                _stmt_stack[-1].append(value_23)
                _roots.operands[0].append(value_23)
                return value_23
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_mjs_t2p_fn_7217____db8ae859e0 = False
def fn_chunk_react_mjs_t2p_fn_7217____db8ae859e0(state, local_t2p_l636_6650c94c34_0, local_t2p_l637_47b830c661_1, local_t2p_l638_6444e06f1d_2, local_t2p_l639_d53044111a_3, local_t2p_l640_85f8367caa_4):
    "Generated function: fn_chunk_react_mjs_t2p_fn_7217____db8ae859e0"
    global _linked_fn_chunk_react_mjs_t2p_fn_7217____db8ae859e0, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_fn_7217____db8ae859e0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_fn_7217____db8ae859e0 = True
    with state._heap.frame(state, (local_t2p_l636_6650c94c34_0, local_t2p_l637_47b830c661_1, local_t2p_l638_6444e06f1d_2, local_t2p_l639_d53044111a_3, local_t2p_l640_85f8367caa_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("event")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l641_85da2fe7a1_8 = value_8
                _roots.scopes[-1].append(local_t2p_l641_85da2fe7a1_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = local_t2p_l641_85da2fe7a1_8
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = "object"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("window")
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(True)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, value_18, value_19)
                        value_21 = value_20
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsStrictEqual_116549____e66134da2f(state, value_17, value_23)
                        value_25 = value_24
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l642_998f1173c8_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l642_998f1173c8_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l642_998f1173c8_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_29)
                    if value_30:
                        value_32 = "function"
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("window")
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(True)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_35, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("ErrorEvent")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeof_132094____06a9a36444(state, value_41)
                        value_43 = value_42
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsStrictEqual_116549____e66134da2f(state, value_34, value_45)
                        value_47 = value_46
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
                        _stmt_stack[-1].append(value_48)
                        value_31 = value_48
                    else:
                        value_49 = local_t2p_l642_998f1173c8_26
                        value_31 = value_49
                    value_50 = _roots.keep(value_31)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_51)
                if value_52:
                    with _roots.heap.statement_context:
                        value_53 = local_t2p_l641_85da2fe7a1_8
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell("window")
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(True)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_55, value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("ErrorEvent")
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_58, value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_62 = "error"
                                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_65 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_65)
                                        local_t2p_l643_9b82357b6d_65 = value_65
                                        _roots.scopes[-1].append(local_t2p_l643_9b82357b6d_65)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_67 = local_t2p_l643_9b82357b6d_65
                                        value_68 = _Cell(value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _Cell("bubbles")
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = 0.0
                                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_70,))
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = _Cell(value_71)
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_72)
                                        value_74 = not (value_73)
                                        value_75 = value_74
                                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = _Cell(value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefine_35756____d72432e0ef(state, value_68, value_69, value_77)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_79 = local_t2p_l643_9b82357b6d_65
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = _Cell("cancelable")
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = 0.0
                                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_82,))
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = _Cell(value_83)
                                        _stmt_stack[-1].append(value_84)
                                        value_85 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_84)
                                        value_86 = not (value_85)
                                        value_87 = value_86
                                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_87,))
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = _Cell(value_88)
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefine_35756____d72432e0ef(state, value_80, value_81, value_89)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_91 = local_t2p_l643_9b82357b6d_65
                                        value_92 = _Cell(value_91)
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = _Cell("message")
                                        _stmt_stack[-1].append(value_93)
                                        def value_94():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_95 = "object"
                                                    value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                                                    _stmt_stack[-1].append(value_96)
                                                    value_97 = _Cell(value_96)
                                                    _stmt_stack[-1].append(value_97)
                                                    value_98 = local_t2p_l640_85f8367caa_4.get()
                                                    _stmt_stack[-1].append(value_98)
                                                    value_99 = _Cell(value_98)
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeof_132094____06a9a36444(state, value_99)
                                                    value_101 = value_100
                                                    value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                                                    _stmt_stack[-1].append(value_102)
                                                    value_103 = _Cell(value_102)
                                                    _stmt_stack[-1].append(value_103)
                                                    value_104 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsStrictEqual_116549____e66134da2f(state, value_97, value_103)
                                                    value_105 = value_104
                                                    value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_105,))
                                                    _stmt_stack[-1].append(value_106)
                                                    local_t2p_l644_1fb6468999_106 = _roots.bind(_Cell(value_106))
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                        try:
                                                            value_108 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_108:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_109 = local_t2p_l644_1fb6468999_106.get()
                                                                _stmt_stack[-1].append(value_109)
                                                                value_110 = _Cell(value_109)
                                                                _stmt_stack[-1].append(value_110)
                                                                value_111 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_110)
                                                                if value_111:
                                                                    with _roots.heap.statement_context:
                                                                        value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                        _stmt_stack[-1].append(value_112)
                                                                        value_113 = _Cell(value_112)
                                                                        _stmt_stack[-1].append(value_113)
                                                                        value_114 = local_t2p_l640_85f8367caa_4.get()
                                                                        _stmt_stack[-1].append(value_114)
                                                                        value_115 = _Cell(value_114)
                                                                        _stmt_stack[-1].append(value_115)
                                                                        value_116 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsStrictEqual_116549____e66134da2f(state, value_113, value_115)
                                                                        value_117 = not (value_116)
                                                                        value_118 = value_117
                                                                        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_118,))
                                                                        _stmt_stack[-1].append(value_119)
                                                                        local_t2p_l644_1fb6468999_106.value = value_119
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
                                                            with _roots.heap.statement_context:
                                                                value_120 = local_t2p_l644_1fb6468999_106.get()
                                                                _stmt_stack[-1].append(value_120)
                                                                value_121 = _Cell(value_120)
                                                                _stmt_stack[-1].append(value_121)
                                                                value_122 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_121)
                                                                if value_122:
                                                                    with _roots.heap.statement_context:
                                                                        value_123 = "string"
                                                                        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_123,))
                                                                        _stmt_stack[-1].append(value_124)
                                                                        value_125 = _Cell(value_124)
                                                                        _stmt_stack[-1].append(value_125)
                                                                        value_126 = local_t2p_l640_85f8367caa_4.get()
                                                                        _stmt_stack[-1].append(value_126)
                                                                        value_127 = _Cell(value_126)
                                                                        _stmt_stack[-1].append(value_127)
                                                                        value_128 = _Cell("message")
                                                                        _stmt_stack[-1].append(value_128)
                                                                        value_129 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_127, value_128)
                                                                        _stmt_stack[-1].append(value_129)
                                                                        value_130 = _Cell(value_129)
                                                                        _stmt_stack[-1].append(value_130)
                                                                        value_131 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeof_132094____06a9a36444(state, value_130)
                                                                        value_132 = value_131
                                                                        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                                                                        _stmt_stack[-1].append(value_133)
                                                                        value_134 = _Cell(value_133)
                                                                        _stmt_stack[-1].append(value_134)
                                                                        value_135 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsStrictEqual_116549____e66134da2f(state, value_125, value_134)
                                                                        value_136 = value_135
                                                                        value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_136,))
                                                                        _stmt_stack[-1].append(value_137)
                                                                        local_t2p_l644_1fb6468999_106.value = value_137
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
                                                value_138 = local_t2p_l644_1fb6468999_106.get()
                                                _stmt_stack[-1].append(value_138)
                                                value_139 = value_138
                                            return value_139
                                        value_140 = _roots.keep(value_94())
                                        value_141 = _Cell(value_140)
                                        _stmt_stack[-1].append(value_141)
                                        value_142 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_141)
                                        if value_142:
                                            value_144 = _Cell("String")
                                            _stmt_stack[-1].append(value_144)
                                            value_145 = _Cell(True)
                                            _stmt_stack[-1].append(value_145)
                                            value_146 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_144, value_145)
                                            _stmt_stack[-1].append(value_146)
                                            value_147 = _Cell(value_146)
                                            _stmt_stack[-1].append(value_147)
                                            value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_148)
                                            value_149 = _Cell(value_148)
                                            _stmt_stack[-1].append(value_149)
                                            def value_150():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_151 = local_t2p_l640_85f8367caa_4.get()
                                                        _stmt_stack[-1].append(value_151)
                                                        value_152 = _Cell(value_151)
                                                        _stmt_stack[-1].append(value_152)
                                                        value_153 = _Cell("message")
                                                        _stmt_stack[-1].append(value_153)
                                                        value_154 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_152, value_153)
                                                        _stmt_stack[-1].append(value_154)
                                                        value_155 = _Cell(value_154)
                                                        _stmt_stack[-1].append(value_155)
                                                        value_156 = _roots.keep(_Vector([value_155], 1))
                                                        local_t2p_l645_e74e9d1d11_156 = _roots.bind(_Cell(value_156))
                                                    value_158 = _roots.keep(local_t2p_l645_e74e9d1d11_156)
                                                    value_159 = value_158
                                                return value_159
                                            value_160 = _roots.keep(value_150())
                                            value_161 = _Cell(value_160)
                                            _stmt_stack[-1].append(value_161)
                                            value_162 = _Cell("String")
                                            _stmt_stack[-1].append(value_162)
                                            value_163 = _Cell(True)
                                            _stmt_stack[-1].append(value_163)
                                            value_164 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCallSource_90195____fc89731b6c(state, value_147, value_149, value_161, value_162, value_163)
                                            _stmt_stack[-1].append(value_164)
                                            value_143 = value_164
                                        else:
                                            value_165 = _Cell("String")
                                            _stmt_stack[-1].append(value_165)
                                            value_166 = _Cell(True)
                                            _stmt_stack[-1].append(value_166)
                                            value_167 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_165, value_166)
                                            _stmt_stack[-1].append(value_167)
                                            value_168 = _Cell(value_167)
                                            _stmt_stack[-1].append(value_168)
                                            value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_169)
                                            value_170 = _Cell(value_169)
                                            _stmt_stack[-1].append(value_170)
                                            def value_171():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_172 = local_t2p_l640_85f8367caa_4.get()
                                                        value_173 = _Cell(value_172)
                                                        value_174 = _Vector([value_173], 1)
                                                        local_t2p_l646_9f9576e58c_174 = _roots.bind(_Cell(value_174))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_176 = _roots.keep(local_t2p_l646_9f9576e58c_174)
                                                    value_177 = value_176
                                                return value_177
                                            value_178 = _roots.keep(value_171())
                                            value_179 = _Cell(value_178)
                                            _stmt_stack[-1].append(value_179)
                                            value_180 = _Cell("String")
                                            _stmt_stack[-1].append(value_180)
                                            value_181 = _Cell(True)
                                            _stmt_stack[-1].append(value_181)
                                            value_182 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCallSource_90195____fc89731b6c(state, value_168, value_170, value_179, value_180, value_181)
                                            _stmt_stack[-1].append(value_182)
                                            value_143 = value_182
                                        value_183 = _Cell(value_143)
                                        _stmt_stack[-1].append(value_183)
                                        value_184 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefine_35756____d72432e0ef(state, value_92, value_93, value_183)
                                    _stmt_stack.append([])
                                    try:
                                        value_185 = local_t2p_l643_9b82357b6d_65
                                        value_186 = _Cell(value_185)
                                        _stmt_stack[-1].append(value_186)
                                        value_187 = _Cell("error")
                                        _stmt_stack[-1].append(value_187)
                                        value_188 = local_t2p_l640_85f8367caa_4.get()
                                        _stmt_stack[-1].append(value_188)
                                        value_189 = _Cell(value_188)
                                        _stmt_stack[-1].append(value_189)
                                        value_190 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefine_35756____d72432e0ef(state, value_186, value_187, value_189)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_191 = local_t2p_l643_9b82357b6d_65
                                    value_192 = value_191
                                value_193 = _Cell(value_192)
                                _stmt_stack[-1].append(value_193)
                                value_194 = _roots.keep(_Vector([value_64, value_193], 2))
                                local_t2p_l647_f7fab69391_194 = _roots.bind(_Cell(value_194))
                            value_196 = _roots.keep(local_t2p_l647_f7fab69391_194)
                            value_197 = value_196
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsConstruct_92519____f46a11cb6e(state, value_61, value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_54, value_200)
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_202 = _Cell("window")
                                _stmt_stack[-1].append(value_202)
                                value_203 = _Cell(True)
                                _stmt_stack[-1].append(value_203)
                                value_204 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_202, value_203)
                                _stmt_stack[-1].append(value_204)
                                local_t2p_l648_ad779565a6_204 = value_204
                                _roots.scopes[-1].append(local_t2p_l648_ad779565a6_204)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_206 = local_t2p_l648_ad779565a6_204
                                value_207 = _Cell(value_206)
                                _stmt_stack[-1].append(value_207)
                                value_208 = "dispatchEvent"
                                value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_208,))
                                _stmt_stack[-1].append(value_209)
                                value_210 = _Cell(value_209)
                                _stmt_stack[-1].append(value_210)
                                value_211 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_5d48b18567(state, value_207, value_210)
                                _stmt_stack[-1].append(value_211)
                                local_t2p_l649_05842a0753_211 = value_211
                                _roots.scopes[-1].append(local_t2p_l649_05842a0753_211)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_213 = local_t2p_l648_ad779565a6_204
                                value_214 = _Cell(value_213)
                                _stmt_stack[-1].append(value_214)
                                value_215 = local_t2p_l649_05842a0753_211
                                value_216 = _Cell(value_215)
                                _stmt_stack[-1].append(value_216)
                                value_217 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39212____b105066dca(state, value_214, value_216)
                                _stmt_stack[-1].append(value_217)
                                local_t2p_l650_18d74559bc_217 = value_217
                                _roots.scopes[-1].append(local_t2p_l650_18d74559bc_217)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_219 = local_t2p_l650_18d74559bc_217
                            value_220 = _Cell(value_219)
                            _stmt_stack[-1].append(value_220)
                            value_221 = local_t2p_l648_ad779565a6_204
                            value_222 = _Cell(value_221)
                            _stmt_stack[-1].append(value_222)
                            value_223 = local_t2p_l649_05842a0753_211
                            value_224 = _Cell(value_223)
                            _stmt_stack[-1].append(value_224)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_225 = local_t2p_l641_85da2fe7a1_8
                                    value_226 = _Cell(value_225)
                                    _stmt_stack[-1].append(value_226)
                                    value_227 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_226)
                                    _stmt_stack[-1].append(value_227)
                                    value_228 = _Cell(value_227)
                                    _stmt_stack[-1].append(value_228)
                                    value_229 = _roots.keep(_Vector([value_228], 1))
                                    local_t2p_l651_34cfb1359f_229 = _roots.bind(_Cell(value_229))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_231 = _roots.keep(local_t2p_l651_34cfb1359f_229)
                                value_232 = value_231
                            value_233 = _Cell(value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_39e3bd0e37(state, value_220, value_222, value_224, value_233)
                            _stmt_stack[-1].append(value_234)
                            value_235 = value_234
                        value_236 = _Cell(value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_236)
                        value_238 = not (value_237)
                        value_239 = value_238
                        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_239,))
                        _stmt_stack[-1].append(value_240)
                        value_241 = _Cell(value_240)
                        _stmt_stack[-1].append(value_241)
                        value_242 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_241)
                        if value_242:
                            try:
                                value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _roots.operands[0].append(value_243)
                                return value_243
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
                else:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_244 = "object"
                                value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_244,))
                                _stmt_stack[-1].append(value_245)
                                value_246 = _Cell(value_245)
                                _stmt_stack[-1].append(value_246)
                                value_247 = _Cell("process")
                                _stmt_stack[-1].append(value_247)
                                value_248 = _Cell(True)
                                _stmt_stack[-1].append(value_248)
                                value_249 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, value_247, value_248)
                                value_250 = value_249
                                value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_250,))
                                _stmt_stack[-1].append(value_251)
                                value_252 = _Cell(value_251)
                                _stmt_stack[-1].append(value_252)
                                value_253 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsStrictEqual_116549____e66134da2f(state, value_246, value_252)
                                value_254 = value_253
                                value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_254,))
                                _stmt_stack[-1].append(value_255)
                                local_t2p_l652_5894f26a25_255 = value_255
                                _roots.scopes[-1].append(local_t2p_l652_5894f26a25_255)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_257 = local_t2p_l652_5894f26a25_255
                            value_258 = _Cell(value_257)
                            _stmt_stack[-1].append(value_258)
                            value_259 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_258)
                            if value_259:
                                value_261 = "function"
                                value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_261,))
                                _stmt_stack[-1].append(value_262)
                                value_263 = _Cell(value_262)
                                _stmt_stack[-1].append(value_263)
                                value_264 = _Cell("process")
                                _stmt_stack[-1].append(value_264)
                                value_265 = _Cell(True)
                                _stmt_stack[-1].append(value_265)
                                value_266 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_264, value_265)
                                _stmt_stack[-1].append(value_266)
                                value_267 = _Cell(value_266)
                                _stmt_stack[-1].append(value_267)
                                value_268 = _Cell("emit")
                                _stmt_stack[-1].append(value_268)
                                value_269 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_267, value_268)
                                _stmt_stack[-1].append(value_269)
                                value_270 = _Cell(value_269)
                                _stmt_stack[-1].append(value_270)
                                value_271 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsTypeof_132094____06a9a36444(state, value_270)
                                value_272 = value_271
                                value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_272,))
                                _stmt_stack[-1].append(value_273)
                                value_274 = _Cell(value_273)
                                _stmt_stack[-1].append(value_274)
                                value_275 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsStrictEqual_116549____e66134da2f(state, value_263, value_274)
                                value_276 = value_275
                                value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_276,))
                                _stmt_stack[-1].append(value_277)
                                value_260 = value_277
                            else:
                                value_278 = local_t2p_l652_5894f26a25_255
                                value_260 = value_278
                            value_279 = _roots.keep(value_260)
                        value_280 = _Cell(value_279)
                        _stmt_stack[-1].append(value_280)
                        value_281 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_280)
                        if value_281:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_282 = _Cell("process")
                                        _stmt_stack[-1].append(value_282)
                                        value_283 = _Cell(True)
                                        _stmt_stack[-1].append(value_283)
                                        value_284 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_282, value_283)
                                        _stmt_stack[-1].append(value_284)
                                        local_t2p_l653_07b27e793e_284 = value_284
                                        _roots.scopes[-1].append(local_t2p_l653_07b27e793e_284)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_286 = local_t2p_l653_07b27e793e_284
                                        value_287 = _Cell(value_286)
                                        _stmt_stack[-1].append(value_287)
                                        value_288 = "emit"
                                        value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_288,))
                                        _stmt_stack[-1].append(value_289)
                                        value_290 = _Cell(value_289)
                                        _stmt_stack[-1].append(value_290)
                                        value_291 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_5d48b18567(state, value_287, value_290)
                                        _stmt_stack[-1].append(value_291)
                                        local_t2p_l654_678a640f03_291 = value_291
                                        _roots.scopes[-1].append(local_t2p_l654_678a640f03_291)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_293 = local_t2p_l653_07b27e793e_284
                                        value_294 = _Cell(value_293)
                                        _stmt_stack[-1].append(value_294)
                                        value_295 = local_t2p_l654_678a640f03_291
                                        value_296 = _Cell(value_295)
                                        _stmt_stack[-1].append(value_296)
                                        value_297 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39212____b105066dca(state, value_294, value_296)
                                        _stmt_stack[-1].append(value_297)
                                        local_t2p_l655_353af15445_297 = value_297
                                        _roots.scopes[-1].append(local_t2p_l655_353af15445_297)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_299 = local_t2p_l655_353af15445_297
                                    value_300 = _Cell(value_299)
                                    _stmt_stack[-1].append(value_300)
                                    value_301 = local_t2p_l653_07b27e793e_284
                                    value_302 = _Cell(value_301)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = local_t2p_l654_678a640f03_291
                                    value_304 = _Cell(value_303)
                                    _stmt_stack[-1].append(value_304)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_305 = "uncaughtException"
                                            value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_305,))
                                            value_307 = _Cell(value_306)
                                            value_308 = local_t2p_l640_85f8367caa_4.get()
                                            value_309 = _Cell(value_308)
                                            value_310 = _Vector([value_307, value_309], 2)
                                            local_t2p_l656_cd98ff9fb5_310 = _roots.bind(_Cell(value_310))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_312 = _roots.keep(local_t2p_l656_cd98ff9fb5_310)
                                        value_313 = value_312
                                    value_314 = _Cell(value_313)
                                    _stmt_stack[-1].append(value_314)
                                    value_315 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_39e3bd0e37(state, value_300, value_302, value_304, value_314)
                                    _stmt_stack[-1].append(value_315)
                                    value_316 = value_315
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _roots.operands[0].append(value_317)
                                return value_317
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_318 = _Cell("console")
                        _stmt_stack[-1].append(value_318)
                        value_319 = _Cell(True)
                        _stmt_stack[-1].append(value_319)
                        value_320 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_318, value_319)
                        _stmt_stack[-1].append(value_320)
                        local_t2p_l657_7d4f4a1a81_320 = value_320
                        _roots.scopes[-1].append(local_t2p_l657_7d4f4a1a81_320)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_322 = local_t2p_l657_7d4f4a1a81_320
                        value_323 = _Cell(value_322)
                        _stmt_stack[-1].append(value_323)
                        value_324 = "error"
                        value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_324,))
                        _stmt_stack[-1].append(value_325)
                        value_326 = _Cell(value_325)
                        _stmt_stack[-1].append(value_326)
                        value_327 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_5d48b18567(state, value_323, value_326)
                        _stmt_stack[-1].append(value_327)
                        local_t2p_l658_63d3135f75_327 = value_327
                        _roots.scopes[-1].append(local_t2p_l658_63d3135f75_327)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_329 = local_t2p_l657_7d4f4a1a81_320
                        value_330 = _Cell(value_329)
                        _stmt_stack[-1].append(value_330)
                        value_331 = local_t2p_l658_63d3135f75_327
                        value_332 = _Cell(value_331)
                        _stmt_stack[-1].append(value_332)
                        value_333 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39212____b105066dca(state, value_330, value_332)
                        _stmt_stack[-1].append(value_333)
                        local_t2p_l659_baca5b472a_333 = value_333
                        _roots.scopes[-1].append(local_t2p_l659_baca5b472a_333)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_335 = local_t2p_l659_baca5b472a_333
                    value_336 = _Cell(value_335)
                    _stmt_stack[-1].append(value_336)
                    value_337 = local_t2p_l657_7d4f4a1a81_320
                    value_338 = _Cell(value_337)
                    _stmt_stack[-1].append(value_338)
                    value_339 = local_t2p_l658_63d3135f75_327
                    value_340 = _Cell(value_339)
                    _stmt_stack[-1].append(value_340)
                    with _roots.heap.scope_context:
                        try:
                            value_341 = local_t2p_l640_85f8367caa_4.get()
                            value_342 = _Cell(value_341)
                            value_343 = _Vector([value_342], 1)
                            local_t2p_l660_4f8a1c8e3f_343 = _roots.bind(_Cell(value_343))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_345 = _roots.keep(local_t2p_l660_4f8a1c8e3f_343)
                        value_346 = value_345
                    value_347 = _Cell(value_346)
                    _stmt_stack[-1].append(value_347)
                    value_348 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_39e3bd0e37(state, value_336, value_338, value_340, value_347)
                    _stmt_stack[-1].append(value_348)
                    value_349 = value_348
            except (_Return, _Thrown) as _stmt_error:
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
                value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_350)
                return value_350
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_mjs_t2p_call_7217____1fa006a839 = False
def fn_chunk_react_mjs_t2p_call_7217____1fa006a839(state, local_t2p_l661_e945fede9b_0, local_t2p_l662_a458eb8ed8_1, local_t2p_l663_97fcd78a94_2, local_t2p_l664_0e5f0726fa_3):
    "Generated function: fn_chunk_react_mjs_t2p_call_7217____1fa006a839"
    global _linked_fn_chunk_react_mjs_t2p_call_7217____1fa006a839, unit_4d89f1d7a209
    if not _linked_fn_chunk_react_mjs_t2p_call_7217____1fa006a839:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_chunk_react_mjs_t2p_call_7217____1fa006a839 = True
    with state._heap.frame(state, (local_t2p_l661_e945fede9b_0, local_t2p_l662_a458eb8ed8_1, local_t2p_l663_97fcd78a94_2, local_t2p_l664_0e5f0726fa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l664_0e5f0726fa_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l661_e945fede9b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l662_a458eb8ed8_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l663_97fcd78a94_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l664_0e5f0726fa_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101804____fb0c104eaa(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn_chunk_react_mjs_t2p_fn_7217____db8ae859e0(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_mjs_t2p_fn_8954____c7a43cdc6a = False
def fn_chunk_react_mjs_t2p_fn_8954____c7a43cdc6a(state, local_t2p_l720_5eb1284116_0, local_t2p_l721_7cc20d5e03_1, local_t2p_l722_eadf510c11_2, local_t2p_l723_b1605f31d7_3, local_t2p_l724_f6c3da6884_4):
    "Generated function: fn_chunk_react_mjs_t2p_fn_8954____c7a43cdc6a"
    global _linked_fn_chunk_react_mjs_t2p_fn_8954____c7a43cdc6a, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_8954____c7a43cdc6a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_8954____c7a43cdc6a = True
    with state._heap.frame(state, (local_t2p_l720_5eb1284116_0, local_t2p_l721_7cc20d5e03_1, local_t2p_l722_eadf510c11_2, local_t2p_l723_b1605f31d7_3, local_t2p_l724_f6c3da6884_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_6 = local_t2p_l724_f6c3da6884_4.get()
                _roots.operands[0].append(value_6)
                return value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_7)
                return value_7
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_mjs_t2p_call_12165____fb6d7a1234 = False
def fn_chunk_react_mjs_t2p_call_12165____fb6d7a1234(state, local_t2p_l1007_cf393ce8a8_0, local_t2p_l1008_bf0a245b94_1, local_t2p_l1009_59750beb02_2, local_t2p_l1010_9d06159309_3, local_t2p_l1011_0b8148a55f_4):
    "Generated function: fn_chunk_react_mjs_t2p_call_12165____fb6d7a1234"
    global _linked_fn_chunk_react_mjs_t2p_call_12165____fb6d7a1234, unit_4d89f1d7a209, unit_535fadb75e6a
    if not _linked_fn_chunk_react_mjs_t2p_call_12165____fb6d7a1234:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_e as unit_535fadb75e6a
        _linked_fn_chunk_react_mjs_t2p_call_12165____fb6d7a1234 = True
    with state._heap.frame(state, (local_t2p_l1007_cf393ce8a8_0, local_t2p_l1008_bf0a245b94_1, local_t2p_l1009_59750beb02_2, local_t2p_l1010_9d06159309_3, local_t2p_l1011_0b8148a55f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1007_cf393ce8a8_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1011_0b8148a55f_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1008_bf0a245b94_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1009_59750beb02_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1010_9d06159309_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1011_0b8148a55f_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101804____fb0c104eaa(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_535fadb75e6a.fn_chunk_react_mjs_t2p_fn_12165____8d000575b1(state, value_7, value_9, value_11, value_13, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_mjs_t2p_call_12486____1ffaa8dce8 = False
def fn_chunk_react_mjs_t2p_call_12486____1ffaa8dce8(state, local_t2p_l1055_c754651b30_0, local_t2p_l1056_07a6cac437_1, local_t2p_l1057_38a370793d_2, local_t2p_l1058_45c2ad1b1e_3, local_t2p_l1059_28710943fe_4):
    "Generated function: fn_chunk_react_mjs_t2p_call_12486____1ffaa8dce8"
    global _linked_fn_chunk_react_mjs_t2p_call_12486____1ffaa8dce8, unit_448534836553, unit_4d89f1d7a209
    if not _linked_fn_chunk_react_mjs_t2p_call_12486____1ffaa8dce8:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_5 as unit_448534836553
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_chunk_react_mjs_t2p_call_12486____1ffaa8dce8 = True
    with state._heap.frame(state, (local_t2p_l1055_c754651b30_0, local_t2p_l1056_07a6cac437_1, local_t2p_l1057_38a370793d_2, local_t2p_l1058_45c2ad1b1e_3, local_t2p_l1059_28710943fe_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1055_c754651b30_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1059_28710943fe_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1056_07a6cac437_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1057_38a370793d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1058_45c2ad1b1e_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1059_28710943fe_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101804____fb0c104eaa(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_448534836553.fn_chunk_react_mjs_t2p_fn_12486____250dff92e8(state, value_7, value_9, value_11, value_13, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_mjs_t2p_call_13226____74b524c9c5 = False
def fn_chunk_react_mjs_t2p_call_13226____74b524c9c5(state, local_t2p_l1173_1088a66643_0, local_t2p_l1174_300cd6e339_1, local_t2p_l1175_28e549dce9_2, local_t2p_l1176_0132ea759c_3, local_t2p_l1177_430b8f22ad_4):
    "Generated function: fn_chunk_react_mjs_t2p_call_13226____74b524c9c5"
    global _linked_fn_chunk_react_mjs_t2p_call_13226____74b524c9c5, unit_4d89f1d7a209, unit_a50ec028897b
    if not _linked_fn_chunk_react_mjs_t2p_call_13226____74b524c9c5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_a as unit_a50ec028897b
        _linked_fn_chunk_react_mjs_t2p_call_13226____74b524c9c5 = True
    with state._heap.frame(state, (local_t2p_l1173_1088a66643_0, local_t2p_l1174_300cd6e339_1, local_t2p_l1175_28e549dce9_2, local_t2p_l1176_0132ea759c_3, local_t2p_l1177_430b8f22ad_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1173_1088a66643_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1177_430b8f22ad_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1174_300cd6e339_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1175_28e549dce9_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1176_0132ea759c_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1177_430b8f22ad_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101804____fb0c104eaa(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1177_430b8f22ad_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101804____fb0c104eaa(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a50ec028897b.fn_chunk_react_mjs_t2p_fn_13226____a297bf1217(state, value_7, value_9, value_11, value_13, value_15, value_20, value_25)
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

_linked_fn_chunk_react_mjs__initialization_____669d886ae3 = False
def fn_chunk_react_mjs__initialization_____669d886ae3(state) -> None:
    "Generated function: fn_chunk_react_mjs__initialization_____669d886ae3"
    global _linked_fn_chunk_react_mjs__initialization_____669d886ae3, unit_2224c8218ad9, unit_535fadb75e6a, unit_5f1acd6a945c, unit_a0352038d6de, unit_f7fbc2355203, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs__initialization_____669d886ae3:
        from harness._translated.units.apps.web.bootstrap import chunk_react_54f301d2cb as unit_2224c8218ad9
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_e as unit_535fadb75e6a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_f as unit_a0352038d6de
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_7 as unit_f7fbc2355203
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs__initialization_____669d886ae3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_chunk_react_mjs_t2p_module_record____d611a4b3b8.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_f7fbc2355203.fn_chunk_react_mjs_t2p_module_dependencies__24252ff69a(state)
                    def clone():
                        return value_3()
                    return _Function(unit_f7fbc2355203.fn_chunk_react_mjs_t2p_module_dependencies__24252ff69a, invoke, clone, state._function_code(unit_f7fbc2355203.fn_chunk_react_mjs_t2p_module_dependencies__24252ff69a), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_a0352038d6de.fn_chunk_react_mjs_t2p_module_body____8454c83000(state)
                    def clone():
                        return value_6()
                    return _Function(unit_a0352038d6de.fn_chunk_react_mjs_t2p_module_body____8454c83000, invoke, clone, state._function_code(unit_a0352038d6de.fn_chunk_react_mjs_t2p_module_body____8454c83000), (state, ))
                value_7 = _roots.keep(value_6())
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_2, value_5, value_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = state.global_chunk_react_mjs_t2p_module_record____d611a4b3b8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_535fadb75e6a.fn_chunk_react_mjs_t2p_module_exports____798847215a(state)
                    def clone():
                        return value_12()
                    return _Function(unit_535fadb75e6a.fn_chunk_react_mjs_t2p_module_exports____798847215a, invoke, clone, state._function_code(unit_535fadb75e6a.fn_chunk_react_mjs_t2p_module_exports____798847215a), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_f7fbc2355203.fn_chunk_react_mjs_t2p_module_imports____e0d5e67e24(state)
                    def clone():
                        return value_15()
                    return _Function(unit_f7fbc2355203.fn_chunk_react_mjs_t2p_module_imports____e0d5e67e24, invoke, clone, state._function_code(unit_f7fbc2355203.fn_chunk_react_mjs_t2p_module_imports____e0d5e67e24), (state, ))
                value_16 = _roots.keep(value_15())
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_11, value_14, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_mjs_t2p_module_record___init_fbfdaa54f1 = False
def fn_chunk_react_mjs_t2p_module_record___init_fbfdaa54f1(state):
    "Generated function: fn_chunk_react_mjs_t2p_module_record___init_fbfdaa54f1"
    global _linked_fn_chunk_react_mjs_t2p_module_record___init_fbfdaa54f1, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_module_record___init_fbfdaa54f1:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_module_record___init_fbfdaa54f1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l0_f2d30b3280_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l0_f2d30b3280_1)
                    value_4 = value_3
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_5)
                _stmt_stack[-1].append(value_6)
                _roots.operands[0].append(value_6)
                return value_6
            except (_Return, _Thrown) as _stmt_error:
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
