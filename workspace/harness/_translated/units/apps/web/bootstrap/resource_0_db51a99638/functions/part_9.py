# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_resource_0_mjs_t2p_call_2928____6ee1e0a0d6 = False
def fn_resource_0_mjs_t2p_call_2928____6ee1e0a0d6(state, local_t2p_l123_b768544202_0, local_t2p_l124_90f030d837_1, local_t2p_l125_dfc203f750_2, local_t2p_l126_a538c967b7_3, local_t2p_l127_ca7e0756c7_4, local_t2p_l128_3a025aedb1_5, local_t2p_l129_56603719a4_6, local_t2p_l130_57da4bd172_7):
    "Generated function: fn_resource_0_mjs_t2p_call_2928____6ee1e0a0d6"
    global _linked_fn_resource_0_mjs_t2p_call_2928____6ee1e0a0d6, unit_2d3b924127bd
    if not _linked_fn_resource_0_mjs_t2p_call_2928____6ee1e0a0d6:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        _linked_fn_resource_0_mjs_t2p_call_2928____6ee1e0a0d6 = True
    with state._heap.frame(state, (local_t2p_l123_b768544202_0, local_t2p_l124_90f030d837_1, local_t2p_l125_dfc203f750_2, local_t2p_l126_a538c967b7_3, local_t2p_l127_ca7e0756c7_4, local_t2p_l128_3a025aedb1_5, local_t2p_l129_56603719a4_6, local_t2p_l130_57da4bd172_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l123_b768544202_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l124_90f030d837_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l125_dfc203f750_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l126_a538c967b7_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l130_57da4bd172_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l127_ca7e0756c7_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l128_3a025aedb1_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_2d3b924127bd.fn_resource_0_mjs_t2p_fn_2928____0f1b22a961(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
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

_linked_fn_resource_0_mjs_t2p_call_3277____87567ddaab = False
def fn_resource_0_mjs_t2p_call_3277____87567ddaab(state, local_t2p_l301_ffbfeb1fe0_0, local_t2p_l302_10e8864d93_1, local_t2p_l303_3e82642130_2, local_t2p_l304_f7bf752b09_3, local_t2p_l305_b60955803d_4):
    "Generated function: fn_resource_0_mjs_t2p_call_3277____87567ddaab"
    global _linked_fn_resource_0_mjs_t2p_call_3277____87567ddaab, unit_4c2ce7d21b60, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_3277____87567ddaab:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_3277____87567ddaab = True
    with state._heap.frame(state, (local_t2p_l301_ffbfeb1fe0_0, local_t2p_l302_10e8864d93_1, local_t2p_l303_3e82642130_2, local_t2p_l304_f7bf752b09_3, local_t2p_l305_b60955803d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l301_ffbfeb1fe0_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l302_10e8864d93_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l303_3e82642130_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l304_f7bf752b09_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l305_b60955803d_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_method_3277____3f8dc17f8e(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_5120____1475d07e0b = False
def fn_resource_0_mjs_t2p_fn_5120____1475d07e0b(state, local_t2p_l386_24bcf44e94_0, local_t2p_l387_4172b1a838_1, local_t2p_l388_6f31287587_2, local_t2p_l389_3da7494dc8_3, local_t2p_l390_a7b6cdc305_4, local_t2p_l391_0a6d4143c5_5, local_t2p_l392_0156687b58_6):
    "Generated function: fn_resource_0_mjs_t2p_fn_5120____1475d07e0b"
    global _linked_fn_resource_0_mjs_t2p_fn_5120____1475d07e0b, unit_3d0c4d3b503e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_5120____1475d07e0b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_5120____1475d07e0b = True
    with state._heap.frame(state, (local_t2p_l386_24bcf44e94_0, local_t2p_l387_4172b1a838_1, local_t2p_l388_6f31287587_2, local_t2p_l389_3da7494dc8_3, local_t2p_l390_a7b6cdc305_4, local_t2p_l391_0a6d4143c5_5, local_t2p_l392_0156687b58_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l392_0156687b58_6.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("options")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("id")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l387_4172b1a838_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("id")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_15, value_20)
                        value_22 = value_21
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l393_684f42a4bb_23 = _roots.bind(_Cell(value_23))
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_25 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_25:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_26 = local_t2p_l393_684f42a4bb_23.get()
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_27)
                                    if value_28:
                                        def value_29():
                                            _stmt_stack.append([])
                                            try:
                                                value_30 = local_t2p_l392_0156687b58_6.get()
                                                _stmt_stack[-1].append(value_30)
                                                value_31 = _Cell(value_30)
                                                _stmt_stack[-1].append(value_31)
                                                value_32 = _Cell("options")
                                                _stmt_stack[-1].append(value_32)
                                                value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_31, value_32)
                                                _stmt_stack[-1].append(value_33)
                                                value_34 = _Cell(value_33)
                                                _stmt_stack[-1].append(value_34)
                                                value_35 = _Cell("key")
                                                _stmt_stack[-1].append(value_35)
                                                value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_34, value_35)
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = _Cell(value_36)
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = local_t2p_l387_4172b1a838_1.get()
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = _Cell(value_38)
                                                _stmt_stack[-1].append(value_39)
                                                value_40 = _Cell("key")
                                                _stmt_stack[-1].append(value_40)
                                                value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_39, value_40)
                                                _stmt_stack[-1].append(value_41)
                                                value_42 = _Cell(value_41)
                                                _stmt_stack[-1].append(value_42)
                                                value_43 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_37, value_42)
                                                value_44 = value_43
                                                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_44,))
                                                _stmt_stack[-1].append(value_45)
                                                local_t2p_l393_684f42a4bb_23.value = value_45
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_29()
                                    else:
                                        def value_46():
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
                                        value_46()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_47 = local_t2p_l393_684f42a4bb_23.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_48)
                                    if value_49:
                                        def value_50():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_51 = local_t2p_l392_0156687b58_6.get()
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = _Cell(value_51)
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = _Cell("options")
                                                        _stmt_stack[-1].append(value_53)
                                                        value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_52, value_53)
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = _Cell(value_54)
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = _Cell("priority")
                                                        _stmt_stack[-1].append(value_56)
                                                        value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_55, value_56)
                                                        _stmt_stack[-1].append(value_57)
                                                        local_t2p_l394_ee865972b1_57 = value_57
                                                        _roots.scopes[-1].append(local_t2p_l394_ee865972b1_57)
                                                    value_59 = local_t2p_l394_ee865972b1_57
                                                    value_60 = value_59.tag
                                                    value_61 = value_60 == 0
                                                    value_62 = value_61
                                                    if not value_61:
                                                        value_63 = local_t2p_l394_ee865972b1_57
                                                        value_64 = value_63.tag
                                                        value_65 = value_64 == 1
                                                        value_62 = value_65
                                                    if value_62:
                                                        value_67 = 0.0
                                                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_67,))
                                                        _stmt_stack[-1].append(value_68)
                                                        value_66 = value_68
                                                    else:
                                                        value_69 = local_t2p_l394_ee865972b1_57
                                                        value_66 = value_69
                                                    value_70 = _roots.keep(value_66)
                                                value_71 = _Cell(value_70)
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = local_t2p_l388_6f31287587_2.get()
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = _Cell(value_72)
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73)
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = _Cell(value_74)
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_71, value_75)
                                                value_77 = value_76
                                                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_77,))
                                                _stmt_stack[-1].append(value_78)
                                                local_t2p_l393_684f42a4bb_23.value = value_78
                                        value_50()
                                    else:
                                        def value_79():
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
                                        value_79()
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
                    value_80 = local_t2p_l393_684f42a4bb_23.get()
                    _stmt_stack[-1].append(value_80)
                    value_81 = value_80
                _roots.operands[0].append(value_81)
                return value_81
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_call_5120____20813f0604 = False
def fn_resource_0_mjs_t2p_call_5120____20813f0604(state, local_t2p_l395_a63f6b0a08_0, local_t2p_l396_9ca710b6bd_1, local_t2p_l397_42544d1d8d_2, local_t2p_l398_6356d2a8f4_3, local_t2p_l399_3667e9a70a_4, local_t2p_l400_502dc902b0_5, local_t2p_l401_708029a851_6):
    "Generated function: fn_resource_0_mjs_t2p_call_5120____20813f0604"
    global _linked_fn_resource_0_mjs_t2p_call_5120____20813f0604, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_5120____20813f0604:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_5120____20813f0604 = True
    with state._heap.frame(state, (local_t2p_l395_a63f6b0a08_0, local_t2p_l396_9ca710b6bd_1, local_t2p_l397_42544d1d8d_2, local_t2p_l398_6356d2a8f4_3, local_t2p_l399_3667e9a70a_4, local_t2p_l400_502dc902b0_5, local_t2p_l401_708029a851_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l395_a63f6b0a08_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l396_9ca710b6bd_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l397_42544d1d8d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l401_708029a851_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l398_6356d2a8f4_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l399_3667e9a70a_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l401_708029a851_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn_resource_0_mjs_t2p_fn_5120____1475d07e0b(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_4446____35f1bfa693 = False
def fn_resource_0_mjs_t2p_call_4446____35f1bfa693(state, local_t2p_l427_7597dba74e_0, local_t2p_l428_bb839307d8_1, local_t2p_l429_566fb868c4_2, local_t2p_l430_688a88d892_3, local_t2p_l431_a3c7a6ae7b_4, local_t2p_l432_a407c87dff_5, local_t2p_l433_9754cc4ce1_6):
    "Generated function: fn_resource_0_mjs_t2p_call_4446____35f1bfa693"
    global _linked_fn_resource_0_mjs_t2p_call_4446____35f1bfa693, unit_48257737a064, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_4446____35f1bfa693:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_4446____35f1bfa693 = True
    with state._heap.frame(state, (local_t2p_l427_7597dba74e_0, local_t2p_l428_bb839307d8_1, local_t2p_l429_566fb868c4_2, local_t2p_l430_688a88d892_3, local_t2p_l431_a3c7a6ae7b_4, local_t2p_l432_a407c87dff_5, local_t2p_l433_9754cc4ce1_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l427_7597dba74e_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l428_bb839307d8_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l429_566fb868c4_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l433_9754cc4ce1_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l430_688a88d892_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l431_a3c7a6ae7b_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l433_9754cc4ce1_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_48257737a064.fn_resource_0_mjs_t2p_fn_4446____21e834d652(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_7944____7f6d1ffb54 = False
def fn_resource_0_mjs_t2p_call_7944____7f6d1ffb54(state, local_t2p_l768_78a200b398_0, local_t2p_l769_9461ad846f_1, local_t2p_l770_844ab64cac_2, local_t2p_l771_ef86241590_3, local_t2p_l772_01e028b4d2_4):
    "Generated function: fn_resource_0_mjs_t2p_call_7944____7f6d1ffb54"
    global _linked_fn_resource_0_mjs_t2p_call_7944____7f6d1ffb54, unit_2a4ff9200202, unit_8bbb157562b1
    if not _linked_fn_resource_0_mjs_t2p_call_7944____7f6d1ffb54:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_resource_0_mjs_t2p_call_7944____7f6d1ffb54 = True
    with state._heap.frame(state, (local_t2p_l768_78a200b398_0, local_t2p_l769_9461ad846f_1, local_t2p_l770_844ab64cac_2, local_t2p_l771_ef86241590_3, local_t2p_l772_01e028b4d2_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l768_78a200b398_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l769_9461ad846f_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l770_844ab64cac_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l771_ef86241590_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l772_01e028b4d2_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_2a4ff9200202.fn_resource_0_mjs_t2p_method_7944____d230a56b81(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_8582____1ad7560f04 = False
def fn_resource_0_mjs_t2p_call_8582____1ad7560f04(state, local_t2p_l968_65a52202e9_0, local_t2p_l969_1e297a988f_1, local_t2p_l970_28eefd140d_2, local_t2p_l971_7d5ffef7e2_3, local_t2p_l972_aad8dd7193_4, local_t2p_l973_88efa1536a_5, local_t2p_l974_6c445a6902_6):
    "Generated function: fn_resource_0_mjs_t2p_call_8582____1ad7560f04"
    global _linked_fn_resource_0_mjs_t2p_call_8582____1ad7560f04, unit_8bbb157562b1, unit_a75de213592d
    if not _linked_fn_resource_0_mjs_t2p_call_8582____1ad7560f04:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_f as unit_a75de213592d
        _linked_fn_resource_0_mjs_t2p_call_8582____1ad7560f04 = True
    with state._heap.frame(state, (local_t2p_l968_65a52202e9_0, local_t2p_l969_1e297a988f_1, local_t2p_l970_28eefd140d_2, local_t2p_l971_7d5ffef7e2_3, local_t2p_l972_aad8dd7193_4, local_t2p_l973_88efa1536a_5, local_t2p_l974_6c445a6902_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l968_65a52202e9_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l969_1e297a988f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l970_28eefd140d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l974_6c445a6902_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l971_7d5ffef7e2_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l972_aad8dd7193_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l974_6c445a6902_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l974_6c445a6902_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a75de213592d.fn_resource_0_mjs_t2p_fn_8582____842e13dcfb(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_9664____f096c33cae = False
def fn_resource_0_mjs_t2p_call_9664____f096c33cae(state, local_t2p_l988_22dce53925_0, local_t2p_l989_7163d6439f_1, local_t2p_l990_71e5d6f3a1_2, local_t2p_l991_c63456b38a_3, local_t2p_l992_84ffb169fd_4, local_t2p_l993_41c02d6681_5):
    "Generated function: fn_resource_0_mjs_t2p_call_9664____f096c33cae"
    global _linked_fn_resource_0_mjs_t2p_call_9664____f096c33cae, unit_8bbb157562b1, unit_ea6b3ecffbf5
    if not _linked_fn_resource_0_mjs_t2p_call_9664____f096c33cae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        _linked_fn_resource_0_mjs_t2p_call_9664____f096c33cae = True
    with state._heap.frame(state, (local_t2p_l988_22dce53925_0, local_t2p_l989_7163d6439f_1, local_t2p_l990_71e5d6f3a1_2, local_t2p_l991_c63456b38a_3, local_t2p_l992_84ffb169fd_4, local_t2p_l993_41c02d6681_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l988_22dce53925_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l989_7163d6439f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l993_41c02d6681_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l990_71e5d6f3a1_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l991_c63456b38a_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l993_41c02d6681_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_fn_9664____b34f339b5a(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_fn_12573____2a1c3fb3d0 = False
def fn_resource_0_mjs_t2p_fn_12573____2a1c3fb3d0(state, local_t2p_l1523_60ece38d42_0, local_t2p_l1524_0d5aecad37_1, local_t2p_l1525_6ce5f32d6a_2, local_t2p_l1526_ae5860fdbb_3, local_t2p_l1527_b5c3df7bb0_4):
    "Generated function: fn_resource_0_mjs_t2p_fn_12573____2a1c3fb3d0"
    global _linked_fn_resource_0_mjs_t2p_fn_12573____2a1c3fb3d0, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_resource_0_mjs_t2p_fn_12573____2a1c3fb3d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_resource_0_mjs_t2p_fn_12573____2a1c3fb3d0 = True
    with state._heap.frame(state, (local_t2p_l1523_60ece38d42_0, local_t2p_l1524_0d5aecad37_1, local_t2p_l1525_6ce5f32d6a_2, local_t2p_l1526_ae5860fdbb_3, local_t2p_l1527_b5c3df7bb0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_6 = _Vector([], 0)
                                local_t2p_l1528_573427bb05_6 = _roots.bind(_Cell(value_6))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_8 = _roots.keep(local_t2p_l1528_573427bb05_6)
                                value_9 = _Cell(value_8)
                                _stmt_stack[-1].append(value_9)
                                value_10 = local_t2p_l1524_0d5aecad37_1.get()
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell("listeners")
                                _stmt_stack[-1].append(value_12)
                                value_13 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_11, value_12)
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsSpreadInto_279816____6df35569ab(state, value_9, value_14)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_16 = _roots.keep(local_t2p_l1528_573427bb05_6)
                            value_17 = value_16
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArrayNew_63255____9703e4e836(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1529_2cdfe32e2a_21 = _roots.bind(_Cell(value_21))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_23 = local_t2p_l1529_2cdfe32e2a_21.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(0.0)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_24, value_25)
                        local_t2p_l1530_bff00b1b89_26 = value_26
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_28 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_30 = local_t2p_l1530_bff00b1b89_26
                                            value_31 = value_30 >= 0.0
                                            value_32 = value_31
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_32:
                                            break
                                        try:
                                            def value_33():
                                                nonlocal local_t2p_l1530_bff00b1b89_26
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_34 = local_t2p_l1529_2cdfe32e2a_21.get()
                                                        _stmt_stack[-1].append(value_34)
                                                        value_35 = _Cell(value_34)
                                                        _stmt_stack[-1].append(value_35)
                                                        value_36 = local_t2p_l1530_bff00b1b89_26
                                                        value_37 = _Cell(value_36)
                                                        _stmt_stack[-1].append(value_37)
                                                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_35, value_37)
                                                        _stmt_stack[-1].append(value_38)
                                                        local_t2p_l1531_b5bcb4915c_38 = value_38
                                                        _roots.scopes[-1].append(local_t2p_l1531_b5bcb4915c_38)
                                                    with _roots.heap.statement_context:
                                                        value_40 = local_t2p_l1531_b5bcb4915c_38
                                                        value_41 = _Cell(value_40)
                                                        _stmt_stack[-1].append(value_41)
                                                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = _Cell(value_42)
                                                        _stmt_stack[-1].append(value_43)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_44 = _Vector([], 0)
                                                                local_t2p_l1532_3de3f6f628_44 = _roots.bind(_Cell(value_44))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_46 = _roots.keep(local_t2p_l1532_3de3f6f628_44)
                                                            value_47 = value_46
                                                        value_48 = _Cell(value_47)
                                                        _stmt_stack[-1].append(value_48)
                                                        value_49 = _Cell("listener")
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = _Cell(True)
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_41, value_43, value_48, value_49, value_50)
                                                        _stmt_stack[-1].append(value_51)
                                            value_33()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_52():
                                                nonlocal local_t2p_l1530_bff00b1b89_26
                                                _stmt_stack.append([])
                                                try:
                                                    value_53 = local_t2p_l1529_2cdfe32e2a_21.get()
                                                    _stmt_stack[-1].append(value_53)
                                                    value_54 = _Cell(value_53)
                                                    _stmt_stack[-1].append(value_54)
                                                    value_55 = local_t2p_l1530_bff00b1b89_26
                                                    value_56 = value_55 + 1.0
                                                    value_57 = _Cell(value_56)
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_54, value_57)
                                                    local_t2p_l1530_bff00b1b89_26 = value_58
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_52()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_29:
                                if value_29.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1533_4e7cc570f9_58 = _roots.bind(_Cell(value_29.value))
                                        with _roots.heap.statement_context:
                                            value_60 = None
                                            try:
                                                try:
                                                    def value_62():
                                                        nonlocal local_t2p_l1530_bff00b1b89_26
                                                        with _roots.heap.statement_context:
                                                            value_63 = local_t2p_l1529_2cdfe32e2a_21.get()
                                                            _stmt_stack[-1].append(value_63)
                                                            value_64 = _Cell(value_63)
                                                            _stmt_stack[-1].append(value_64)
                                                            value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_64)
                                                    value_62()
                                                except _Thrown as value_61:
                                                    if value_61.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1534_2f0126af09_65 = _roots.bind(_Cell(value_61.value))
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
                                        _stmt_stack.append([])
                                        try:
                                            value_67 = local_t2p_l1533_4e7cc570f9_58.get()
                                            _stmt_stack[-1].append(value_67)
                                            raise _Thrown("_exception_1aae260824799b", value_67, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                    raise
                        except BaseException as value_29:
                            value_28 = value_29
                        if not isinstance(value_28, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_28):
                                    _stmt_stack.append([])
                                    try:
                                        value_68 = local_t2p_l1529_2cdfe32e2a_21.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_69)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_29:
                                value_28 = value_29
                        if value_28 is not None:
                            raise value_28
            _stmt_stack.append([])
            try:
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_71)
                raise _Return(value_71)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_call_12823____46fe3e1070 = False
def fn_resource_0_mjs_t2p_call_12823____46fe3e1070(state, local_t2p_l1613_74a1aac59d_0, local_t2p_l1614_dc3e676bc8_1, local_t2p_l1615_5019fb7d16_2, local_t2p_l1616_53e1bde191_3, local_t2p_l1617_f1611a09e7_4):
    "Generated function: fn_resource_0_mjs_t2p_call_12823____46fe3e1070"
    global _linked_fn_resource_0_mjs_t2p_call_12823____46fe3e1070, unit_8bbb157562b1, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_call_12823____46fe3e1070:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_call_12823____46fe3e1070 = True
    with state._heap.frame(state, (local_t2p_l1613_74a1aac59d_0, local_t2p_l1614_dc3e676bc8_1, local_t2p_l1615_5019fb7d16_2, local_t2p_l1616_53e1bde191_3, local_t2p_l1617_f1611a09e7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1613_74a1aac59d_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1614_dc3e676bc8_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1615_5019fb7d16_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1616_53e1bde191_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1617_f1611a09e7_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fbeb2080251a.fn_resource_0_mjs_t2p_method_12823____95d6aff2a1(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_resource_0_mjs_t2p_ctor_605____79d4ab2b3a = False
def fn_resource_0_mjs_t2p_ctor_605____79d4ab2b3a(state, local_t2p_l1648_8c5590b543_0, local_t2p_l1649_35b3f8847f_1, local_t2p_l1650_2056037574_2, local_t2p_l1651_c6cff4643a_3, local_t2p_l1652_9702237bc9_4):
    "Generated function: fn_resource_0_mjs_t2p_ctor_605____79d4ab2b3a"
    global _linked_fn_resource_0_mjs_t2p_ctor_605____79d4ab2b3a, unit_36522bb3f655, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_resource_0_mjs_t2p_ctor_605____79d4ab2b3a:
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_resource_0_mjs_t2p_ctor_605____79d4ab2b3a = True
    with state._heap.frame(state, (local_t2p_l1648_8c5590b543_0, local_t2p_l1649_35b3f8847f_1, local_t2p_l1650_2056037574_2, local_t2p_l1651_c6cff4643a_3, local_t2p_l1652_9702237bc9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1651_c6cff4643a_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("records")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("Map")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = _Vector([], 0)
                        local_t2p_l1653_8a65f493a7_13 = _roots.bind(_Cell(value_13))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = _roots.keep(local_t2p_l1653_8a65f493a7_13)
                    value_16 = value_15
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_7, value_8, value_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l1651_c6cff4643a_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("factories")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("Map")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                with _roots.heap.scope_context:
                    try:
                        value_28 = _Vector([], 0)
                        local_t2p_l1654_2f434f69d8_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l1654_2f434f69d8_28)
                    value_31 = value_30
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_27, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_22, value_23, value_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l1651_c6cff4643a_3.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("mutateListeners")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("Set")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                with _roots.heap.scope_context:
                    try:
                        value_43 = _Vector([], 0)
                        local_t2p_l1655_2e621b3027_43 = _roots.bind(_Cell(value_43))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l1655_2e621b3027_43)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_42, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_37, value_38, value_49)
            except (_Return, _Thrown) as _stmt_error:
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
                value_51 = local_t2p_l1651_c6cff4643a_3.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("handleScopes")
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("Map")
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(True)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_54, value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                with _roots.heap.scope_context:
                    try:
                        value_58 = _Vector([], 0)
                        local_t2p_l1656_22616d5f26_58 = _roots.bind(_Cell(value_58))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = _roots.keep(local_t2p_l1656_22616d5f26_58)
                    value_61 = value_60
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_57, value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_52, value_53, value_64)
            except (_Return, _Thrown) as _stmt_error:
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
                value_66 = local_t2p_l1651_c6cff4643a_3.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("dirty")
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell("Set")
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(True)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_69, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                with _roots.heap.scope_context:
                    try:
                        value_73 = _Vector([], 0)
                        local_t2p_l1657_176301b59b_73 = _roots.bind(_Cell(value_73))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_75 = _roots.keep(local_t2p_l1657_176301b59b_73)
                    value_76 = value_75
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_72, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_67, value_68, value_79)
            except (_Return, _Thrown) as _stmt_error:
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
                value_81 = local_t2p_l1651_c6cff4643a_3.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell("flushScheduled")
                _stmt_stack[-1].append(value_83)
                value_84 = False
                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_84,))
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_82, value_83, value_86)
            except (_Return, _Thrown) as _stmt_error:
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
                value_88 = local_t2p_l1651_c6cff4643a_3.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell("abdicated")
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell("WeakSet")
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(True)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_91, value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                with _roots.heap.scope_context:
                    try:
                        value_95 = _Vector([], 0)
                        local_t2p_l1658_8720df9d88_95 = _roots.bind(_Cell(value_95))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_97 = _roots.keep(local_t2p_l1658_8720df9d88_95)
                    value_98 = value_97
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_94, value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_89, value_90, value_101)
            except (_Return, _Thrown) as _stmt_error:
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
                value_103 = local_t2p_l1651_c6cff4643a_3.get()
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell("entryErrorListeners")
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell("Set")
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(True)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_106, value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                with _roots.heap.scope_context:
                    try:
                        value_110 = _Vector([], 0)
                        local_t2p_l1659_bbf23fe095_110 = _roots.bind(_Cell(value_110))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_112 = _roots.keep(local_t2p_l1659_bbf23fe095_110)
                    value_113 = value_112
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsConstruct_91680____a04349c6c5(state, value_109, value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_104, value_105, value_116)
            except (_Return, _Thrown) as _stmt_error:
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
                value_118 = local_t2p_l1651_c6cff4643a_3.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell("registerFactory")
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell("")
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(2.0)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell("(rawOptions,component)=>{const options=rawOptions;const record=this.factoryRecord(options.name);if(record.definition!==void 0)throw new Error(`slot factory \"${options.name}\" already has a definition`);for(const childKey of Object.keys(options.children??{})){const childRecord=this.records.get(childKey);if(childRecord?.spec!==void 0)throw new Error(`slot \"${childKey}\" is already declared (by ${childRecord.declaredBy??`an unknown entry`})`)}if(options.store!==void 0&&typeof options.store!==`function`){const pinned=this.handleScopes.get(options.store);if(pinned!==void 0&&pinned.scope!==options.scope)throw new Error(`store handle mounted under factory \"${options.name}\" (scope \"${options.scope}\") is already mounted under scope \"${pinned.scope}\" — one handle, one scope`);if(pinned!==void 0)pinned.count+=1;else this.handleScopes.set(options.store,{scope:options.scope,count:1})}const definition={name:options.name,component,scope:options.scope,...options.inline===void 0?{}:{inline:options.inline},...options.children===void 0?{}:{children:options.children},...options.store===void 0?{}:{store:options.store},...options.inject===void 0?{}:{inject:options.inject},...options.locale===void 0?{}:{locale:options.locale},...options.slots===void 0?{}:{slots:options.slots},...options.registrant===void 0?{}:{registrant:options.registrant},...options.module===void 0?{}:{module:options.module}};record.definition=definition;this.markFactoryDirty(record);const declarations=[];for(const[childKey,childSpec]of Object.entries(options.children??{})){const childRecord=this.record(childKey);childRecord.spec=childSpec;childRecord.declaredBy=`factory \"${options.name}\"${options.registrant?` (${options.registrant})`:``}`;childRecord.parent=`factory:${options.name}`;childRecord.declarationEpoch+=1;declarations.push([childKey,childRecord])}for(const[childKey,childRecord]of declarations)this.markDirty(childKey,childRecord);for(const[,childRecord]of declarations)this.notifyDeclaration(childRecord);return()=>{if(record.definition!==definition)return;record.definition=void 0;this.markFactoryDirty(record);if(definition.store!==void 0&&typeof definition.store!==`function`){const pinned=this.handleScopes.get(definition.store);if(pinned!==void 0&&--pinned.count===0)this.handleScopes.delete(definition.store)}this.releaseChildren(definition.children)}}")
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(False)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(True)
                _stmt_stack[-1].append(value_125)
                value_126 = local_t2p_l1648_8c5590b543_0.get()
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = local_t2p_l1651_c6cff4643a_3.get()
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                def value_130(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_36522bb3f655.fn_resource_0_mjs_t2p_call_929____8f8f467053(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_131 = capture0.get()
                        value_132 = _Cell(value_131)
                        value_133 = capture1.get()
                        value_134 = _storage._copy_1aae260824799b(value_133, True)
                        value_135 = _Cell(value_134)
                        return value_130(value_132, value_135)
                    return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_929____8f8f467053, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_929____8f8f467053), (state, capture0, capture1,))
                value_136 = _roots.keep(value_130(value_127, value_129))
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_121, value_122, value_123, value_124, value_125, value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDefineClassField_35896__e6129cd46f(state, value_119, value_120, value_139)
            except (_Return, _Thrown) as _stmt_error:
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
                value_141 = _Cell("root")
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(False)
                _stmt_stack[-1].append(value_142)
                value_143 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_141, value_142)
                _stmt_stack[-1].append(value_143)
                local_t2p_l1660_fd26f1426b_143 = value_143
                _roots.scopes[-1].append(local_t2p_l1660_fd26f1426b_143)
            except (_Return, _Thrown) as _stmt_error:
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
                value_145 = local_t2p_l1660_fd26f1426b_143
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                with _roots.heap.scope_context:
                    try:
                        value_147 = local_t2p_l1651_c6cff4643a_3.get()
                        local_t2p_l1661_52dbb4c987_147 = value_147
                        _roots.scopes[-1].append(local_t2p_l1661_52dbb4c987_147)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_149 = local_t2p_l1661_52dbb4c987_147
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = "record"
                        value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_151,))
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_150, value_153)
                        _stmt_stack[-1].append(value_154)
                        local_t2p_l1662_2eeae88397_154 = value_154
                        _roots.scopes[-1].append(local_t2p_l1662_2eeae88397_154)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_156 = local_t2p_l1661_52dbb4c987_147
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = local_t2p_l1662_2eeae88397_154
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_157, value_159)
                        _stmt_stack[-1].append(value_160)
                        local_t2p_l1663_6fcafa651f_160 = value_160
                        _roots.scopes[-1].append(local_t2p_l1663_6fcafa651f_160)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_162 = local_t2p_l1663_6fcafa651f_160
                    value_163 = _Cell(value_162)
                    _stmt_stack[-1].append(value_163)
                    value_164 = local_t2p_l1661_52dbb4c987_147
                    value_165 = _Cell(value_164)
                    _stmt_stack[-1].append(value_165)
                    value_166 = local_t2p_l1662_2eeae88397_154
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    with _roots.heap.scope_context:
                        try:
                            value_168 = "root"
                            value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_168,))
                            value_170 = _Cell(value_169)
                            value_171 = _Vector([value_170], 1)
                            local_t2p_l1664_c9faccc141_171 = _roots.bind(_Cell(value_171))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_173 = _roots.keep(local_t2p_l1664_c9faccc141_171)
                        value_174 = value_173
                    value_175 = _Cell(value_174)
                    _stmt_stack[-1].append(value_175)
                    value_176 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_163, value_165, value_167, value_175)
                    _stmt_stack[-1].append(value_176)
                    value_177 = value_176
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_146, value_178)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_180 = local_t2p_l1660_fd26f1426b_143
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_181)
                        _stmt_stack[-1].append(value_182)
                        local_t2p_l1665_b144d6a97b_182 = value_182
                        _roots.scopes[-1].append(local_t2p_l1665_b144d6a97b_182)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_184 = "spec"
                        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_184,))
                        local_t2p_l1666_30135c028e_185 = value_185
                        _roots.scopes[-1].append(local_t2p_l1666_30135c028e_185)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_187 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsObjectNew_20619____081ecd9aa8(state)
                                    _stmt_stack[-1].append(value_187)
                                    local_t2p_l1667_c06ade3d60_187 = value_187
                                    _roots.scopes[-1].append(local_t2p_l1667_c06ade3d60_187)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_189 = local_t2p_l1667_c06ade3d60_187
                                    value_190 = _Cell(value_189)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = _Cell("kind")
                                    _stmt_stack[-1].append(value_191)
                                    value_192 = "single"
                                    value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_192,))
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = _Cell(value_193)
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_190, value_191, value_194)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_196 = local_t2p_l1667_c06ade3d60_187
                                    value_197 = _Cell(value_196)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell("scope")
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = "root"
                                    value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_199,))
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = _Cell(value_200)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefine_35453____0664b309c4(state, value_197, value_198, value_201)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_203 = local_t2p_l1667_c06ade3d60_187
                                value_204 = value_203
                            local_t2p_l1668_37c393edcf_204 = value_204
                            _roots.scopes[-1].append(local_t2p_l1668_37c393edcf_204)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_206 = local_t2p_l1665_b144d6a97b_182
                            value_207 = _Cell(value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = local_t2p_l1666_30135c028e_185
                            value_209 = _Cell(value_208)
                            _stmt_stack[-1].append(value_209)
                            value_210 = local_t2p_l1668_37c393edcf_204
                            value_211 = _Cell(value_210)
                            _stmt_stack[-1].append(value_211)
                            value_212 = _Cell(True)
                            _stmt_stack[-1].append(value_212)
                            value_213 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_207, value_209, value_211, value_212)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_214 = local_t2p_l1668_37c393edcf_204
                        value_215 = value_214
                    value_216 = _roots.keep(value_215)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_217 = local_t2p_l1660_fd26f1426b_143
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_218)
                        _stmt_stack[-1].append(value_219)
                        local_t2p_l1669_9d7e7266e5_219 = value_219
                        _roots.scopes[-1].append(local_t2p_l1669_9d7e7266e5_219)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_221 = "declaredBy"
                        value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_221,))
                        local_t2p_l1670_d1f716a6cc_222 = value_222
                        _roots.scopes[-1].append(local_t2p_l1670_d1f716a6cc_222)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_224 = "(built-in)"
                            value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_224,))
                            local_t2p_l1671_6371ac42f6_225 = value_225
                            _roots.scopes[-1].append(local_t2p_l1671_6371ac42f6_225)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_227 = local_t2p_l1669_9d7e7266e5_219
                            value_228 = _Cell(value_227)
                            _stmt_stack[-1].append(value_228)
                            value_229 = local_t2p_l1670_d1f716a6cc_222
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = local_t2p_l1671_6371ac42f6_225
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = _Cell(True)
                            _stmt_stack[-1].append(value_233)
                            value_234 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_228, value_230, value_232, value_233)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_235 = local_t2p_l1671_6371ac42f6_225
                        value_236 = value_235
                    value_237 = _roots.keep(value_236)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_238 = local_t2p_l1660_fd26f1426b_143
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_239)
                        _stmt_stack[-1].append(value_240)
                        local_t2p_l1672_81284dc594_240 = value_240
                        _roots.scopes[-1].append(local_t2p_l1672_81284dc594_240)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_242 = "declarationEpoch"
                        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_242,))
                        local_t2p_l1673_422f307572_243 = value_243
                        _roots.scopes[-1].append(local_t2p_l1673_422f307572_243)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_245 = 1.0
                            value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(3, (value_245,))
                            local_t2p_l1674_9f13339adc_246 = value_246
                            _roots.scopes[-1].append(local_t2p_l1674_9f13339adc_246)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_248 = local_t2p_l1672_81284dc594_240
                            value_249 = _Cell(value_248)
                            _stmt_stack[-1].append(value_249)
                            value_250 = local_t2p_l1673_422f307572_243
                            value_251 = _Cell(value_250)
                            _stmt_stack[-1].append(value_251)
                            value_252 = local_t2p_l1674_9f13339adc_246
                            value_253 = _Cell(value_252)
                            _stmt_stack[-1].append(value_253)
                            value_254 = _Cell(True)
                            _stmt_stack[-1].append(value_254)
                            value_255 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsSetKeyMode_340855____b3916c04c8(state, value_249, value_251, value_253, value_254)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_256 = local_t2p_l1674_9f13339adc_246
                        value_257 = value_256
                    value_258 = _roots.keep(value_257)
            except (_Return, _Thrown) as _stmt_error:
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
                value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_259)
                return value_259
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_resource_0_mjs_t2p_class_expression_605__e6668f7e53 = False
def fn_resource_0_mjs_t2p_class_expression_605__e6668f7e53(state, local_t2p_l1681_d4ba3146b3_0, local_t2p_l1682_9317f877b3_1):
    "Generated function: fn_resource_0_mjs_t2p_class_expression_605__e6668f7e53"
    global _linked_fn_resource_0_mjs_t2p_class_expression_605__e6668f7e53, unit_232313f05355, unit_2a4ff9200202, unit_2d3b924127bd, unit_36522bb3f655, unit_3d0c4d3b503e, unit_48257737a064, unit_4c2ce7d21b60, unit_6f581fc356f0, unit_891d62c5f64a, unit_ac2a4879f67a, unit_ad0ba3e4a0c1, unit_d79bc5f7d0bd, unit_e54da5a4103e, unit_e8a5ae1c6959, unit_ea6b3ecffbf5, unit_f3e69b8f1871, unit_fa6768f26563, unit_fbeb2080251a
    if not _linked_fn_resource_0_mjs_t2p_class_expression_605__e6668f7e53:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_4 as unit_2a4ff9200202
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_d as unit_2d3b924127bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_1 as unit_36522bb3f655
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_5 as unit_48257737a064
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_c as unit_4c2ce7d21b60
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_2 as unit_6f581fc356f0
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_0 as unit_891d62c5f64a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_e as unit_ad0ba3e4a0c1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_6 as unit_e54da5a4103e
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_a as unit_e8a5ae1c6959
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_7 as unit_ea6b3ecffbf5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.apps.web.bootstrap.resource_0_db51a99638.functions import part_3 as unit_fbeb2080251a
        _linked_fn_resource_0_mjs_t2p_class_expression_605__e6668f7e53 = True
    with state._heap.frame(state, (local_t2p_l1681_d4ba3146b3_0, local_t2p_l1682_9317f877b3_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("SlotCore")
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l1683_417405a233_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1683_417405a233_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        local_t2p_l1684_164d789558_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1684_164d789558_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("SlotCore")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1683_417405a233_5
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        def value_16(capture0, capture1, capture2):
                            def invoke(argument3, argument4, argument5):
                                return unit_2d3b924127bd.fn_resource_0_mjs_t2p_construct_605____e993843902(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_17 = capture0.get()
                                value_18 = _Cell(value_17)
                                value_19 = capture1.get()
                                value_20 = _Cell(value_19)
                                value_21 = capture2.get()
                                value_22 = _Cell(value_21)
                                return value_16(value_18, value_20, value_22)
                            return _Function(unit_2d3b924127bd.fn_resource_0_mjs_t2p_construct_605____e993843902, invoke, clone, state._function_code(unit_2d3b924127bd.fn_resource_0_mjs_t2p_construct_605____e993843902), (state, capture0, capture1, capture2,))
                        value_23 = _roots.keep(value_16(value_11, value_13, value_15))
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l1684_164d789558_7
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsSourceClassNew_84369____8865bd7be9(state, value_9, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l1685_791d5f4095_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l1685_791d5f4095_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = local_t2p_l1685_791d5f4095_27
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("prototype")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l1686_fc54688f4c_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l1686_fc54688f4c_32)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_34 = local_t2p_l1686_fc54688f4c_32
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("factory")
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("factory")
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(1.0)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l1683_417405a233_5
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        def value_45(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return fn_resource_0_mjs_t2p_call_3277____87567ddaab(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_46 = capture0.get()
                                value_47 = _Cell(value_46)
                                value_48 = capture1.get()
                                value_49 = _Cell(value_48)
                                value_50 = capture2.get()
                                value_51 = _Cell(value_50)
                                return value_45(value_47, value_49, value_51)
                            return _Function(fn_resource_0_mjs_t2p_call_3277____87567ddaab, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_call_3277____87567ddaab), (state, capture0, capture1, capture2,))
                        value_52 = _roots.keep(value_45(value_40, value_42, value_44))
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_37, value_38, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_35, value_36, value_55)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_57 = local_t2p_l1686_fc54688f4c_32
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell("factoryVersion")
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("factoryVersion")
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(1.0)
                        _stmt_stack[-1].append(value_61)
                        value_62 = local_t2p_l1683_417405a233_5
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        def value_68(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_3335____f781514188(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_69 = capture0.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture1.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture2.get()
                                value_74 = _Cell(value_73)
                                return value_68(value_70, value_72, value_74)
                            return _Function(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_3335____f781514188, invoke, clone, state._function_code(unit_891d62c5f64a.fn_resource_0_mjs_t2p_call_3335____f781514188), (state, capture0, capture1, capture2,))
                        value_75 = _roots.keep(value_68(value_63, value_65, value_67))
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_60, value_61, value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_58, value_59, value_78)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_80 = local_t2p_l1686_fc54688f4c_32
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell("subscribeFactory")
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell("subscribeFactory")
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(2.0)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l1683_417405a233_5
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        def value_91(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_3400____692ae1a095(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_92 = capture0.get()
                                value_93 = _Cell(value_92)
                                value_94 = capture1.get()
                                value_95 = _Cell(value_94)
                                value_96 = capture2.get()
                                value_97 = _Cell(value_96)
                                return value_91(value_93, value_95, value_97)
                            return _Function(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_3400____692ae1a095, invoke, clone, state._function_code(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_3400____692ae1a095), (state, capture0, capture1, capture2,))
                        value_98 = _roots.keep(value_91(value_86, value_88, value_90))
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_83, value_84, value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_81, value_82, value_101)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_103 = local_t2p_l1686_fc54688f4c_32
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("isFactoryLive")
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell("isFactoryLive")
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(1.0)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l1683_417405a233_5
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        def value_114(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_3547____709501e4c6(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_115 = capture0.get()
                                value_116 = _Cell(value_115)
                                value_117 = capture1.get()
                                value_118 = _Cell(value_117)
                                value_119 = capture2.get()
                                value_120 = _Cell(value_119)
                                return value_114(value_116, value_118, value_120)
                            return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_3547____709501e4c6, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_3547____709501e4c6), (state, capture0, capture1, capture2,))
                        value_121 = _roots.keep(value_114(value_109, value_111, value_113))
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_106, value_107, value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_104, value_105, value_124)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_126 = local_t2p_l1686_fc54688f4c_32
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell("register")
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell("register")
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(2.0)
                        _stmt_stack[-1].append(value_130)
                        value_131 = local_t2p_l1683_417405a233_5
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        def value_137(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_3641____bcc471fac7(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_138 = capture0.get()
                                value_139 = _Cell(value_138)
                                value_140 = capture1.get()
                                value_141 = _Cell(value_140)
                                value_142 = capture2.get()
                                value_143 = _Cell(value_142)
                                return value_137(value_139, value_141, value_143)
                            return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_3641____bcc471fac7, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_3641____bcc471fac7), (state, capture0, capture1, capture2,))
                        value_144 = _roots.keep(value_137(value_132, value_134, value_136))
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_129, value_130, value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_127, value_128, value_147)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_149 = local_t2p_l1686_fc54688f4c_32
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell("isLive")
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell("isLive")
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(1.0)
                        _stmt_stack[-1].append(value_153)
                        value_154 = local_t2p_l1683_417405a233_5
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        def value_160(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_7835____95ae8d90d1(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_161 = capture0.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture1.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture2.get()
                                value_166 = _Cell(value_165)
                                return value_160(value_162, value_164, value_166)
                            return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_7835____95ae8d90d1, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_7835____95ae8d90d1), (state, capture0, capture1, capture2,))
                        value_167 = _roots.keep(value_160(value_155, value_157, value_159))
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_152, value_153, value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_150, value_151, value_170)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_172 = local_t2p_l1686_fc54688f4c_32
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = _Cell("entries")
                        _stmt_stack[-1].append(value_174)
                        value_175 = _Cell("entries")
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(1.0)
                        _stmt_stack[-1].append(value_176)
                        value_177 = local_t2p_l1683_417405a233_5
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_181)
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        def value_183(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return fn_resource_0_mjs_t2p_call_7944____7f6d1ffb54(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_184 = capture0.get()
                                value_185 = _Cell(value_184)
                                value_186 = capture1.get()
                                value_187 = _Cell(value_186)
                                value_188 = capture2.get()
                                value_189 = _Cell(value_188)
                                return value_183(value_185, value_187, value_189)
                            return _Function(fn_resource_0_mjs_t2p_call_7944____7f6d1ffb54, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_call_7944____7f6d1ffb54), (state, capture0, capture1, capture2,))
                        value_190 = _roots.keep(value_183(value_178, value_180, value_182))
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_175, value_176, value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_173, value_174, value_193)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_195 = local_t2p_l1686_fc54688f4c_32
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell("entriesOfSlot")
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell("entriesOfSlot")
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell(1.0)
                        _stmt_stack[-1].append(value_199)
                        value_200 = local_t2p_l1683_417405a233_5
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_202)
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_204)
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        def value_206(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_8007____7ade0aac67(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_207 = capture0.get()
                                value_208 = _Cell(value_207)
                                value_209 = capture1.get()
                                value_210 = _Cell(value_209)
                                value_211 = capture2.get()
                                value_212 = _Cell(value_211)
                                return value_206(value_208, value_210, value_212)
                            return _Function(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_8007____7ade0aac67, invoke, clone, state._function_code(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_8007____7ade0aac67), (state, capture0, capture1, capture2,))
                        value_213 = _roots.keep(value_206(value_201, value_203, value_205))
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_198, value_199, value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_196, value_197, value_216)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_218 = local_t2p_l1686_fc54688f4c_32
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell("spec")
                        _stmt_stack[-1].append(value_220)
                        value_221 = _Cell("spec")
                        _stmt_stack[-1].append(value_221)
                        value_222 = _Cell(1.0)
                        _stmt_stack[-1].append(value_222)
                        value_223 = local_t2p_l1683_417405a233_5
                        value_224 = _Cell(value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_225)
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_227)
                        value_228 = _Cell(value_227)
                        _stmt_stack[-1].append(value_228)
                        def value_229(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_48257737a064.fn_resource_0_mjs_t2p_call_8454____a1273cabdd(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_230 = capture0.get()
                                value_231 = _Cell(value_230)
                                value_232 = capture1.get()
                                value_233 = _Cell(value_232)
                                value_234 = capture2.get()
                                value_235 = _Cell(value_234)
                                return value_229(value_231, value_233, value_235)
                            return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_call_8454____a1273cabdd, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_call_8454____a1273cabdd), (state, capture0, capture1, capture2,))
                        value_236 = _roots.keep(value_229(value_224, value_226, value_228))
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_221, value_222, value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_219, value_220, value_239)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_241 = local_t2p_l1686_fc54688f4c_32
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = _Cell("specDynamic")
                        _stmt_stack[-1].append(value_243)
                        value_244 = _Cell("specDynamic")
                        _stmt_stack[-1].append(value_244)
                        value_245 = _Cell(1.0)
                        _stmt_stack[-1].append(value_245)
                        value_246 = local_t2p_l1683_417405a233_5
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_248)
                        value_249 = _Cell(value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_250)
                        value_251 = _Cell(value_250)
                        _stmt_stack[-1].append(value_251)
                        def value_252(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_36522bb3f655.fn_resource_0_mjs_t2p_call_8499____74bf4f3d5c(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_253 = capture0.get()
                                value_254 = _Cell(value_253)
                                value_255 = capture1.get()
                                value_256 = _Cell(value_255)
                                value_257 = capture2.get()
                                value_258 = _Cell(value_257)
                                return value_252(value_254, value_256, value_258)
                            return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_8499____74bf4f3d5c, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_8499____74bf4f3d5c), (state, capture0, capture1, capture2,))
                        value_259 = _roots.keep(value_252(value_247, value_249, value_251))
                        value_260 = _Cell(value_259)
                        _stmt_stack[-1].append(value_260)
                        value_261 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_244, value_245, value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = _Cell(value_261)
                        _stmt_stack[-1].append(value_262)
                        value_263 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_242, value_243, value_262)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_264 = local_t2p_l1686_fc54688f4c_32
                        value_265 = _Cell(value_264)
                        _stmt_stack[-1].append(value_265)
                        value_266 = _Cell("snapshot")
                        _stmt_stack[-1].append(value_266)
                        value_267 = _Cell("snapshot")
                        _stmt_stack[-1].append(value_267)
                        value_268 = _Cell(1.0)
                        _stmt_stack[-1].append(value_268)
                        value_269 = local_t2p_l1683_417405a233_5
                        value_270 = _Cell(value_269)
                        _stmt_stack[-1].append(value_270)
                        value_271 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_271)
                        value_272 = _Cell(value_271)
                        _stmt_stack[-1].append(value_272)
                        value_273 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        def value_275(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_36522bb3f655.fn_resource_0_mjs_t2p_call_8551____2b99195cdf(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_276 = capture0.get()
                                value_277 = _Cell(value_276)
                                value_278 = capture1.get()
                                value_279 = _Cell(value_278)
                                value_280 = capture2.get()
                                value_281 = _Cell(value_280)
                                return value_275(value_277, value_279, value_281)
                            return _Function(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_8551____2b99195cdf, invoke, clone, state._function_code(unit_36522bb3f655.fn_resource_0_mjs_t2p_call_8551____2b99195cdf), (state, capture0, capture1, capture2,))
                        value_282 = _roots.keep(value_275(value_270, value_272, value_274))
                        value_283 = _Cell(value_282)
                        _stmt_stack[-1].append(value_283)
                        value_284 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_267, value_268, value_283)
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        value_286 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_265, value_266, value_285)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_287 = local_t2p_l1686_fc54688f4c_32
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = _Cell("declarationEpoch")
                        _stmt_stack[-1].append(value_289)
                        value_290 = _Cell("declarationEpoch")
                        _stmt_stack[-1].append(value_290)
                        value_291 = _Cell(1.0)
                        _stmt_stack[-1].append(value_291)
                        value_292 = local_t2p_l1683_417405a233_5
                        value_293 = _Cell(value_292)
                        _stmt_stack[-1].append(value_293)
                        value_294 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_294)
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        value_296 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_296)
                        value_297 = _Cell(value_296)
                        _stmt_stack[-1].append(value_297)
                        def value_298(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_48257737a064.fn_resource_0_mjs_t2p_call_10452____5c99024a33(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_299 = capture0.get()
                                value_300 = _Cell(value_299)
                                value_301 = capture1.get()
                                value_302 = _Cell(value_301)
                                value_303 = capture2.get()
                                value_304 = _Cell(value_303)
                                return value_298(value_300, value_302, value_304)
                            return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_call_10452____5c99024a33, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_call_10452____5c99024a33), (state, capture0, capture1, capture2,))
                        value_305 = _roots.keep(value_298(value_293, value_295, value_297))
                        value_306 = _Cell(value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_290, value_291, value_306)
                        _stmt_stack[-1].append(value_307)
                        value_308 = _Cell(value_307)
                        _stmt_stack[-1].append(value_308)
                        value_309 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_288, value_289, value_308)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_310 = local_t2p_l1686_fc54688f4c_32
                        value_311 = _Cell(value_310)
                        _stmt_stack[-1].append(value_311)
                        value_312 = _Cell("subscribe")
                        _stmt_stack[-1].append(value_312)
                        value_313 = _Cell("subscribe")
                        _stmt_stack[-1].append(value_313)
                        value_314 = _Cell(2.0)
                        _stmt_stack[-1].append(value_314)
                        value_315 = local_t2p_l1683_417405a233_5
                        value_316 = _Cell(value_315)
                        _stmt_stack[-1].append(value_316)
                        value_317 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_317)
                        value_318 = _Cell(value_317)
                        _stmt_stack[-1].append(value_318)
                        value_319 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_319)
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        def value_321(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_10524____c37119fba5(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_322 = capture0.get()
                                value_323 = _Cell(value_322)
                                value_324 = capture1.get()
                                value_325 = _Cell(value_324)
                                value_326 = capture2.get()
                                value_327 = _Cell(value_326)
                                return value_321(value_323, value_325, value_327)
                            return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_10524____c37119fba5, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_10524____c37119fba5), (state, capture0, capture1, capture2,))
                        value_328 = _roots.keep(value_321(value_316, value_318, value_320))
                        value_329 = _Cell(value_328)
                        _stmt_stack[-1].append(value_329)
                        value_330 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_313, value_314, value_329)
                        _stmt_stack[-1].append(value_330)
                        value_331 = _Cell(value_330)
                        _stmt_stack[-1].append(value_331)
                        value_332 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_311, value_312, value_331)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_333 = local_t2p_l1686_fc54688f4c_32
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = _Cell("subscribeDeclaration")
                        _stmt_stack[-1].append(value_335)
                        value_336 = _Cell("subscribeDeclaration")
                        _stmt_stack[-1].append(value_336)
                        value_337 = _Cell(2.0)
                        _stmt_stack[-1].append(value_337)
                        value_338 = local_t2p_l1683_417405a233_5
                        value_339 = _Cell(value_338)
                        _stmt_stack[-1].append(value_339)
                        value_340 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_340)
                        value_341 = _Cell(value_340)
                        _stmt_stack[-1].append(value_341)
                        value_342 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_342)
                        value_343 = _Cell(value_342)
                        _stmt_stack[-1].append(value_343)
                        def value_344(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_10628____334c5d27d5(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_345 = capture0.get()
                                value_346 = _Cell(value_345)
                                value_347 = capture1.get()
                                value_348 = _Cell(value_347)
                                value_349 = capture2.get()
                                value_350 = _Cell(value_349)
                                return value_344(value_346, value_348, value_350)
                            return _Function(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_10628____334c5d27d5, invoke, clone, state._function_code(unit_2d3b924127bd.fn_resource_0_mjs_t2p_call_10628____334c5d27d5), (state, capture0, capture1, capture2,))
                        value_351 = _roots.keep(value_344(value_339, value_341, value_343))
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_336, value_337, value_352)
                        _stmt_stack[-1].append(value_353)
                        value_354 = _Cell(value_353)
                        _stmt_stack[-1].append(value_354)
                        value_355 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_334, value_335, value_354)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_356 = local_t2p_l1686_fc54688f4c_32
                        value_357 = _Cell(value_356)
                        _stmt_stack[-1].append(value_357)
                        value_358 = _Cell("getVersion")
                        _stmt_stack[-1].append(value_358)
                        value_359 = _Cell("getVersion")
                        _stmt_stack[-1].append(value_359)
                        value_360 = _Cell(1.0)
                        _stmt_stack[-1].append(value_360)
                        value_361 = local_t2p_l1683_417405a233_5
                        value_362 = _Cell(value_361)
                        _stmt_stack[-1].append(value_362)
                        value_363 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_363)
                        value_364 = _Cell(value_363)
                        _stmt_stack[-1].append(value_364)
                        value_365 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_365)
                        value_366 = _Cell(value_365)
                        _stmt_stack[-1].append(value_366)
                        def value_367(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_10765____f0d2e59a65(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_368 = capture0.get()
                                value_369 = _Cell(value_368)
                                value_370 = capture1.get()
                                value_371 = _Cell(value_370)
                                value_372 = capture2.get()
                                value_373 = _Cell(value_372)
                                return value_367(value_369, value_371, value_373)
                            return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_10765____f0d2e59a65, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_10765____f0d2e59a65), (state, capture0, capture1, capture2,))
                        value_374 = _roots.keep(value_367(value_362, value_364, value_366))
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        value_376 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_359, value_360, value_375)
                        _stmt_stack[-1].append(value_376)
                        value_377 = _Cell(value_376)
                        _stmt_stack[-1].append(value_377)
                        value_378 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_357, value_358, value_377)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_379 = local_t2p_l1686_fc54688f4c_32
                        value_380 = _Cell(value_379)
                        _stmt_stack[-1].append(value_380)
                        value_381 = _Cell("onMutate")
                        _stmt_stack[-1].append(value_381)
                        value_382 = _Cell("onMutate")
                        _stmt_stack[-1].append(value_382)
                        value_383 = _Cell(1.0)
                        _stmt_stack[-1].append(value_383)
                        value_384 = local_t2p_l1683_417405a233_5
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        value_386 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_386)
                        value_387 = _Cell(value_386)
                        _stmt_stack[-1].append(value_387)
                        value_388 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_388)
                        value_389 = _Cell(value_388)
                        _stmt_stack[-1].append(value_389)
                        def value_390(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_10822____d00d493b61(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_391 = capture0.get()
                                value_392 = _Cell(value_391)
                                value_393 = capture1.get()
                                value_394 = _Cell(value_393)
                                value_395 = capture2.get()
                                value_396 = _Cell(value_395)
                                return value_390(value_392, value_394, value_396)
                            return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_10822____d00d493b61, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_10822____d00d493b61), (state, capture0, capture1, capture2,))
                        value_397 = _roots.keep(value_390(value_385, value_387, value_389))
                        value_398 = _Cell(value_397)
                        _stmt_stack[-1].append(value_398)
                        value_399 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_382, value_383, value_398)
                        _stmt_stack[-1].append(value_399)
                        value_400 = _Cell(value_399)
                        _stmt_stack[-1].append(value_400)
                        value_401 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_380, value_381, value_400)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_402 = local_t2p_l1686_fc54688f4c_32
                        value_403 = _Cell(value_402)
                        _stmt_stack[-1].append(value_403)
                        value_404 = _Cell("reportEntryError")
                        _stmt_stack[-1].append(value_404)
                        value_405 = _Cell("reportEntryError")
                        _stmt_stack[-1].append(value_405)
                        value_406 = _Cell(4.0)
                        _stmt_stack[-1].append(value_406)
                        value_407 = local_t2p_l1683_417405a233_5
                        value_408 = _Cell(value_407)
                        _stmt_stack[-1].append(value_408)
                        value_409 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_409)
                        value_410 = _Cell(value_409)
                        _stmt_stack[-1].append(value_410)
                        value_411 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_411)
                        value_412 = _Cell(value_411)
                        _stmt_stack[-1].append(value_412)
                        def value_413(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_10908____5d273164e8(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_414 = capture0.get()
                                value_415 = _Cell(value_414)
                                value_416 = capture1.get()
                                value_417 = _Cell(value_416)
                                value_418 = capture2.get()
                                value_419 = _Cell(value_418)
                                return value_413(value_415, value_417, value_419)
                            return _Function(unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_10908____5d273164e8, invoke, clone, state._function_code(unit_6f581fc356f0.fn_resource_0_mjs_t2p_call_10908____5d273164e8), (state, capture0, capture1, capture2,))
                        value_420 = _roots.keep(value_413(value_408, value_410, value_412))
                        value_421 = _Cell(value_420)
                        _stmt_stack[-1].append(value_421)
                        value_422 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_405, value_406, value_421)
                        _stmt_stack[-1].append(value_422)
                        value_423 = _Cell(value_422)
                        _stmt_stack[-1].append(value_423)
                        value_424 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_403, value_404, value_423)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_425 = local_t2p_l1686_fc54688f4c_32
                        value_426 = _Cell(value_425)
                        _stmt_stack[-1].append(value_426)
                        value_427 = _Cell("reportFactoryError")
                        _stmt_stack[-1].append(value_427)
                        value_428 = _Cell("reportFactoryError")
                        _stmt_stack[-1].append(value_428)
                        value_429 = _Cell(3.0)
                        _stmt_stack[-1].append(value_429)
                        value_430 = local_t2p_l1683_417405a233_5
                        value_431 = _Cell(value_430)
                        _stmt_stack[-1].append(value_431)
                        value_432 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_432)
                        value_433 = _Cell(value_432)
                        _stmt_stack[-1].append(value_433)
                        value_434 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_434)
                        value_435 = _Cell(value_434)
                        _stmt_stack[-1].append(value_435)
                        def value_436(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_11190____f07211e29a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_437 = capture0.get()
                                value_438 = _Cell(value_437)
                                value_439 = capture1.get()
                                value_440 = _Cell(value_439)
                                value_441 = capture2.get()
                                value_442 = _Cell(value_441)
                                return value_436(value_438, value_440, value_442)
                            return _Function(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_11190____f07211e29a, invoke, clone, state._function_code(unit_e54da5a4103e.fn_resource_0_mjs_t2p_call_11190____f07211e29a), (state, capture0, capture1, capture2,))
                        value_443 = _roots.keep(value_436(value_431, value_433, value_435))
                        value_444 = _Cell(value_443)
                        _stmt_stack[-1].append(value_444)
                        value_445 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_428, value_429, value_444)
                        _stmt_stack[-1].append(value_445)
                        value_446 = _Cell(value_445)
                        _stmt_stack[-1].append(value_446)
                        value_447 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_426, value_427, value_446)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_448 = local_t2p_l1686_fc54688f4c_32
                        value_449 = _Cell(value_448)
                        _stmt_stack[-1].append(value_449)
                        value_450 = _Cell("onEntryError")
                        _stmt_stack[-1].append(value_450)
                        value_451 = _Cell("onEntryError")
                        _stmt_stack[-1].append(value_451)
                        value_452 = _Cell(1.0)
                        _stmt_stack[-1].append(value_452)
                        value_453 = local_t2p_l1683_417405a233_5
                        value_454 = _Cell(value_453)
                        _stmt_stack[-1].append(value_454)
                        value_455 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_455)
                        value_456 = _Cell(value_455)
                        _stmt_stack[-1].append(value_456)
                        value_457 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_457)
                        value_458 = _Cell(value_457)
                        _stmt_stack[-1].append(value_458)
                        def value_459(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_11338____4a13944b9b(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_460 = capture0.get()
                                value_461 = _Cell(value_460)
                                value_462 = capture1.get()
                                value_463 = _Cell(value_462)
                                value_464 = capture2.get()
                                value_465 = _Cell(value_464)
                                return value_459(value_461, value_463, value_465)
                            return _Function(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_11338____4a13944b9b, invoke, clone, state._function_code(unit_ea6b3ecffbf5.fn_resource_0_mjs_t2p_call_11338____4a13944b9b), (state, capture0, capture1, capture2,))
                        value_466 = _roots.keep(value_459(value_454, value_456, value_458))
                        value_467 = _Cell(value_466)
                        _stmt_stack[-1].append(value_467)
                        value_468 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_451, value_452, value_467)
                        _stmt_stack[-1].append(value_468)
                        value_469 = _Cell(value_468)
                        _stmt_stack[-1].append(value_469)
                        value_470 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_449, value_450, value_469)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_471 = local_t2p_l1686_fc54688f4c_32
                        value_472 = _Cell(value_471)
                        _stmt_stack[-1].append(value_472)
                        value_473 = _Cell("releaseEntry")
                        _stmt_stack[-1].append(value_473)
                        value_474 = _Cell("releaseEntry")
                        _stmt_stack[-1].append(value_474)
                        value_475 = _Cell(1.0)
                        _stmt_stack[-1].append(value_475)
                        value_476 = local_t2p_l1683_417405a233_5
                        value_477 = _Cell(value_476)
                        _stmt_stack[-1].append(value_477)
                        value_478 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_478)
                        value_479 = _Cell(value_478)
                        _stmt_stack[-1].append(value_479)
                        value_480 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_480)
                        value_481 = _Cell(value_480)
                        _stmt_stack[-1].append(value_481)
                        def value_482(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_48257737a064.fn_resource_0_mjs_t2p_call_11436____fc79a2f25d(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_483 = capture0.get()
                                value_484 = _Cell(value_483)
                                value_485 = capture1.get()
                                value_486 = _Cell(value_485)
                                value_487 = capture2.get()
                                value_488 = _Cell(value_487)
                                return value_482(value_484, value_486, value_488)
                            return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_call_11436____fc79a2f25d, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_call_11436____fc79a2f25d), (state, capture0, capture1, capture2,))
                        value_489 = _roots.keep(value_482(value_477, value_479, value_481))
                        value_490 = _Cell(value_489)
                        _stmt_stack[-1].append(value_490)
                        value_491 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_474, value_475, value_490)
                        _stmt_stack[-1].append(value_491)
                        value_492 = _Cell(value_491)
                        _stmt_stack[-1].append(value_492)
                        value_493 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_472, value_473, value_492)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_494 = local_t2p_l1686_fc54688f4c_32
                        value_495 = _Cell(value_494)
                        _stmt_stack[-1].append(value_495)
                        value_496 = _Cell("releaseChildren")
                        _stmt_stack[-1].append(value_496)
                        value_497 = _Cell("releaseChildren")
                        _stmt_stack[-1].append(value_497)
                        value_498 = _Cell(1.0)
                        _stmt_stack[-1].append(value_498)
                        value_499 = local_t2p_l1683_417405a233_5
                        value_500 = _Cell(value_499)
                        _stmt_stack[-1].append(value_500)
                        value_501 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_501)
                        value_502 = _Cell(value_501)
                        _stmt_stack[-1].append(value_502)
                        value_503 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_503)
                        value_504 = _Cell(value_503)
                        _stmt_stack[-1].append(value_504)
                        def value_505(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_11667____11e5223666(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_506 = capture0.get()
                                value_507 = _Cell(value_506)
                                value_508 = capture1.get()
                                value_509 = _Cell(value_508)
                                value_510 = capture2.get()
                                value_511 = _Cell(value_510)
                                return value_505(value_507, value_509, value_511)
                            return _Function(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_11667____11e5223666, invoke, clone, state._function_code(unit_fbeb2080251a.fn_resource_0_mjs_t2p_call_11667____11e5223666), (state, capture0, capture1, capture2,))
                        value_512 = _roots.keep(value_505(value_500, value_502, value_504))
                        value_513 = _Cell(value_512)
                        _stmt_stack[-1].append(value_513)
                        value_514 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_497, value_498, value_513)
                        _stmt_stack[-1].append(value_514)
                        value_515 = _Cell(value_514)
                        _stmt_stack[-1].append(value_515)
                        value_516 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_495, value_496, value_515)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_517 = local_t2p_l1686_fc54688f4c_32
                        value_518 = _Cell(value_517)
                        _stmt_stack[-1].append(value_518)
                        value_519 = _Cell("record")
                        _stmt_stack[-1].append(value_519)
                        value_520 = _Cell("record")
                        _stmt_stack[-1].append(value_520)
                        value_521 = _Cell(1.0)
                        _stmt_stack[-1].append(value_521)
                        value_522 = local_t2p_l1683_417405a233_5
                        value_523 = _Cell(value_522)
                        _stmt_stack[-1].append(value_523)
                        value_524 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_524)
                        value_525 = _Cell(value_524)
                        _stmt_stack[-1].append(value_525)
                        value_526 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_526)
                        value_527 = _Cell(value_526)
                        _stmt_stack[-1].append(value_527)
                        def value_528(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_48257737a064.fn_resource_0_mjs_t2p_call_12105____29edeb01b9(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_529 = capture0.get()
                                value_530 = _Cell(value_529)
                                value_531 = capture1.get()
                                value_532 = _Cell(value_531)
                                value_533 = capture2.get()
                                value_534 = _Cell(value_533)
                                return value_528(value_530, value_532, value_534)
                            return _Function(unit_48257737a064.fn_resource_0_mjs_t2p_call_12105____29edeb01b9, invoke, clone, state._function_code(unit_48257737a064.fn_resource_0_mjs_t2p_call_12105____29edeb01b9), (state, capture0, capture1, capture2,))
                        value_535 = _roots.keep(value_528(value_523, value_525, value_527))
                        value_536 = _Cell(value_535)
                        _stmt_stack[-1].append(value_536)
                        value_537 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_520, value_521, value_536)
                        _stmt_stack[-1].append(value_537)
                        value_538 = _Cell(value_537)
                        _stmt_stack[-1].append(value_538)
                        value_539 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_518, value_519, value_538)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_540 = local_t2p_l1686_fc54688f4c_32
                        value_541 = _Cell(value_540)
                        _stmt_stack[-1].append(value_541)
                        value_542 = _Cell("factoryRecord")
                        _stmt_stack[-1].append(value_542)
                        value_543 = _Cell("factoryRecord")
                        _stmt_stack[-1].append(value_543)
                        value_544 = _Cell(1.0)
                        _stmt_stack[-1].append(value_544)
                        value_545 = local_t2p_l1683_417405a233_5
                        value_546 = _Cell(value_545)
                        _stmt_stack[-1].append(value_546)
                        value_547 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_547)
                        value_548 = _Cell(value_547)
                        _stmt_stack[-1].append(value_548)
                        value_549 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_549)
                        value_550 = _Cell(value_549)
                        _stmt_stack[-1].append(value_550)
                        def value_551(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_12338____ce23b7d8f3(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_552 = capture0.get()
                                value_553 = _Cell(value_552)
                                value_554 = capture1.get()
                                value_555 = _Cell(value_554)
                                value_556 = capture2.get()
                                value_557 = _Cell(value_556)
                                return value_551(value_553, value_555, value_557)
                            return _Function(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_12338____ce23b7d8f3, invoke, clone, state._function_code(unit_ad0ba3e4a0c1.fn_resource_0_mjs_t2p_call_12338____ce23b7d8f3), (state, capture0, capture1, capture2,))
                        value_558 = _roots.keep(value_551(value_546, value_548, value_550))
                        value_559 = _Cell(value_558)
                        _stmt_stack[-1].append(value_559)
                        value_560 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_543, value_544, value_559)
                        _stmt_stack[-1].append(value_560)
                        value_561 = _Cell(value_560)
                        _stmt_stack[-1].append(value_561)
                        value_562 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_541, value_542, value_561)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_563 = local_t2p_l1686_fc54688f4c_32
                        value_564 = _Cell(value_563)
                        _stmt_stack[-1].append(value_564)
                        value_565 = _Cell("markFactoryDirty")
                        _stmt_stack[-1].append(value_565)
                        value_566 = _Cell("markFactoryDirty")
                        _stmt_stack[-1].append(value_566)
                        value_567 = _Cell(1.0)
                        _stmt_stack[-1].append(value_567)
                        value_568 = local_t2p_l1683_417405a233_5
                        value_569 = _Cell(value_568)
                        _stmt_stack[-1].append(value_569)
                        value_570 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_570)
                        value_571 = _Cell(value_570)
                        _stmt_stack[-1].append(value_571)
                        value_572 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_572)
                        value_573 = _Cell(value_572)
                        _stmt_stack[-1].append(value_573)
                        def value_574(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_12515____0b6f1359ff(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_575 = capture0.get()
                                value_576 = _Cell(value_575)
                                value_577 = capture1.get()
                                value_578 = _Cell(value_577)
                                value_579 = capture2.get()
                                value_580 = _Cell(value_579)
                                return value_574(value_576, value_578, value_580)
                            return _Function(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_12515____0b6f1359ff, invoke, clone, state._function_code(unit_e8a5ae1c6959.fn_resource_0_mjs_t2p_call_12515____0b6f1359ff), (state, capture0, capture1, capture2,))
                        value_581 = _roots.keep(value_574(value_569, value_571, value_573))
                        value_582 = _Cell(value_581)
                        _stmt_stack[-1].append(value_582)
                        value_583 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_566, value_567, value_582)
                        _stmt_stack[-1].append(value_583)
                        value_584 = _Cell(value_583)
                        _stmt_stack[-1].append(value_584)
                        value_585 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_564, value_565, value_584)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_586 = local_t2p_l1686_fc54688f4c_32
                        value_587 = _Cell(value_586)
                        _stmt_stack[-1].append(value_587)
                        value_588 = _Cell("markDirty")
                        _stmt_stack[-1].append(value_588)
                        value_589 = _Cell("markDirty")
                        _stmt_stack[-1].append(value_589)
                        value_590 = _Cell(2.0)
                        _stmt_stack[-1].append(value_590)
                        value_591 = local_t2p_l1683_417405a233_5
                        value_592 = _Cell(value_591)
                        _stmt_stack[-1].append(value_592)
                        value_593 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_593)
                        value_594 = _Cell(value_593)
                        _stmt_stack[-1].append(value_594)
                        value_595 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_595)
                        value_596 = _Cell(value_595)
                        _stmt_stack[-1].append(value_596)
                        def value_597(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_12634____9f02e6be3e(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_598 = capture0.get()
                                value_599 = _Cell(value_598)
                                value_600 = capture1.get()
                                value_601 = _Cell(value_600)
                                value_602 = capture2.get()
                                value_603 = _Cell(value_602)
                                return value_597(value_599, value_601, value_603)
                            return _Function(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_12634____9f02e6be3e, invoke, clone, state._function_code(unit_2a4ff9200202.fn_resource_0_mjs_t2p_call_12634____9f02e6be3e), (state, capture0, capture1, capture2,))
                        value_604 = _roots.keep(value_597(value_592, value_594, value_596))
                        value_605 = _Cell(value_604)
                        _stmt_stack[-1].append(value_605)
                        value_606 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_589, value_590, value_605)
                        _stmt_stack[-1].append(value_606)
                        value_607 = _Cell(value_606)
                        _stmt_stack[-1].append(value_607)
                        value_608 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_587, value_588, value_607)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_609 = local_t2p_l1686_fc54688f4c_32
                        value_610 = _Cell(value_609)
                        _stmt_stack[-1].append(value_610)
                        value_611 = _Cell("notifyDeclaration")
                        _stmt_stack[-1].append(value_611)
                        value_612 = _Cell("notifyDeclaration")
                        _stmt_stack[-1].append(value_612)
                        value_613 = _Cell(1.0)
                        _stmt_stack[-1].append(value_613)
                        value_614 = local_t2p_l1683_417405a233_5
                        value_615 = _Cell(value_614)
                        _stmt_stack[-1].append(value_615)
                        value_616 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_616)
                        value_617 = _Cell(value_616)
                        _stmt_stack[-1].append(value_617)
                        value_618 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_618)
                        value_619 = _Cell(value_618)
                        _stmt_stack[-1].append(value_619)
                        def value_620(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return fn_resource_0_mjs_t2p_call_12823____46fe3e1070(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_621 = capture0.get()
                                value_622 = _Cell(value_621)
                                value_623 = capture1.get()
                                value_624 = _Cell(value_623)
                                value_625 = capture2.get()
                                value_626 = _Cell(value_625)
                                return value_620(value_622, value_624, value_626)
                            return _Function(fn_resource_0_mjs_t2p_call_12823____46fe3e1070, invoke, clone, state._function_code(fn_resource_0_mjs_t2p_call_12823____46fe3e1070), (state, capture0, capture1, capture2,))
                        value_627 = _roots.keep(value_620(value_615, value_617, value_619))
                        value_628 = _Cell(value_627)
                        _stmt_stack[-1].append(value_628)
                        value_629 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_612, value_613, value_628)
                        _stmt_stack[-1].append(value_629)
                        value_630 = _Cell(value_629)
                        _stmt_stack[-1].append(value_630)
                        value_631 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_610, value_611, value_630)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_632 = local_t2p_l1686_fc54688f4c_32
                        value_633 = _Cell(value_632)
                        _stmt_stack[-1].append(value_633)
                        value_634 = _Cell("flush")
                        _stmt_stack[-1].append(value_634)
                        value_635 = _Cell("flush")
                        _stmt_stack[-1].append(value_635)
                        value_636 = _Cell(0.0)
                        _stmt_stack[-1].append(value_636)
                        value_637 = local_t2p_l1683_417405a233_5
                        value_638 = _Cell(value_637)
                        _stmt_stack[-1].append(value_638)
                        value_639 = local_t2p_l1681_d4ba3146b3_0.get()
                        _stmt_stack[-1].append(value_639)
                        value_640 = _Cell(value_639)
                        _stmt_stack[-1].append(value_640)
                        value_641 = local_t2p_l1682_9317f877b3_1.get()
                        _stmt_stack[-1].append(value_641)
                        value_642 = _Cell(value_641)
                        _stmt_stack[-1].append(value_642)
                        def value_643(capture0, capture1, capture2):
                            def invoke(argument3, argument4):
                                return unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_12896____95734f95a1(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_644 = capture0.get()
                                value_645 = _Cell(value_644)
                                value_646 = capture1.get()
                                value_647 = _Cell(value_646)
                                value_648 = capture2.get()
                                value_649 = _Cell(value_648)
                                return value_643(value_645, value_647, value_649)
                            return _Function(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_12896____95734f95a1, invoke, clone, state._function_code(unit_4c2ce7d21b60.fn_resource_0_mjs_t2p_call_12896____95734f95a1), (state, capture0, capture1, capture2,))
                        value_650 = _roots.keep(value_643(value_638, value_640, value_642))
                        value_651 = _Cell(value_650)
                        _stmt_stack[-1].append(value_651)
                        value_652 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSourceFunction_67556____092f9ef093(state, value_635, value_636, value_651)
                        _stmt_stack[-1].append(value_652)
                        value_653 = _Cell(value_652)
                        _stmt_stack[-1].append(value_653)
                        value_654 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsDefineMethod_36088____8416e59a9f(state, value_633, value_634, value_653)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_655 = local_t2p_l1683_417405a233_5
                        value_656 = _Cell(value_655)
                        _stmt_stack[-1].append(value_656)
                        value_657 = local_t2p_l1685_791d5f4095_27
                        value_658 = _Cell(value_657)
                        _stmt_stack[-1].append(value_658)
                        value_659 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_656, value_658)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_660 = local_t2p_l1685_791d5f4095_27
                    value_661 = value_660
                _roots.operands[0].append(value_661)
                return value_661
            except (_Return, _Thrown) as _stmt_error:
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
