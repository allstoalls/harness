# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_mjs_t2p_fn_2938____e5937fdc0a = False
def fn_chunk_react_mjs_t2p_fn_2938____e5937fdc0a(state, local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, local_t2p_l101_11840e347f_2, local_t2p_l102_cfdbf1cea5_3, local_t2p_l103_c6600a5705_4, local_t2p_l104_7e36effbcb_5, local_t2p_l105_94afa48e74_6, local_t2p_l106_ce297db04e_7):
    "Generated function: fn_chunk_react_mjs_t2p_fn_2938____e5937fdc0a"
    global _linked_fn_chunk_react_mjs_t2p_fn_2938____e5937fdc0a, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_fn_2938____e5937fdc0a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_fn_2938____e5937fdc0a = True
    with state._heap.frame(state, (local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, local_t2p_l101_11840e347f_2, local_t2p_l102_cfdbf1cea5_3, local_t2p_l103_c6600a5705_4, local_t2p_l104_7e36effbcb_5, local_t2p_l105_94afa48e74_6, local_t2p_l106_ce297db04e_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("refProp")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l107_4e12ac27c8_11 = value_11
                _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = local_t2p_l107_4e12ac27c8_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l107_4e12ac27c8_11
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l106_ce297db04e_7.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("ref")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_19, value_24)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_26 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l108_d9cd7b3475_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l108_d9cd7b3475_26)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_28 = local_t2p_l108_d9cd7b3475_26
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("$$typeof")
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l99_92f082e013_0.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_29, value_30, value_34)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_36 = local_t2p_l108_d9cd7b3475_26
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("type")
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l104_7e36effbcb_5.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_37, value_38, value_40)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_42 = local_t2p_l108_d9cd7b3475_26
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("key")
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l105_94afa48e74_6.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_43, value_44, value_46)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_48 = local_t2p_l108_d9cd7b3475_26
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell("ref")
                        _stmt_stack[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = 0.0
                                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_51,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_53)
                            value_54 = value_53
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l107_4e12ac27c8_11
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_55, value_59)
                        value_61 = not (value_60)
                        value_62 = value_61
                        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_64)
                        if value_65:
                            value_67 = local_t2p_l107_4e12ac27c8_11
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68)
                            _stmt_stack[-1].append(value_69)
                            value_66 = value_69
                        else:
                            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            _stmt_stack[-1].append(value_70)
                            value_66 = value_70
                        value_71 = _Cell(value_66)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_49, value_50, value_71)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_73 = local_t2p_l108_d9cd7b3475_26
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("props")
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l106_ce297db04e_7.get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_74, value_75, value_77)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_79 = local_t2p_l108_d9cd7b3475_26
                    value_80 = value_79
                _roots.operands[0].append(value_80)
                return value_80
            except (_Return, _Thrown) as _stmt_error:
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
                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_81)
                return value_81
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_mjs_t2p_call_2938____bd17c31d12 = False
def fn_chunk_react_mjs_t2p_call_2938____bd17c31d12(state, local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3, local_t2p_l113_2af19f2002_4):
    "Generated function: fn_chunk_react_mjs_t2p_call_2938____bd17c31d12"
    global _linked_fn_chunk_react_mjs_t2p_call_2938____bd17c31d12, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_mjs_t2p_call_2938____bd17c31d12:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_mjs_t2p_call_2938____bd17c31d12 = True
    with state._heap.frame(state, (local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3, local_t2p_l113_2af19f2002_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l109_9cb708f1bd_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l113_2af19f2002_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l110_ea352cdc7a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l111_90fcc95819_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l112_d2555c70f0_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l113_2af19f2002_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l113_2af19f2002_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l113_2af19f2002_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(2.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = fn_chunk_react_mjs_t2p_fn_2938____e5937fdc0a(state, value_7, value_9, value_11, value_13, value_15, value_20, value_25, value_30)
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

_linked_fn_chunk_react_mjs_t2p_fn_6628____c9aa95947b = False
def fn_chunk_react_mjs_t2p_fn_6628____c9aa95947b(state, local_t2p_l420_2323411c5e_0, local_t2p_l421_8683cd7679_1, local_t2p_l422_e0d8907585_2, local_t2p_l423_fc274b76e1_3, local_t2p_l424_7b20a309d4_4, local_t2p_l425_ecf64a3b95_5, local_t2p_l426_7af04a8f4d_6):
    "Generated function: fn_chunk_react_mjs_t2p_fn_6628____c9aa95947b"
    global _linked_fn_chunk_react_mjs_t2p_fn_6628____c9aa95947b, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_6628____c9aa95947b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_6628____c9aa95947b = True
    with state._heap.frame(state, (local_t2p_l420_2323411c5e_0, local_t2p_l421_8683cd7679_1, local_t2p_l422_e0d8907585_2, local_t2p_l423_fc274b76e1_3, local_t2p_l424_7b20a309d4_4, local_t2p_l425_ecf64a3b95_5, local_t2p_l426_7af04a8f4d_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = 0.0
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_8,))
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l420_2323411c5e_0.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("_status")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_15)
                        value_17 = value_16
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l427_7597dba74e_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l427_7597dba74e_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l427_7597dba74e_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_21)
                    if value_22:
                        value_24 = local_t2p_l427_7597dba74e_18
                        value_23 = value_24
                    else:
                        value_25 = 1.0
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsNegate_156305____a233fc5b99(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l420_2323411c5e_0.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell("_status")
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_29, value_34)
                        value_36 = value_35
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        value_23 = value_37
                    value_38 = _roots.keep(value_23)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_39)
                if value_40:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_41 = local_t2p_l420_2323411c5e_0.get()
                                        local_t2p_l428_bb839307d8_41 = value_41
                                        _roots.scopes[-1].append(local_t2p_l428_bb839307d8_41)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_43 = "_status"
                                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                                        local_t2p_l429_566fb868c4_44 = value_44
                                        _roots.scopes[-1].append(local_t2p_l429_566fb868c4_44)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        try:
                                            value_46 = 1.0
                                            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_46,))
                                            local_t2p_l430_688a88d892_47 = value_47
                                            _roots.scopes[-1].append(local_t2p_l430_688a88d892_47)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_49 = local_t2p_l428_bb839307d8_41
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = local_t2p_l429_566fb868c4_44
                                            value_52 = _Cell(value_51)
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = local_t2p_l430_688a88d892_47
                                            value_54 = _Cell(value_53)
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = _Cell(True)
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_50, value_52, value_54, value_55)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_57 = local_t2p_l430_688a88d892_47
                                        value_58 = value_57
                                    value_59 = _roots.keep(value_58)
                            except (_Return, _Thrown) as _stmt_error:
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
                                        value_60 = local_t2p_l420_2323411c5e_0.get()
                                        local_t2p_l431_a3c7a6ae7b_60 = value_60
                                        _roots.scopes[-1].append(local_t2p_l431_a3c7a6ae7b_60)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_62 = "_result"
                                        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                                        local_t2p_l432_a407c87dff_63 = value_63
                                        _roots.scopes[-1].append(local_t2p_l432_a407c87dff_63)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        try:
                                            value_65 = local_t2p_l426_7af04a8f4d_6.get()
                                            local_t2p_l433_9754cc4ce1_65 = value_65
                                            _roots.scopes[-1].append(local_t2p_l433_9754cc4ce1_65)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_67 = local_t2p_l431_a3c7a6ae7b_60
                                            value_68 = _Cell(value_67)
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = local_t2p_l432_a407c87dff_63
                                            value_70 = _Cell(value_69)
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = local_t2p_l433_9754cc4ce1_65
                                            value_72 = _Cell(value_71)
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = _Cell(True)
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_68, value_70, value_72, value_73)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_75 = local_t2p_l433_9754cc4ce1_65
                                        value_76 = value_75
                                    value_77 = _roots.keep(value_76)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_78 = 0.0
                                            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_78,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = value_80
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = local_t2p_l421_8683cd7679_1.get()
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell("status")
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_86, value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_82, value_89)
                                    value_91 = value_90
                                    value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_91,))
                                    _stmt_stack[-1].append(value_92)
                                    local_t2p_l434_82ee72bd7a_92 = value_92
                                    _roots.scopes[-1].append(local_t2p_l434_82ee72bd7a_92)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_94 = local_t2p_l434_82ee72bd7a_92
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_95)
                                if value_96:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_98():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_99 = local_t2p_l421_8683cd7679_1.get()
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = _Cell(value_99)
                                                        _stmt_stack[-1].append(value_100)
                                                        value_101 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_100)
                                                        _stmt_stack[-1].append(value_101)
                                                        local_t2p_l435_db9aa165d2_101 = value_101
                                                        _roots.scopes[-1].append(local_t2p_l435_db9aa165d2_101)
                                                    try:
                                                        value_103 = "status"
                                                        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_103,))
                                                        local_t2p_l436_f9299e6a57_104 = value_104
                                                        _roots.scopes[-1].append(local_t2p_l436_f9299e6a57_104)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_106 = "fulfilled"
                                                            value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                                                            local_t2p_l437_889804e607_107 = value_107
                                                            _roots.scopes[-1].append(local_t2p_l437_889804e607_107)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_109 = local_t2p_l435_db9aa165d2_101
                                                            value_110 = _Cell(value_109)
                                                            _stmt_stack[-1].append(value_110)
                                                            value_111 = local_t2p_l436_f9299e6a57_104
                                                            value_112 = _Cell(value_111)
                                                            _stmt_stack[-1].append(value_112)
                                                            value_113 = local_t2p_l437_889804e607_107
                                                            value_114 = _Cell(value_113)
                                                            _stmt_stack[-1].append(value_114)
                                                            value_115 = _Cell(True)
                                                            _stmt_stack[-1].append(value_115)
                                                            value_116 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_110, value_112, value_114, value_115)
                                                        value_117 = local_t2p_l437_889804e607_107
                                                        value_118 = value_117
                                                    value_119 = _roots.keep(value_118)
                                                return value_119
                                            value_120 = _roots.keep(value_98())
                                        def value_121():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_122 = local_t2p_l421_8683cd7679_1.get()
                                                    _stmt_stack[-1].append(value_122)
                                                    value_123 = _Cell(value_122)
                                                    _stmt_stack[-1].append(value_123)
                                                    value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_123)
                                                    _stmt_stack[-1].append(value_124)
                                                    local_t2p_l438_aa2616c465_124 = value_124
                                                    _roots.scopes[-1].append(local_t2p_l438_aa2616c465_124)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_126 = "value"
                                                    value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_126,))
                                                    local_t2p_l439_3c123da189_127 = value_127
                                                    _roots.scopes[-1].append(local_t2p_l439_3c123da189_127)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_129 = local_t2p_l426_7af04a8f4d_6.get()
                                                        local_t2p_l440_8d797c0d3a_129 = value_129
                                                        _roots.scopes[-1].append(local_t2p_l440_8d797c0d3a_129)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_131 = local_t2p_l438_aa2616c465_124
                                                        value_132 = _Cell(value_131)
                                                        _stmt_stack[-1].append(value_132)
                                                        value_133 = local_t2p_l439_3c123da189_127
                                                        value_134 = _Cell(value_133)
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = local_t2p_l440_8d797c0d3a_129
                                                        value_136 = _Cell(value_135)
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = _Cell(True)
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_132, value_134, value_136, value_137)
                                                    value_139 = local_t2p_l440_8d797c0d3a_129
                                                    value_140 = value_139
                                                value_141 = _roots.keep(value_140)
                                            return value_141
                                        value_142 = _roots.keep(value_121())
                                        value_143 = value_142
                                    value_97 = value_143
                                else:
                                    value_144 = local_t2p_l434_82ee72bd7a_92
                                    value_97 = value_144
                                value_145 = _roots.keep(value_97)
                            value_146 = _roots.keep(value_145)
                else:
                    pass
            try:
                value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_147)
                return value_147
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_9868____7139b59bb5 = False
def fn_chunk_react_mjs_t2p_fn_9868____7139b59bb5(state, local_t2p_l804_35ac0914a3_0, local_t2p_l805_7b21692dbc_1, local_t2p_l806_16615175a1_2, local_t2p_l807_11a7516021_3, local_t2p_l808_fcfd6368a8_4, local_t2p_l809_89e6ac0d34_5, local_t2p_l810_81e3dd0f30_6, local_t2p_l811_dbc73851c1_7, local_t2p_l812_8be75d12a9_8, local_t2p_l813_c80be2be52_9):
    "Generated function: fn_chunk_react_mjs_t2p_fn_9868____7139b59bb5"
    global _linked_fn_chunk_react_mjs_t2p_fn_9868____7139b59bb5, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e6a74994bc62, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_mjs_t2p_fn_9868____7139b59bb5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import arguments_676cb3286c as unit_e6a74994bc62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_mjs_t2p_fn_9868____7139b59bb5 = True
    with state._heap.frame(state, (local_t2p_l804_35ac0914a3_0, local_t2p_l805_7b21692dbc_1, local_t2p_l806_16615175a1_2, local_t2p_l807_11a7516021_3, local_t2p_l808_fcfd6368a8_4, local_t2p_l809_89e6ac0d34_5, local_t2p_l810_81e3dd0f30_6, local_t2p_l811_dbc73851c1_7, local_t2p_l812_8be75d12a9_8, local_t2p_l813_c80be2be52_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = _Cell("arguments")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l814_96e50a172b_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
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
                value_15 = local_t2p_l814_96e50a172b_13.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l807_11a7516021_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = _Vector([], 0)
                        local_t2p_l815_2b5c5f8886_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l815_2b5c5f8886_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_e6a74994bc62.fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885(state, value_18, value_23, value_24, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_28)
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = _Cell("props")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l816_7a38bb7514_32 = _roots.bind(_Cell(value_32))
            except (_Return, _Thrown) as _stmt_error:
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
                value_34 = local_t2p_l816_7a38bb7514_32.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_35, value_37)
            except (_Return, _Thrown) as _stmt_error:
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
                value_39 = _Cell("key")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l817_3c945fe32a_41 = _roots.bind(_Cell(value_41))
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l817_3c945fe32a_41.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_46)
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = _Cell("propName")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(True)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                local_t2p_l818_9c61db4393_50 = _roots.bind(_Cell(value_50))
            except (_Return, _Thrown) as _stmt_error:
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
                value_52 = local_t2p_l818_9c61db4393_50.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_53, value_55)
            except (_Return, _Thrown) as _stmt_error:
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
                value_57 = _Cell("childArray")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(True)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                local_t2p_l819_ac1b72ef0e_59 = _roots.bind(_Cell(value_59))
            except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l819_ac1b72ef0e_59.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_62, value_64)
            except (_Return, _Thrown) as _stmt_error:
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
                value_66 = _Cell("i")
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(True)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_66, value_67)
                _stmt_stack[-1].append(value_68)
                local_t2p_l820_155c17c366_68 = _roots.bind(_Cell(value_68))
            except (_Return, _Thrown) as _stmt_error:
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
                value_70 = local_t2p_l820_155c17c366_68.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_71, value_73)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l811_dbc73851c1_7.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_76, value_78)
                        value_80 = value_79
                        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_80,))
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l821_1fd1a58e33_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l821_1fd1a58e33_81)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_83 = local_t2p_l821_1fd1a58e33_81
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_84)
                    if value_85:
                        value_87 = local_t2p_l821_1fd1a58e33_81
                        value_86 = value_87
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_88 = 0.0
                                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_88,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_90)
                            value_91 = value_90
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = local_t2p_l811_dbc73851c1_7.get()
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_92, value_94)
                        value_96 = value_95
                        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_96,))
                        _stmt_stack[-1].append(value_97)
                        value_86 = value_97
                    value_98 = _roots.keep(value_86)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_99)
                if value_100:
                    _stmt_stack.append([])
                    try:
                        value_101 = _Cell("Error")
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(True)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_101, value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_107 = "The argument must be a React element, but you passed "
                                value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = local_t2p_l811_dbc73851c1_7.get()
                                _stmt_stack[-1].append(value_110)
                                value_111 = _Cell(value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_109, value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = "."
                                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_113, value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = _roots.keep(_Vector([value_118], 1))
                                local_t2p_l822_2e65f76d5d_119 = _roots.bind(_Cell(value_119))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_121 = _roots.keep(local_t2p_l822_2e65f76d5d_119)
                            value_122 = value_121
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell("Error")
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(True)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_104, value_106, value_123, value_124, value_125)
                        _stmt_stack[-1].append(value_126)
                        raise _Thrown("_exception_e18b50ad06c684", value_126, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_127 = local_t2p_l816_7a38bb7514_32.get()
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = local_t2p_l804_35ac0914a3_0.get()
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_135 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_135)
                                local_t2p_l823_f61a35aebc_135 = value_135
                                _roots.scopes[-1].append(local_t2p_l823_f61a35aebc_135)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_137 = local_t2p_l823_f61a35aebc_135
                            value_138 = value_137
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = local_t2p_l811_dbc73851c1_7.get()
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell("props")
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_141, value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = _roots.keep(_Vector([value_139, value_144], 2))
                        local_t2p_l824_24222d541b_145 = _roots.bind(_Cell(value_145))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_147 = _roots.keep(local_t2p_l824_24222d541b_145)
                    value_148 = value_147
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell("assign")
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(True)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_132, value_134, value_149, value_150, value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_128, value_153)
            except (_Return, _Thrown) as _stmt_error:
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
                value_155 = local_t2p_l817_3c945fe32a_41.get()
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = local_t2p_l811_dbc73851c1_7.get()
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell("key")
                _stmt_stack[-1].append(value_159)
                value_160 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_158, value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_156, value_161)
            except (_Return, _Thrown) as _stmt_error:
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
                value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = local_t2p_l812_8be75d12a9_8.get()
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_164, value_166)
                value_168 = not (value_167)
                value_169 = value_168
                value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_169,))
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_171)
                if value_172:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_173():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_174 = 0.0
                                                            value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_174,))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_176)
                                                        value_177 = value_176
                                                    value_178 = _Cell(value_177)
                                                    _stmt_stack[-1].append(value_178)
                                                    value_179 = local_t2p_l812_8be75d12a9_8.get()
                                                    _stmt_stack[-1].append(value_179)
                                                    value_180 = _Cell(value_179)
                                                    _stmt_stack[-1].append(value_180)
                                                    value_181 = _Cell("key")
                                                    _stmt_stack[-1].append(value_181)
                                                    value_182 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_180, value_181)
                                                    _stmt_stack[-1].append(value_182)
                                                    value_183 = _Cell(value_182)
                                                    _stmt_stack[-1].append(value_183)
                                                    value_184 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_178, value_183)
                                                    value_185 = not (value_184)
                                                    value_186 = value_185
                                                    value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_186,))
                                                    _stmt_stack[-1].append(value_187)
                                                    local_t2p_l825_ee2860b1a6_187 = value_187
                                                    _roots.scopes[-1].append(local_t2p_l825_ee2860b1a6_187)
                                                value_189 = local_t2p_l825_ee2860b1a6_187
                                                value_190 = _Cell(value_189)
                                                _stmt_stack[-1].append(value_190)
                                                value_191 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_190)
                                                if value_191:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_193 = ""
                                                                value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_193,))
                                                                _stmt_stack[-1].append(value_194)
                                                                value_195 = _Cell(value_194)
                                                                _stmt_stack[-1].append(value_195)
                                                                value_196 = local_t2p_l812_8be75d12a9_8.get()
                                                                _stmt_stack[-1].append(value_196)
                                                                value_197 = _Cell(value_196)
                                                                _stmt_stack[-1].append(value_197)
                                                                value_198 = _Cell("key")
                                                                _stmt_stack[-1].append(value_198)
                                                                value_199 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_197, value_198)
                                                                _stmt_stack[-1].append(value_199)
                                                                value_200 = _Cell(value_199)
                                                                _stmt_stack[-1].append(value_200)
                                                                value_201 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_195, value_200)
                                                                _stmt_stack[-1].append(value_201)
                                                                local_t2p_l826_eb84f48600_201 = value_201
                                                                _roots.scopes[-1].append(local_t2p_l826_eb84f48600_201)
                                                            with _roots.heap.statement_context:
                                                                value_203 = local_t2p_l817_3c945fe32a_41.get()
                                                                _stmt_stack[-1].append(value_203)
                                                                value_204 = _Cell(value_203)
                                                                _stmt_stack[-1].append(value_204)
                                                                value_205 = local_t2p_l826_eb84f48600_201
                                                                value_206 = _Cell(value_205)
                                                                _stmt_stack[-1].append(value_206)
                                                                value_207 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_204, value_206)
                                                            value_208 = local_t2p_l826_eb84f48600_201
                                                            value_209 = value_208
                                                        value_210 = _roots.keep(value_209)
                                                    value_192 = value_210
                                                else:
                                                    value_211 = local_t2p_l825_ee2860b1a6_187
                                                    value_192 = value_211
                                                value_212 = _roots.keep(value_192)
                                            return value_212
                                        value_213 = _roots.keep(value_173())
                                    value_214 = local_t2p_l812_8be75d12a9_8.get()
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = value_214
                                value_216 = _Cell(value_215)
                                _stmt_stack[-1].append(value_216)
                                value_217 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc(state, value_216)
                                _stmt_stack[-1].append(value_217)
                                local_t2p_l827_cb9fe9de61_217 = _roots.bind(_Cell(value_217))
                            with _roots.heap.statement_context:
                                while True:
                                    _stmt_stack.append([])
                                    try:
                                        value_219 = local_t2p_l827_cb9fe9de61_217.get()
                                        _stmt_stack[-1].append(value_219)
                                        value_220 = _Cell(value_219)
                                        _stmt_stack[-1].append(value_220)
                                        value_221 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4(state, value_220)
                                        value_222 = value_221
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_222:
                                        break
                                    try:
                                        def value_223():
                                            _stmt_stack.append([])
                                            try:
                                                value_224 = local_t2p_l818_9c61db4393_50.get()
                                                _stmt_stack[-1].append(value_224)
                                                value_225 = _Cell(value_224)
                                                _stmt_stack[-1].append(value_225)
                                                value_226 = local_t2p_l827_cb9fe9de61_217.get()
                                                _stmt_stack[-1].append(value_226)
                                                value_227 = _Cell(value_226)
                                                _stmt_stack[-1].append(value_227)
                                                value_228 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b(state, value_227)
                                                _stmt_stack[-1].append(value_228)
                                                value_229 = _Cell(value_228)
                                                _stmt_stack[-1].append(value_229)
                                                value_230 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_225, value_229)
                                            except (_Return, _Thrown) as _stmt_error:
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
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_231 = local_t2p_l805_7b21692dbc_1.get()
                                                                _stmt_stack[-1].append(value_231)
                                                                value_232 = _Cell(value_231)
                                                                _stmt_stack[-1].append(value_232)
                                                                value_233 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_232)
                                                                _stmt_stack[-1].append(value_233)
                                                                local_t2p_l828_23cbb029ff_233 = value_233
                                                                _roots.scopes[-1].append(local_t2p_l828_23cbb029ff_233)
                                                            with _roots.heap.statement_context:
                                                                value_235 = local_t2p_l828_23cbb029ff_233
                                                                value_236 = _Cell(value_235)
                                                                _stmt_stack[-1].append(value_236)
                                                                value_237 = "call"
                                                                value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_237,))
                                                                _stmt_stack[-1].append(value_238)
                                                                value_239 = _Cell(value_238)
                                                                _stmt_stack[-1].append(value_239)
                                                                value_240 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_236, value_239)
                                                                _stmt_stack[-1].append(value_240)
                                                                local_t2p_l829_99e41982d7_240 = value_240
                                                                _roots.scopes[-1].append(local_t2p_l829_99e41982d7_240)
                                                            with _roots.heap.statement_context:
                                                                value_242 = local_t2p_l828_23cbb029ff_233
                                                                value_243 = _Cell(value_242)
                                                                _stmt_stack[-1].append(value_243)
                                                                value_244 = local_t2p_l829_99e41982d7_240
                                                                value_245 = _Cell(value_244)
                                                                _stmt_stack[-1].append(value_245)
                                                                value_246 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_243, value_245)
                                                                _stmt_stack[-1].append(value_246)
                                                                local_t2p_l830_503ec3ddf1_246 = value_246
                                                                _roots.scopes[-1].append(local_t2p_l830_503ec3ddf1_246)
                                                            value_248 = local_t2p_l830_503ec3ddf1_246
                                                            value_249 = _Cell(value_248)
                                                            _stmt_stack[-1].append(value_249)
                                                            value_250 = local_t2p_l828_23cbb029ff_233
                                                            value_251 = _Cell(value_250)
                                                            _stmt_stack[-1].append(value_251)
                                                            value_252 = local_t2p_l829_99e41982d7_240
                                                            value_253 = _Cell(value_252)
                                                            _stmt_stack[-1].append(value_253)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_254 = local_t2p_l812_8be75d12a9_8.get()
                                                                    _stmt_stack[-1].append(value_254)
                                                                    value_255 = _Cell(value_254)
                                                                    _stmt_stack[-1].append(value_255)
                                                                    value_256 = local_t2p_l818_9c61db4393_50.get()
                                                                    _stmt_stack[-1].append(value_256)
                                                                    value_257 = _Cell(value_256)
                                                                    _stmt_stack[-1].append(value_257)
                                                                    value_258 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_257)
                                                                    _stmt_stack[-1].append(value_258)
                                                                    value_259 = _Cell(value_258)
                                                                    _stmt_stack[-1].append(value_259)
                                                                    value_260 = _roots.keep(_Vector([value_255, value_259], 2))
                                                                    local_t2p_l831_ccd751c3fb_260 = _roots.bind(_Cell(value_260))
                                                                value_262 = _roots.keep(local_t2p_l831_ccd751c3fb_260)
                                                                value_263 = value_262
                                                            value_264 = _Cell(value_263)
                                                            _stmt_stack[-1].append(value_264)
                                                            value_265 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_249, value_251, value_253, value_264)
                                                            _stmt_stack[-1].append(value_265)
                                                            value_266 = value_265
                                                        value_267 = _Cell(value_266)
                                                        _stmt_stack[-1].append(value_267)
                                                        value_268 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_267)
                                                        value_269 = not (value_268)
                                                        value_270 = value_269
                                                        value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_270,))
                                                        _stmt_stack[-1].append(value_271)
                                                        local_t2p_l832_11000a4a39_271 = _roots.bind(_Cell(value_271))
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_273 = True
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_273:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_274 = local_t2p_l832_11000a4a39_271.get()
                                                                    _stmt_stack[-1].append(value_274)
                                                                    value_275 = _Cell(value_274)
                                                                    _stmt_stack[-1].append(value_275)
                                                                    value_276 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_275)
                                                                    value_277 = not (value_276)
                                                                    if value_277:
                                                                        with _roots.heap.statement_context:
                                                                            value_278 = "key"
                                                                            value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_278,))
                                                                            _stmt_stack[-1].append(value_279)
                                                                            value_280 = _Cell(value_279)
                                                                            _stmt_stack[-1].append(value_280)
                                                                            value_281 = local_t2p_l818_9c61db4393_50.get()
                                                                            _stmt_stack[-1].append(value_281)
                                                                            value_282 = _Cell(value_281)
                                                                            _stmt_stack[-1].append(value_282)
                                                                            value_283 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_282)
                                                                            _stmt_stack[-1].append(value_283)
                                                                            value_284 = _Cell(value_283)
                                                                            _stmt_stack[-1].append(value_284)
                                                                            value_285 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_280, value_284)
                                                                            value_286 = value_285
                                                                            value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_286,))
                                                                            _stmt_stack[-1].append(value_287)
                                                                            local_t2p_l832_11000a4a39_271.value = value_287
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_288 = local_t2p_l832_11000a4a39_271.get()
                                                                    _stmt_stack[-1].append(value_288)
                                                                    value_289 = _Cell(value_288)
                                                                    _stmt_stack[-1].append(value_289)
                                                                    value_290 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_289)
                                                                    value_291 = not (value_290)
                                                                    if value_291:
                                                                        with _roots.heap.statement_context:
                                                                            value_292 = "__self"
                                                                            value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_292,))
                                                                            _stmt_stack[-1].append(value_293)
                                                                            value_294 = _Cell(value_293)
                                                                            _stmt_stack[-1].append(value_294)
                                                                            value_295 = local_t2p_l818_9c61db4393_50.get()
                                                                            _stmt_stack[-1].append(value_295)
                                                                            value_296 = _Cell(value_295)
                                                                            _stmt_stack[-1].append(value_296)
                                                                            value_297 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_296)
                                                                            _stmt_stack[-1].append(value_297)
                                                                            value_298 = _Cell(value_297)
                                                                            _stmt_stack[-1].append(value_298)
                                                                            value_299 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_294, value_298)
                                                                            value_300 = value_299
                                                                            value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_300,))
                                                                            _stmt_stack[-1].append(value_301)
                                                                            local_t2p_l832_11000a4a39_271.value = value_301
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_302 = local_t2p_l832_11000a4a39_271.get()
                                                                    _stmt_stack[-1].append(value_302)
                                                                    value_303 = _Cell(value_302)
                                                                    _stmt_stack[-1].append(value_303)
                                                                    value_304 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_303)
                                                                    value_305 = not (value_304)
                                                                    if value_305:
                                                                        with _roots.heap.statement_context:
                                                                            value_306 = "__source"
                                                                            value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_306,))
                                                                            _stmt_stack[-1].append(value_307)
                                                                            value_308 = _Cell(value_307)
                                                                            _stmt_stack[-1].append(value_308)
                                                                            value_309 = local_t2p_l818_9c61db4393_50.get()
                                                                            _stmt_stack[-1].append(value_309)
                                                                            value_310 = _Cell(value_309)
                                                                            _stmt_stack[-1].append(value_310)
                                                                            value_311 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_310)
                                                                            _stmt_stack[-1].append(value_311)
                                                                            value_312 = _Cell(value_311)
                                                                            _stmt_stack[-1].append(value_312)
                                                                            value_313 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_308, value_312)
                                                                            value_314 = value_313
                                                                            value_315 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_314,))
                                                                            _stmt_stack[-1].append(value_315)
                                                                            local_t2p_l832_11000a4a39_271.value = value_315
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_316 = local_t2p_l832_11000a4a39_271.get()
                                                                    _stmt_stack[-1].append(value_316)
                                                                    value_317 = _Cell(value_316)
                                                                    _stmt_stack[-1].append(value_317)
                                                                    value_318 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_317)
                                                                    value_319 = not (value_318)
                                                                    if value_319:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_320 = "ref"
                                                                                    value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_320,))
                                                                                    _stmt_stack[-1].append(value_321)
                                                                                    value_322 = _Cell(value_321)
                                                                                    _stmt_stack[-1].append(value_322)
                                                                                    value_323 = local_t2p_l818_9c61db4393_50.get()
                                                                                    _stmt_stack[-1].append(value_323)
                                                                                    value_324 = _Cell(value_323)
                                                                                    _stmt_stack[-1].append(value_324)
                                                                                    value_325 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_324)
                                                                                    _stmt_stack[-1].append(value_325)
                                                                                    value_326 = _Cell(value_325)
                                                                                    _stmt_stack[-1].append(value_326)
                                                                                    value_327 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_322, value_326)
                                                                                    value_328 = value_327
                                                                                    value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_328,))
                                                                                    _stmt_stack[-1].append(value_329)
                                                                                    local_t2p_l833_1647a4a6e9_329 = value_329
                                                                                    _roots.scopes[-1].append(local_t2p_l833_1647a4a6e9_329)
                                                                                value_331 = local_t2p_l833_1647a4a6e9_329
                                                                                value_332 = _Cell(value_331)
                                                                                _stmt_stack[-1].append(value_332)
                                                                                value_333 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_332)
                                                                                if value_333:
                                                                                    def value_335():
                                                                                        with _roots.heap.scope_context:
                                                                                            try:
                                                                                                value_336 = 0.0
                                                                                                value_337 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_336,))
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                            _stmt_stack[-1].append(value_338)
                                                                                            value_339 = value_338
                                                                                        return value_339
                                                                                    value_340 = _roots.keep(value_335())
                                                                                    value_341 = _Cell(value_340)
                                                                                    _stmt_stack[-1].append(value_341)
                                                                                    value_342 = local_t2p_l812_8be75d12a9_8.get()
                                                                                    _stmt_stack[-1].append(value_342)
                                                                                    value_343 = _Cell(value_342)
                                                                                    _stmt_stack[-1].append(value_343)
                                                                                    value_344 = _Cell("ref")
                                                                                    _stmt_stack[-1].append(value_344)
                                                                                    value_345 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_343, value_344)
                                                                                    _stmt_stack[-1].append(value_345)
                                                                                    value_346 = _Cell(value_345)
                                                                                    _stmt_stack[-1].append(value_346)
                                                                                    value_347 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_341, value_346)
                                                                                    value_348 = value_347
                                                                                    value_349 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_348,))
                                                                                    _stmt_stack[-1].append(value_349)
                                                                                    value_334 = value_349
                                                                                else:
                                                                                    value_350 = local_t2p_l833_1647a4a6e9_329
                                                                                    value_334 = value_350
                                                                                value_351 = _roots.keep(value_334)
                                                                            local_t2p_l832_11000a4a39_271.value = value_351
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_352 = local_t2p_l832_11000a4a39_271.get()
                                                                    _stmt_stack[-1].append(value_352)
                                                                    value_353 = _Cell(value_352)
                                                                    _stmt_stack[-1].append(value_353)
                                                                    value_354 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_353)
                                                                    value_355 = not (value_354)
                                                                    if value_355:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_356 = local_t2p_l816_7a38bb7514_32.get()
                                                                                    _stmt_stack[-1].append(value_356)
                                                                                    value_357 = _Cell(value_356)
                                                                                    _stmt_stack[-1].append(value_357)
                                                                                    value_358 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_357)
                                                                                    _stmt_stack[-1].append(value_358)
                                                                                    local_t2p_l834_20f6b72b5c_358 = value_358
                                                                                    _roots.scopes[-1].append(local_t2p_l834_20f6b72b5c_358)
                                                                                with _roots.heap.statement_context:
                                                                                    value_360 = local_t2p_l818_9c61db4393_50.get()
                                                                                    _stmt_stack[-1].append(value_360)
                                                                                    value_361 = _Cell(value_360)
                                                                                    _stmt_stack[-1].append(value_361)
                                                                                    value_362 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_361)
                                                                                    _stmt_stack[-1].append(value_362)
                                                                                    local_t2p_l835_11a38ffe53_362 = value_362
                                                                                    _roots.scopes[-1].append(local_t2p_l835_11a38ffe53_362)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_364 = local_t2p_l812_8be75d12a9_8.get()
                                                                                        _stmt_stack[-1].append(value_364)
                                                                                        value_365 = _Cell(value_364)
                                                                                        _stmt_stack[-1].append(value_365)
                                                                                        value_366 = local_t2p_l818_9c61db4393_50.get()
                                                                                        _stmt_stack[-1].append(value_366)
                                                                                        value_367 = _Cell(value_366)
                                                                                        _stmt_stack[-1].append(value_367)
                                                                                        value_368 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_367)
                                                                                        _stmt_stack[-1].append(value_368)
                                                                                        value_369 = _Cell(value_368)
                                                                                        _stmt_stack[-1].append(value_369)
                                                                                        value_370 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_365, value_369)
                                                                                        _stmt_stack[-1].append(value_370)
                                                                                        local_t2p_l836_70b0063153_370 = value_370
                                                                                        _roots.scopes[-1].append(local_t2p_l836_70b0063153_370)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_372 = local_t2p_l834_20f6b72b5c_358
                                                                                        value_373 = _Cell(value_372)
                                                                                        _stmt_stack[-1].append(value_373)
                                                                                        value_374 = local_t2p_l835_11a38ffe53_362
                                                                                        value_375 = _Cell(value_374)
                                                                                        _stmt_stack[-1].append(value_375)
                                                                                        value_376 = local_t2p_l836_70b0063153_370
                                                                                        value_377 = _Cell(value_376)
                                                                                        _stmt_stack[-1].append(value_377)
                                                                                        value_378 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_378)
                                                                                        value_379 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_373, value_375, value_377, value_378)
                                                                                    value_380 = local_t2p_l836_70b0063153_370
                                                                                    value_381 = value_380
                                                                                value_382 = _roots.keep(value_381)
                                                                            local_t2p_l832_11000a4a39_271.value = value_382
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
                                                    value_383 = local_t2p_l832_11000a4a39_271.get()
                                                    _stmt_stack[-1].append(value_383)
                                                    value_384 = value_383
                                        value_223()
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
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_385 = local_t2p_l818_9c61db4393_50.get()
                _stmt_stack[-1].append(value_385)
                value_386 = _Cell(value_385)
                _stmt_stack[-1].append(value_386)
                value_387 = local_t2p_l814_96e50a172b_13.get()
                _stmt_stack[-1].append(value_387)
                value_388 = _Cell(value_387)
                _stmt_stack[-1].append(value_388)
                value_389 = _Cell("arguments")
                _stmt_stack[-1].append(value_389)
                value_390 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_388, value_389)
                _stmt_stack[-1].append(value_390)
                value_391 = _Cell(value_390)
                _stmt_stack[-1].append(value_391)
                value_392 = _Cell("length")
                _stmt_stack[-1].append(value_392)
                value_393 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_391, value_392)
                _stmt_stack[-1].append(value_393)
                value_394 = _Cell(value_393)
                _stmt_stack[-1].append(value_394)
                value_395 = 2.0
                value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_395,))
                _stmt_stack[-1].append(value_396)
                value_397 = _Cell(value_396)
                _stmt_stack[-1].append(value_397)
                value_398 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_394, value_397)
                _stmt_stack[-1].append(value_398)
                value_399 = _Cell(value_398)
                _stmt_stack[-1].append(value_399)
                value_400 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_386, value_399)
            except (_Return, _Thrown) as _stmt_error:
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
                value_401 = 1.0
                value_402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_401,))
                _stmt_stack[-1].append(value_402)
                value_403 = _Cell(value_402)
                _stmt_stack[-1].append(value_403)
                value_404 = local_t2p_l818_9c61db4393_50.get()
                _stmt_stack[-1].append(value_404)
                value_405 = _Cell(value_404)
                _stmt_stack[-1].append(value_405)
                value_406 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_405)
                _stmt_stack[-1].append(value_406)
                value_407 = _Cell(value_406)
                _stmt_stack[-1].append(value_407)
                value_408 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_403, value_407)
                value_409 = value_408
                value_410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_409,))
                _stmt_stack[-1].append(value_410)
                value_411 = _Cell(value_410)
                _stmt_stack[-1].append(value_411)
                value_412 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_411)
                if value_412:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_413 = local_t2p_l816_7a38bb7514_32.get()
                                _stmt_stack[-1].append(value_413)
                                value_414 = _Cell(value_413)
                                _stmt_stack[-1].append(value_414)
                                value_415 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_414)
                                _stmt_stack[-1].append(value_415)
                                local_t2p_l837_b176fe1916_415 = value_415
                                _roots.scopes[-1].append(local_t2p_l837_b176fe1916_415)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_417 = "children"
                                value_418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_417,))
                                local_t2p_l838_d87e7a1018_418 = value_418
                                _roots.scopes[-1].append(local_t2p_l838_d87e7a1018_418)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_420 = local_t2p_l813_c80be2be52_9.get()
                                    local_t2p_l839_a396722b54_420 = value_420
                                    _roots.scopes[-1].append(local_t2p_l839_a396722b54_420)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_422 = local_t2p_l837_b176fe1916_415
                                    value_423 = _Cell(value_422)
                                    _stmt_stack[-1].append(value_423)
                                    value_424 = local_t2p_l838_d87e7a1018_418
                                    value_425 = _Cell(value_424)
                                    _stmt_stack[-1].append(value_425)
                                    value_426 = local_t2p_l839_a396722b54_420
                                    value_427 = _Cell(value_426)
                                    _stmt_stack[-1].append(value_427)
                                    value_428 = _Cell(True)
                                    _stmt_stack[-1].append(value_428)
                                    value_429 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_423, value_425, value_427, value_428)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_430 = local_t2p_l839_a396722b54_420
                                value_431 = value_430
                            value_432 = _roots.keep(value_431)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_433 = 1.0
                        value_434 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_433,))
                        _stmt_stack[-1].append(value_434)
                        value_435 = _Cell(value_434)
                        _stmt_stack[-1].append(value_435)
                        value_436 = local_t2p_l818_9c61db4393_50.get()
                        _stmt_stack[-1].append(value_436)
                        value_437 = _Cell(value_436)
                        _stmt_stack[-1].append(value_437)
                        value_438 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_437)
                        _stmt_stack[-1].append(value_438)
                        value_439 = _Cell(value_438)
                        _stmt_stack[-1].append(value_439)
                        value_440 = _Cell("Lt")
                        _stmt_stack[-1].append(value_440)
                        value_441 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_435, value_439, value_440)
                        value_442 = value_441
                        value_443 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_442,))
                        _stmt_stack[-1].append(value_443)
                        value_444 = _Cell(value_443)
                        _stmt_stack[-1].append(value_444)
                        value_445 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_444)
                        if value_445:
                            with _roots.heap.statement_context:
                                _stmt_stack.append([])
                                try:
                                    value_446 = local_t2p_l819_ac1b72ef0e_59.get()
                                    _stmt_stack[-1].append(value_446)
                                    value_447 = _Cell(value_446)
                                    _stmt_stack[-1].append(value_447)
                                    value_448 = _Cell("Array")
                                    _stmt_stack[-1].append(value_448)
                                    value_449 = _Cell(True)
                                    _stmt_stack[-1].append(value_449)
                                    value_450 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_448, value_449)
                                    _stmt_stack[-1].append(value_450)
                                    value_451 = _Cell(value_450)
                                    _stmt_stack[-1].append(value_451)
                                    value_452 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_452)
                                    value_453 = _Cell(value_452)
                                    _stmt_stack[-1].append(value_453)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_454 = local_t2p_l818_9c61db4393_50.get()
                                            _stmt_stack[-1].append(value_454)
                                            value_455 = _Cell(value_454)
                                            _stmt_stack[-1].append(value_455)
                                            value_456 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_455)
                                            _stmt_stack[-1].append(value_456)
                                            value_457 = _Cell(value_456)
                                            _stmt_stack[-1].append(value_457)
                                            value_458 = _roots.keep(_Vector([value_457], 1))
                                            local_t2p_l840_306f836722_458 = _roots.bind(_Cell(value_458))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_460 = _roots.keep(local_t2p_l840_306f836722_458)
                                        value_461 = value_460
                                    value_462 = _Cell(value_461)
                                    _stmt_stack[-1].append(value_462)
                                    value_463 = _Cell("Array")
                                    _stmt_stack[-1].append(value_463)
                                    value_464 = _Cell(True)
                                    _stmt_stack[-1].append(value_464)
                                    value_465 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_451, value_453, value_462, value_463, value_464)
                                    _stmt_stack[-1].append(value_465)
                                    value_466 = _Cell(value_465)
                                    _stmt_stack[-1].append(value_466)
                                    value_467 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_447, value_466)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_468 = local_t2p_l820_155c17c366_68.get()
                                    _stmt_stack[-1].append(value_468)
                                    value_469 = _Cell(value_468)
                                    _stmt_stack[-1].append(value_469)
                                    value_470 = 0.0
                                    value_471 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_470,))
                                    _stmt_stack[-1].append(value_471)
                                    value_472 = _Cell(value_471)
                                    _stmt_stack[-1].append(value_472)
                                    value_473 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_469, value_472)
                                except (_Return, _Thrown) as _stmt_error:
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
                                        _stmt_stack.append([])
                                        try:
                                            value_474 = local_t2p_l820_155c17c366_68.get()
                                            _stmt_stack[-1].append(value_474)
                                            value_475 = _Cell(value_474)
                                            _stmt_stack[-1].append(value_475)
                                            value_476 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_475)
                                            _stmt_stack[-1].append(value_476)
                                            value_477 = _Cell(value_476)
                                            _stmt_stack[-1].append(value_477)
                                            value_478 = local_t2p_l818_9c61db4393_50.get()
                                            _stmt_stack[-1].append(value_478)
                                            value_479 = _Cell(value_478)
                                            _stmt_stack[-1].append(value_479)
                                            value_480 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_479)
                                            _stmt_stack[-1].append(value_480)
                                            value_481 = _Cell(value_480)
                                            _stmt_stack[-1].append(value_481)
                                            value_482 = _Cell("Lt")
                                            _stmt_stack[-1].append(value_482)
                                            value_483 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_477, value_481, value_482)
                                            value_484 = value_483
                                            value_485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_484,))
                                            _stmt_stack[-1].append(value_485)
                                            value_486 = _Cell(value_485)
                                            _stmt_stack[-1].append(value_486)
                                            value_487 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_486)
                                            value_488 = value_487
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_488:
                                            break
                                        try:
                                            def value_489():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_490 = local_t2p_l819_ac1b72ef0e_59.get()
                                                            _stmt_stack[-1].append(value_490)
                                                            value_491 = _Cell(value_490)
                                                            _stmt_stack[-1].append(value_491)
                                                            value_492 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_491)
                                                            _stmt_stack[-1].append(value_492)
                                                            local_t2p_l841_64d3f155f0_492 = value_492
                                                            _roots.scopes[-1].append(local_t2p_l841_64d3f155f0_492)
                                                        with _roots.heap.statement_context:
                                                            value_494 = local_t2p_l820_155c17c366_68.get()
                                                            _stmt_stack[-1].append(value_494)
                                                            value_495 = _Cell(value_494)
                                                            _stmt_stack[-1].append(value_495)
                                                            value_496 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_495)
                                                            _stmt_stack[-1].append(value_496)
                                                            local_t2p_l842_6642327029_496 = value_496
                                                            _roots.scopes[-1].append(local_t2p_l842_6642327029_496)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_498 = local_t2p_l814_96e50a172b_13.get()
                                                                _stmt_stack[-1].append(value_498)
                                                                value_499 = _Cell(value_498)
                                                                _stmt_stack[-1].append(value_499)
                                                                value_500 = _Cell("arguments")
                                                                _stmt_stack[-1].append(value_500)
                                                                value_501 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_499, value_500)
                                                                _stmt_stack[-1].append(value_501)
                                                                value_502 = _Cell(value_501)
                                                                _stmt_stack[-1].append(value_502)
                                                                value_503 = local_t2p_l820_155c17c366_68.get()
                                                                _stmt_stack[-1].append(value_503)
                                                                value_504 = _Cell(value_503)
                                                                _stmt_stack[-1].append(value_504)
                                                                value_505 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_504)
                                                                _stmt_stack[-1].append(value_505)
                                                                value_506 = _Cell(value_505)
                                                                _stmt_stack[-1].append(value_506)
                                                                value_507 = 2.0
                                                                value_508 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_507,))
                                                                _stmt_stack[-1].append(value_508)
                                                                value_509 = _Cell(value_508)
                                                                _stmt_stack[-1].append(value_509)
                                                                value_510 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_506, value_509)
                                                                _stmt_stack[-1].append(value_510)
                                                                value_511 = _Cell(value_510)
                                                                _stmt_stack[-1].append(value_511)
                                                                value_512 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_502, value_511)
                                                                _stmt_stack[-1].append(value_512)
                                                                local_t2p_l843_fa5e63dcb0_512 = value_512
                                                                _roots.scopes[-1].append(local_t2p_l843_fa5e63dcb0_512)
                                                            with _roots.heap.statement_context:
                                                                value_514 = local_t2p_l841_64d3f155f0_492
                                                                value_515 = _Cell(value_514)
                                                                _stmt_stack[-1].append(value_515)
                                                                value_516 = local_t2p_l842_6642327029_496
                                                                value_517 = _Cell(value_516)
                                                                _stmt_stack[-1].append(value_517)
                                                                value_518 = local_t2p_l843_fa5e63dcb0_512
                                                                value_519 = _Cell(value_518)
                                                                _stmt_stack[-1].append(value_519)
                                                                value_520 = _Cell(True)
                                                                _stmt_stack[-1].append(value_520)
                                                                value_521 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_515, value_517, value_519, value_520)
                                                            value_522 = local_t2p_l843_fa5e63dcb0_512
                                                            value_523 = value_522
                                                        value_524 = _roots.keep(value_523)
                                            value_489()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_525():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_526 = local_t2p_l820_155c17c366_68.get()
                                                            _stmt_stack[-1].append(value_526)
                                                            value_527 = _Cell(value_526)
                                                            _stmt_stack[-1].append(value_527)
                                                            value_528 = _Cell("i")
                                                            _stmt_stack[-1].append(value_528)
                                                            value_529 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_527, value_528)
                                                            _stmt_stack[-1].append(value_529)
                                                            value_530 = _Cell(value_529)
                                                            _stmt_stack[-1].append(value_530)
                                                            value_531 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_530)
                                                            _stmt_stack[-1].append(value_531)
                                                            local_t2p_l844_629c53ca5e_531 = value_531
                                                            _roots.scopes[-1].append(local_t2p_l844_629c53ca5e_531)
                                                        with _roots.heap.statement_context:
                                                            value_533 = local_t2p_l844_629c53ca5e_531
                                                            value_534 = _Cell(value_533)
                                                            _stmt_stack[-1].append(value_534)
                                                            value_535 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_535)
                                                            value_536 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_534, value_535)
                                                            _stmt_stack[-1].append(value_536)
                                                            local_t2p_l845_203952d32f_536 = value_536
                                                            _roots.scopes[-1].append(local_t2p_l845_203952d32f_536)
                                                        with _roots.heap.statement_context:
                                                            value_538 = local_t2p_l820_155c17c366_68.get()
                                                            _stmt_stack[-1].append(value_538)
                                                            value_539 = _Cell(value_538)
                                                            _stmt_stack[-1].append(value_539)
                                                            value_540 = local_t2p_l845_203952d32f_536
                                                            value_541 = _Cell(value_540)
                                                            _stmt_stack[-1].append(value_541)
                                                            value_542 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_539, value_541)
                                                        value_543 = local_t2p_l844_629c53ca5e_531
                                                        value_544 = value_543
                                            value_525()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_545 = local_t2p_l816_7a38bb7514_32.get()
                                        _stmt_stack[-1].append(value_545)
                                        value_546 = _Cell(value_545)
                                        _stmt_stack[-1].append(value_546)
                                        value_547 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_546)
                                        _stmt_stack[-1].append(value_547)
                                        local_t2p_l846_4f06959680_547 = value_547
                                        _roots.scopes[-1].append(local_t2p_l846_4f06959680_547)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_549 = "children"
                                        value_550 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_549,))
                                        local_t2p_l847_6e7a22aa7c_550 = value_550
                                        _roots.scopes[-1].append(local_t2p_l847_6e7a22aa7c_550)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_552 = local_t2p_l819_ac1b72ef0e_59.get()
                                            _stmt_stack[-1].append(value_552)
                                            value_553 = _Cell(value_552)
                                            _stmt_stack[-1].append(value_553)
                                            value_554 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_553)
                                            _stmt_stack[-1].append(value_554)
                                            local_t2p_l848_a567c30fd7_554 = value_554
                                            _roots.scopes[-1].append(local_t2p_l848_a567c30fd7_554)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_556 = local_t2p_l846_4f06959680_547
                                            value_557 = _Cell(value_556)
                                            _stmt_stack[-1].append(value_557)
                                            value_558 = local_t2p_l847_6e7a22aa7c_550
                                            value_559 = _Cell(value_558)
                                            _stmt_stack[-1].append(value_559)
                                            value_560 = local_t2p_l848_a567c30fd7_554
                                            value_561 = _Cell(value_560)
                                            _stmt_stack[-1].append(value_561)
                                            value_562 = _Cell(True)
                                            _stmt_stack[-1].append(value_562)
                                            value_563 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_557, value_559, value_561, value_562)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_564 = local_t2p_l848_a567c30fd7_554
                                        value_565 = value_564
                                    value_566 = _roots.keep(value_565)
                            except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_567 = local_t2p_l806_16615175a1_2.get()
                _stmt_stack[-1].append(value_567)
                value_568 = _Cell(value_567)
                _stmt_stack[-1].append(value_568)
                value_569 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_568)
                _stmt_stack[-1].append(value_569)
                value_570 = _Cell(value_569)
                _stmt_stack[-1].append(value_570)
                value_571 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_571)
                value_572 = _Cell(value_571)
                _stmt_stack[-1].append(value_572)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_573 = local_t2p_l811_dbc73851c1_7.get()
                        _stmt_stack[-1].append(value_573)
                        value_574 = _Cell(value_573)
                        _stmt_stack[-1].append(value_574)
                        value_575 = _Cell("type")
                        _stmt_stack[-1].append(value_575)
                        value_576 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_574, value_575)
                        _stmt_stack[-1].append(value_576)
                        value_577 = _Cell(value_576)
                        _stmt_stack[-1].append(value_577)
                        value_578 = local_t2p_l817_3c945fe32a_41.get()
                        _stmt_stack[-1].append(value_578)
                        value_579 = _Cell(value_578)
                        _stmt_stack[-1].append(value_579)
                        value_580 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_579)
                        _stmt_stack[-1].append(value_580)
                        value_581 = _Cell(value_580)
                        _stmt_stack[-1].append(value_581)
                        value_582 = local_t2p_l816_7a38bb7514_32.get()
                        _stmt_stack[-1].append(value_582)
                        value_583 = _Cell(value_582)
                        _stmt_stack[-1].append(value_583)
                        value_584 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_583)
                        _stmt_stack[-1].append(value_584)
                        value_585 = _Cell(value_584)
                        _stmt_stack[-1].append(value_585)
                        value_586 = _roots.keep(_Vector([value_577, value_581, value_585], 3))
                        local_t2p_l849_f06c4e3c00_586 = _roots.bind(_Cell(value_586))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_588 = _roots.keep(local_t2p_l849_f06c4e3c00_586)
                    value_589 = value_588
                value_590 = _Cell(value_589)
                _stmt_stack[-1].append(value_590)
                value_591 = _Cell("ReactElement")
                _stmt_stack[-1].append(value_591)
                value_592 = _Cell(True)
                _stmt_stack[-1].append(value_592)
                value_593 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_570, value_572, value_590, value_591, value_592)
                _stmt_stack[-1].append(value_593)
                raise _Return(value_593)
            except (_Return, _Thrown) as _stmt_error:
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
                value_594 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_594)
                raise _Return(value_594)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_mjs_t2p_call_12093____0a22e3a033 = False
def fn_chunk_react_mjs_t2p_call_12093____0a22e3a033(state, local_t2p_l992_84ffb169fd_0, local_t2p_l993_41c02d6681_1, local_t2p_l994_e408dcbc06_2, local_t2p_l995_e0740b51c7_3, local_t2p_l996_fe74c5e2ac_4):
    "Generated function: fn_chunk_react_mjs_t2p_call_12093____0a22e3a033"
    global _linked_fn_chunk_react_mjs_t2p_call_12093____0a22e3a033, unit_a50ec028897b
    if not _linked_fn_chunk_react_mjs_t2p_call_12093____0a22e3a033:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_a as unit_a50ec028897b
        _linked_fn_chunk_react_mjs_t2p_call_12093____0a22e3a033 = True
    with state._heap.frame(state, (local_t2p_l992_84ffb169fd_0, local_t2p_l993_41c02d6681_1, local_t2p_l994_e408dcbc06_2, local_t2p_l995_e0740b51c7_3, local_t2p_l996_fe74c5e2ac_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l992_84ffb169fd_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l996_fe74c5e2ac_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l993_41c02d6681_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l994_e408dcbc06_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l995_e0740b51c7_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a50ec028897b.fn_chunk_react_mjs_t2p_fn_12093____32b39f5355(state, value_7, value_9, value_11, value_13, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_mjs_t2p_fn_12577____c8f5aff70c = False
def fn_chunk_react_mjs_t2p_fn_12577____c8f5aff70c(state, local_t2p_l1060_b52a25be5c_0, local_t2p_l1061_5e89641294_1, local_t2p_l1062_6b4fc901c6_2, local_t2p_l1063_0832bcb60b_3):
    "Generated function: fn_chunk_react_mjs_t2p_fn_12577____c8f5aff70c"
    global _linked_fn_chunk_react_mjs_t2p_fn_12577____c8f5aff70c, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_12577____c8f5aff70c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_12577____c8f5aff70c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1060_b52a25be5c_0, local_t2p_l1061_5e89641294_1, local_t2p_l1062_6b4fc901c6_2, local_t2p_l1063_0832bcb60b_3, _leaf_result))

_linked_fn_chunk_react_mjs_t2p_call_13420____c62ad8b92e = False
def fn_chunk_react_mjs_t2p_call_13420____c62ad8b92e(state, local_t2p_l1205_51ff5ca962_0, local_t2p_l1206_497353d60a_1, local_t2p_l1207_58134b0d4f_2, local_t2p_l1208_bb5100fe78_3, local_t2p_l1209_2e2e786e38_4):
    "Generated function: fn_chunk_react_mjs_t2p_call_13420____c62ad8b92e"
    global _linked_fn_chunk_react_mjs_t2p_call_13420____c62ad8b92e, unit_a0352038d6de, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_mjs_t2p_call_13420____c62ad8b92e:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_f as unit_a0352038d6de
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_mjs_t2p_call_13420____c62ad8b92e = True
    with state._heap.frame(state, (local_t2p_l1205_51ff5ca962_0, local_t2p_l1206_497353d60a_1, local_t2p_l1207_58134b0d4f_2, local_t2p_l1208_bb5100fe78_3, local_t2p_l1209_2e2e786e38_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1205_51ff5ca962_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1209_2e2e786e38_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1206_497353d60a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1207_58134b0d4f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1208_bb5100fe78_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1209_2e2e786e38_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1209_2e2e786e38_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a0352038d6de.fn_chunk_react_mjs_t2p_fn_13420____274f24d54d(state, value_7, value_9, value_11, value_13, value_15, value_20, value_25)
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

_linked_fn_chunk_react_mjs_t2p_fn_13849____c7193e0fa3 = False
def fn_chunk_react_mjs_t2p_fn_13849____c7193e0fa3(state, local_t2p_l1257_e4bec27cc2_0, local_t2p_l1258_ee2b8dadb8_1, local_t2p_l1259_a8d27df13c_2, local_t2p_l1260_54ede439a7_3, local_t2p_l1261_b8de300dd3_4, local_t2p_l1262_54f2257155_5, local_t2p_l1263_ded13b6c2a_6, local_t2p_l1264_205ab2dc4c_7):
    "Generated function: fn_chunk_react_mjs_t2p_fn_13849____c7193e0fa3"
    global _linked_fn_chunk_react_mjs_t2p_fn_13849____c7193e0fa3, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_mjs_t2p_fn_13849____c7193e0fa3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_mjs_t2p_fn_13849____c7193e0fa3 = True
    with state._heap.frame(state, (local_t2p_l1257_e4bec27cc2_0, local_t2p_l1258_ee2b8dadb8_1, local_t2p_l1259_a8d27df13c_2, local_t2p_l1260_54ede439a7_3, local_t2p_l1261_b8de300dd3_4, local_t2p_l1262_54f2257155_5, local_t2p_l1263_ded13b6c2a_6, local_t2p_l1264_205ab2dc4c_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l1257_e4bec27cc2_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("H")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l1265_ed8f8ec145_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l1265_ed8f8ec145_14)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_16 = local_t2p_l1265_ed8f8ec145_14
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = "useSyncExternalStore"
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1266_4b898b4f34_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l1266_4b898b4f34_21)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_23 = local_t2p_l1265_ed8f8ec145_14
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l1266_4b898b4f34_21
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l1267_d33e6ac9cb_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l1267_d33e6ac9cb_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = local_t2p_l1267_d33e6ac9cb_27
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l1265_ed8f8ec145_14
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l1266_4b898b4f34_21
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    with _roots.heap.scope_context:
                        try:
                            value_35 = local_t2p_l1262_54f2257155_5.get()
                            value_36 = _Cell(value_35)
                            value_37 = local_t2p_l1263_ded13b6c2a_6.get()
                            value_38 = _Cell(value_37)
                            value_39 = local_t2p_l1264_205ab2dc4c_7.get()
                            value_40 = _Cell(value_39)
                            value_41 = _Vector([value_36, value_38, value_40], 3)
                            local_t2p_l1268_099379b84d_41 = _roots.bind(_Cell(value_41))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_43 = _roots.keep(local_t2p_l1268_099379b84d_41)
                        value_44 = value_43
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_30, value_32, value_34, value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = value_46
                _roots.operands[0].append(value_47)
                return value_47
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_48)
                return value_48
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
