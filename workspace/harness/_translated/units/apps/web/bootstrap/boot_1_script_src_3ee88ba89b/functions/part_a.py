# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_boot_1_script_src_mjs_t2p_fn_4729____718c48c2a8 = False
def fn_boot_1_script_src_mjs_t2p_fn_4729____718c48c2a8(state, local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1, local_t2p_l176_e12fe5541c_2, local_t2p_l177_6943ff4e80_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_4729____718c48c2a8"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_4729____718c48c2a8, unit_ac73ed8aef22
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_4729____718c48c2a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_boot_1_script_src_mjs_t2p_fn_4729____718c48c2a8 = True
    with state._heap.frame(state, (local_t2p_l174_40543aba3e_0, local_t2p_l175_9a4619eb6b_1, local_t2p_l176_e12fe5541c_2, local_t2p_l177_6943ff4e80_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l177_6943ff4e80_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("id")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                _roots.operands[0].append(value_8)
                return value_8
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_4729____fdb298ea3f = False
def fn_boot_1_script_src_mjs_t2p_call_4729____fdb298ea3f(state, local_t2p_l178_3fae759af4_0, local_t2p_l179_3f91bb9e57_1, local_t2p_l180_1b5db7117d_2, local_t2p_l181_d33c509333_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_4729____fdb298ea3f"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_4729____fdb298ea3f, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_4729____fdb298ea3f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_4729____fdb298ea3f = True
    with state._heap.frame(state, (local_t2p_l178_3fae759af4_0, local_t2p_l179_3f91bb9e57_1, local_t2p_l180_1b5db7117d_2, local_t2p_l181_d33c509333_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l181_d33c509333_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l178_3fae759af4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l179_3f91bb9e57_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l181_d33c509333_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn_boot_1_script_src_mjs_t2p_fn_4729____718c48c2a8(state, value_6, value_8, value_10, value_15)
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_6475____9f6853d299 = False
def fn_boot_1_script_src_mjs_t2p_fn_6475____9f6853d299(state, local_t2p_l384_0b8bfe78f7_0, local_t2p_l385_56d5c46ce1_1, local_t2p_l386_24bcf44e94_2, local_t2p_l387_4172b1a838_3, local_t2p_l388_6f31287587_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_6475____9f6853d299"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_6475____9f6853d299, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_6475____9f6853d299:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_boot_1_script_src_mjs_t2p_fn_6475____9f6853d299 = True
    with state._heap.frame(state, (local_t2p_l384_0b8bfe78f7_0, local_t2p_l385_56d5c46ce1_1, local_t2p_l386_24bcf44e94_2, local_t2p_l387_4172b1a838_3, local_t2p_l388_6f31287587_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("release")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l389_3da7494dc8_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = _Cell("commit")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l390_a7b6cdc305_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l388_6f31287587_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = 0.0
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_16,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_18)
                    value_19 = value_18
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_15, value_20)
                value_22 = value_21
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_24)
                if value_25:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_26 = 0.0
                                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_28)
                            value_29 = value_28
                        _roots.operands[0].append(value_29)
                        return value_29
                    except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l389_3da7494dc8_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l388_6f31287587_4.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_33)
                        value_35 = value_34
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = "object"
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_37, value_40)
                        value_42 = value_41
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l391_0a6d4143c5_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l391_0a6d4143c5_43)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = local_t2p_l391_0a6d4143c5_43
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_46)
                    if value_47:
                        value_49 = local_t2p_l388_6f31287587_4.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_50, value_52)
                        value_54 = not (value_53)
                        value_55 = value_54
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
                        _stmt_stack[-1].append(value_56)
                        value_48 = value_56
                    else:
                        value_57 = local_t2p_l391_0a6d4143c5_43
                        value_48 = value_57
                    value_58 = _roots.keep(value_48)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_59)
                if value_60:
                    value_62 = local_t2p_l388_6f31287587_4.get()
                    _stmt_stack[-1].append(value_62)
                    value_61 = value_62
                else:
                    with _roots.heap.scope_context:
                        try:
                            value_63 = 0.0
                            value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_63,))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_65)
                        value_66 = value_65
                    value_61 = value_66
                value_67 = _Cell(value_61)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_31, value_67)
            except (_Return, _Thrown) as _stmt_error:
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
                value_69 = local_t2p_l390_a7b6cdc305_12.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l389_3da7494dc8_8.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                        _stmt_stack[-1].append(value_73)
                        local_t2p_l392_0156687b58_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l392_0156687b58_73)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_75 = local_t2p_l392_0156687b58_73
                    value_76 = value_75.tag
                    value_77 = value_76 == 0
                    value_78 = value_77
                    if not value_77:
                        value_79 = local_t2p_l392_0156687b58_73
                        value_80 = value_79.tag
                        value_81 = value_80 == 1
                        value_78 = value_81
                    if value_78:
                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_83)
                        value_82 = value_83
                    else:
                        value_84 = local_t2p_l392_0156687b58_73
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell("commit")
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_85, value_86)
                        _stmt_stack[-1].append(value_87)
                        value_82 = value_87
                    value_88 = _roots.keep(value_82)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_70, value_89)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_91 = local_t2p_l389_3da7494dc8_8.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        with _roots.heap.scope_context:
                            try:
                                value_95 = 0.0
                                value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_95,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_97)
                            value_98 = value_97
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_94, value_99)
                        value_101 = value_100
                        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_101,))
                        _stmt_stack[-1].append(value_102)
                        local_t2p_l393_684f42a4bb_102 = _roots.bind(_Cell(value_102))
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_104 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_104:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_105 = local_t2p_l393_684f42a4bb_102.get()
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_106)
                                    value_108 = not (value_107)
                                    if value_108:
                                        def value_109():
                                            _stmt_stack.append([])
                                            try:
                                                value_110 = local_t2p_l389_3da7494dc8_8.get()
                                                _stmt_stack[-1].append(value_110)
                                                value_111 = _Cell(value_110)
                                                _stmt_stack[-1].append(value_111)
                                                value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_111)
                                                _stmt_stack[-1].append(value_112)
                                                value_113 = _Cell(value_112)
                                                _stmt_stack[-1].append(value_113)
                                                value_114 = _Cell("version")
                                                _stmt_stack[-1].append(value_114)
                                                value_115 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_113, value_114)
                                                _stmt_stack[-1].append(value_115)
                                                value_116 = _Cell(value_115)
                                                _stmt_stack[-1].append(value_116)
                                                value_117 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_116)
                                                value_118 = value_117
                                                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                                                _stmt_stack[-1].append(value_119)
                                                value_120 = _Cell(value_119)
                                                _stmt_stack[-1].append(value_120)
                                                value_121 = "string"
                                                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
                                                _stmt_stack[-1].append(value_122)
                                                value_123 = _Cell(value_122)
                                                _stmt_stack[-1].append(value_123)
                                                value_124 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_120, value_123)
                                                value_125 = not (value_124)
                                                value_126 = value_125
                                                value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_126,))
                                                _stmt_stack[-1].append(value_127)
                                                local_t2p_l393_684f42a4bb_102.value = value_127
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_109()
                                    else:
                                        def value_128():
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
                                        value_128()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_129 = local_t2p_l393_684f42a4bb_102.get()
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_130)
                                    value_132 = not (value_131)
                                    if value_132:
                                        def value_133():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_134 = local_t2p_l390_a7b6cdc305_12.get()
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = _Cell(value_134)
                                                        _stmt_stack[-1].append(value_135)
                                                        value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135)
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = _Cell(value_136)
                                                        _stmt_stack[-1].append(value_137)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_138 = 0.0
                                                                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_138,))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_140)
                                                            value_141 = value_140
                                                        value_142 = _Cell(value_141)
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_137, value_142)
                                                        value_144 = not (value_143)
                                                        value_145 = value_144
                                                        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_145,))
                                                        _stmt_stack[-1].append(value_146)
                                                        local_t2p_l394_ee865972b1_146 = value_146
                                                        _roots.scopes[-1].append(local_t2p_l394_ee865972b1_146)
                                                    value_148 = local_t2p_l394_ee865972b1_146
                                                    value_149 = _Cell(value_148)
                                                    _stmt_stack[-1].append(value_149)
                                                    value_150 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_149)
                                                    if value_150:
                                                        value_152 = local_t2p_l390_a7b6cdc305_12.get()
                                                        _stmt_stack[-1].append(value_152)
                                                        value_153 = _Cell(value_152)
                                                        _stmt_stack[-1].append(value_153)
                                                        value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153)
                                                        _stmt_stack[-1].append(value_154)
                                                        value_155 = _Cell(value_154)
                                                        _stmt_stack[-1].append(value_155)
                                                        value_156 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_155)
                                                        value_157 = value_156
                                                        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
                                                        _stmt_stack[-1].append(value_158)
                                                        value_159 = _Cell(value_158)
                                                        _stmt_stack[-1].append(value_159)
                                                        value_160 = "string"
                                                        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
                                                        _stmt_stack[-1].append(value_161)
                                                        value_162 = _Cell(value_161)
                                                        _stmt_stack[-1].append(value_162)
                                                        value_163 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_159, value_162)
                                                        value_164 = not (value_163)
                                                        value_165 = value_164
                                                        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_165,))
                                                        _stmt_stack[-1].append(value_166)
                                                        value_151 = value_166
                                                    else:
                                                        value_167 = local_t2p_l394_ee865972b1_146
                                                        value_151 = value_167
                                                    value_168 = _roots.keep(value_151)
                                                local_t2p_l393_684f42a4bb_102.value = value_168
                                        value_133()
                                    else:
                                        def value_169():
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
                                        value_169()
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
                    value_170 = local_t2p_l393_684f42a4bb_102.get()
                    _stmt_stack[-1].append(value_170)
                    value_171 = value_170
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_172)
                if value_173:
                    try:
                        value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _roots.operands[0].append(value_174)
                        return value_174
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_175 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_175)
                        local_t2p_l395_a63f6b0a08_175 = value_175
                        _roots.scopes[-1].append(local_t2p_l395_a63f6b0a08_175)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_177 = local_t2p_l395_a63f6b0a08_175
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = _Cell("version")
                        _stmt_stack[-1].append(value_179)
                        value_180 = local_t2p_l389_3da7494dc8_8.get()
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = _Cell("version")
                        _stmt_stack[-1].append(value_184)
                        value_185 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_183, value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_178, value_179, value_186)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_188 = local_t2p_l395_a63f6b0a08_175
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = local_t2p_l390_a7b6cdc305_12.get()
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        with _roots.heap.scope_context:
                            try:
                                value_194 = 0.0
                                value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_194,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_196)
                            value_197 = value_196
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_193, value_198)
                        value_200 = value_199
                        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_200,))
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_202)
                        if value_203:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_205 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_205)
                                    local_t2p_l396_9ca710b6bd_205 = value_205
                                    _roots.scopes[-1].append(local_t2p_l396_9ca710b6bd_205)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_207 = local_t2p_l396_9ca710b6bd_205
                                value_208 = value_207
                            value_204 = value_208
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_209 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_209)
                                    local_t2p_l397_42544d1d8d_209 = value_209
                                    _roots.scopes[-1].append(local_t2p_l397_42544d1d8d_209)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_211 = local_t2p_l397_42544d1d8d_209
                                    value_212 = _Cell(value_211)
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = _Cell("commit")
                                    _stmt_stack[-1].append(value_213)
                                    value_214 = local_t2p_l390_a7b6cdc305_12.get()
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = _Cell(value_214)
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_215)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = _Cell(value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_212, value_213, value_217)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_219 = local_t2p_l397_42544d1d8d_209
                                value_220 = value_219
                            value_204 = value_220
                        value_221 = _Cell(value_204)
                        _stmt_stack[-1].append(value_221)
                        value_222 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_189, value_221)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_223 = local_t2p_l395_a63f6b0a08_175
                    value_224 = value_223
                _roots.operands[0].append(value_224)
                return value_224
            except (_Return, _Thrown) as _stmt_error:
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
                value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_225)
                return value_225
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_fn_9376____a5a620f7fb = False
def fn_boot_1_script_src_mjs_t2p_fn_9376____a5a620f7fb(state, local_t2p_l438_aa2616c465_0, local_t2p_l439_3c123da189_1, local_t2p_l440_8d797c0d3a_2, local_t2p_l441_8510a59661_3, local_t2p_l442_981916214f_4, local_t2p_l443_7cdff1acde_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_9376____a5a620f7fb"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_9376____a5a620f7fb, unit_232313f05355, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_9376____a5a620f7fb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_fn_9376____a5a620f7fb = True
    with state._heap.frame(state, (local_t2p_l438_aa2616c465_0, local_t2p_l439_3c123da189_1, local_t2p_l440_8d797c0d3a_2, local_t2p_l441_8510a59661_3, local_t2p_l442_981916214f_4, local_t2p_l443_7cdff1acde_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_7 = local_t2p_l442_981916214f_4.get()
                                local_t2p_l444_0c7325cf67_7 = value_7
                                _roots.scopes[-1].append(local_t2p_l444_0c7325cf67_7)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_9 = local_t2p_l444_0c7325cf67_7
                            value_10 = value_9.tag
                            value_11 = value_10 == 0
                            value_12 = value_11
                            if not value_11:
                                value_13 = local_t2p_l444_0c7325cf67_7
                                value_14 = value_13.tag
                                value_15 = value_14 == 1
                                value_12 = value_15
                            if value_12:
                                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_17)
                                value_16 = value_17
                            else:
                                value_18 = local_t2p_l444_0c7325cf67_7
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell("version")
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                                _stmt_stack[-1].append(value_21)
                                value_16 = value_21
                            value_22 = _roots.keep(value_16)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        with _roots.heap.scope_context:
                            try:
                                value_24 = local_t2p_l443_7cdff1acde_5.get()
                                local_t2p_l445_8af2c7bced_24 = value_24
                                _roots.scopes[-1].append(local_t2p_l445_8af2c7bced_24)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = local_t2p_l445_8af2c7bced_24
                            value_27 = value_26.tag
                            value_28 = value_27 == 0
                            value_29 = value_28
                            if not value_28:
                                value_30 = local_t2p_l445_8af2c7bced_24
                                value_31 = value_30.tag
                                value_32 = value_31 == 1
                                value_29 = value_32
                            if value_29:
                                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_34)
                                value_33 = value_34
                            else:
                                value_35 = local_t2p_l445_8af2c7bced_24
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell("version")
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                                _stmt_stack[-1].append(value_38)
                                value_33 = value_38
                            value_39 = _roots.keep(value_33)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_23, value_40)
                        value_42 = value_41
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l446_a340583acc_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l446_a340583acc_43)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = local_t2p_l446_a340583acc_43
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_46)
                    if value_47:
                        with _roots.heap.scope_context:
                            try:
                                value_49 = local_t2p_l442_981916214f_4.get()
                                local_t2p_l447_55e12650b7_49 = value_49
                                _roots.scopes[-1].append(local_t2p_l447_55e12650b7_49)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_51 = local_t2p_l447_55e12650b7_49
                            value_52 = value_51.tag
                            value_53 = value_52 == 0
                            value_54 = value_53
                            if not value_53:
                                value_55 = local_t2p_l447_55e12650b7_49
                                value_56 = value_55.tag
                                value_57 = value_56 == 1
                                value_54 = value_57
                            if value_54:
                                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_59)
                                value_58 = value_59
                            else:
                                value_60 = local_t2p_l447_55e12650b7_49
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = _Cell("commit")
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_61, value_62)
                                _stmt_stack[-1].append(value_63)
                                value_58 = value_63
                            value_64 = _roots.keep(value_58)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = local_t2p_l443_7cdff1acde_5.get()
                                local_t2p_l448_5962b1b3fa_66 = value_66
                                _roots.scopes[-1].append(local_t2p_l448_5962b1b3fa_66)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_68 = local_t2p_l448_5962b1b3fa_66
                            value_69 = value_68.tag
                            value_70 = value_69 == 0
                            value_71 = value_70
                            if not value_70:
                                value_72 = local_t2p_l448_5962b1b3fa_66
                                value_73 = value_72.tag
                                value_74 = value_73 == 1
                                value_71 = value_74
                            if value_71:
                                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_76)
                                value_75 = value_76
                            else:
                                value_77 = local_t2p_l448_5962b1b3fa_66
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell("commit")
                                _stmt_stack[-1].append(value_79)
                                value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_78, value_79)
                                _stmt_stack[-1].append(value_80)
                                value_75 = value_80
                            value_81 = _roots.keep(value_75)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_65, value_82)
                        value_84 = value_83
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_84,))
                        _stmt_stack[-1].append(value_85)
                        value_48 = value_85
                    else:
                        value_86 = local_t2p_l446_a340583acc_43
                        value_48 = value_86
                    value_87 = _roots.keep(value_48)
                _roots.operands[0].append(value_87)
                return value_87
            except (_Return, _Thrown) as _stmt_error:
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
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_88)
                return value_88
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_caed156e04 = False
def fn_boot_1_script_src_mjs_t2p_async_10590_10_caed156e04(state, local_t2p_l478_ae37251f97_0) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_10590_10_caed156e04"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_caed156e04, unit_06e791b0c2d8, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_caed156e04:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_10590_10_caed156e04 = True
    with state._heap.frame(state, (local_t2p_l478_ae37251f97_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l478_ae37251f97_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l478_ae37251f97_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("runtime_10671")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_8, value_10)
                value_12 = not (value_11)
                value_13 = value_12
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l478_ae37251f97_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19():
                    def invoke(argument0):
                        return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_10590_10_8b46f758a8(state, _Cell(argument0))
                    def clone():
                        return value_19()
                    return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_10590_10_8b46f758a8, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_10590_10_8b46f758a8), (state, ))
                value_20 = _roots.keep(value_19())
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_21)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_11576____236ddfee33 = False
def fn_boot_1_script_src_mjs_t2p_call_11576____236ddfee33(state, local_t2p_l577_ad277bd12b_0, local_t2p_l578_3cf192e1e4_1, local_t2p_l579_5663c96628_2, local_t2p_l580_2e3b90f1e5_3, local_t2p_l581_a21ccbd132_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_11576____236ddfee33"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_11576____236ddfee33, unit_2a1fc5025fbf, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_11576____236ddfee33:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_11576____236ddfee33 = True
    with state._heap.frame(state, (local_t2p_l577_ad277bd12b_0, local_t2p_l578_3cf192e1e4_1, local_t2p_l579_5663c96628_2, local_t2p_l580_2e3b90f1e5_3, local_t2p_l581_a21ccbd132_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l577_ad277bd12b_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l581_a21ccbd132_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l578_3cf192e1e4_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l579_5663c96628_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l580_2e3b90f1e5_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l581_a21ccbd132_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_fn_11576____194a8f7335(state, value_7, value_9, value_11, value_13, value_15, value_20)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_13398____a734cd03b2 = False
def fn_boot_1_script_src_mjs_t2p_call_13398____a734cd03b2(state, local_t2p_l589_4a5b73129b_0, local_t2p_l590_c8a82b8591_1, local_t2p_l591_f4ccb114d8_2, local_t2p_l592_8741627745_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_13398____a734cd03b2"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_13398____a734cd03b2, unit_c5fed1039dd5, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_13398____a734cd03b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_call_13398____a734cd03b2 = True
    with state._heap.frame(state, (local_t2p_l589_4a5b73129b_0, local_t2p_l590_c8a82b8591_1, local_t2p_l591_f4ccb114d8_2, local_t2p_l592_8741627745_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l592_8741627745_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l589_4a5b73129b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l590_c8a82b8591_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l591_f4ccb114d8_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l592_8741627745_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_f68633390839.fn_boot_1_script_src_mjs_t2p_fn_13398____edf3300d40(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_21268____59bd958196 = False
def fn_boot_1_script_src_mjs_t2p_call_21268____59bd958196(state, local_t2p_l645_e74e9d1d11_0, local_t2p_l646_9f9576e58c_1, local_t2p_l647_f7fab69391_2, local_t2p_l648_ad779565a6_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_21268____59bd958196"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_21268____59bd958196, unit_a1c2deaa9dde, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_21268____59bd958196:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_21268____59bd958196 = True
    with state._heap.frame(state, (local_t2p_l645_e74e9d1d11_0, local_t2p_l646_9f9576e58c_1, local_t2p_l647_f7fab69391_2, local_t2p_l648_ad779565a6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l648_ad779565a6_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l645_e74e9d1d11_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l646_9f9576e58c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l647_f7fab69391_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l648_ad779565a6_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_fn_21268____9a5a997d92(state, value_6, value_8, value_10, value_12, value_17)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_22255_22_e7b585a0be = False
def fn_boot_1_script_src_mjs_t2p_async_22255_22_e7b585a0be(state, local_t2p_l806_16615175a1_0) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_22255_22_e7b585a0be"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_22255_22_e7b585a0be, unit_4546ae49b926, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_22255_22_e7b585a0be:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_22255_22_e7b585a0be = True
    with state._heap.frame(state, (local_t2p_l806_16615175a1_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l806_16615175a1_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("result_22282")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("result")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, value_4, value_5, value_6)
            except (_Return, _Thrown) as _stmt_error:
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
                value_8 = local_t2p_l806_16615175a1_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke(argument0):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_22255_22_e150e17c07(state, _Cell(argument0))
                    def clone():
                        return value_10()
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_22255_22_e150e17c07, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_22255_22_e150e17c07), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_7410_775_461f2fd9c2 = False
def fn_boot_1_script_src_mjs_t2p_async_7410_775_461f2fd9c2(state, local_t2p_l987_128bf4d0e4_0, local_t2p_l988_22dce53925_1, local_t2p_l989_7163d6439f_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_7410_775_461f2fd9c2"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_7410_775_461f2fd9c2, unit_3d0c4d3b503e, unit_4546ae49b926, unit_a28d0c353178, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_7410_775_461f2fd9c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_7410_775_461f2fd9c2 = True
    with state._heap.frame(state, (local_t2p_l987_128bf4d0e4_0, local_t2p_l988_22dce53925_1, local_t2p_l989_7163d6439f_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l989_7163d6439f_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_6)
                        local_t2p_l990_71e5d6f3a1_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l990_71e5d6f3a1_6)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_8 = local_t2p_l990_71e5d6f3a1_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("url")
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l989_7163d6439f_2.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("url_7422")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_9, value_10, value_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = local_t2p_l990_71e5d6f3a1_6
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l989_7163d6439f_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l987_128bf4d0e4_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l988_22dce53925_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                def value_27(capture0, capture1):
                    def invoke(argument2):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_7410_775_8657848ea3(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        return value_27(value_29, value_31)
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_7410_775_8657848ea3, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_7410_775_8657848ea3), (state, capture0, capture1,))
                value_32 = _roots.keep(value_27(value_24, value_26))
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_33)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_7410_744_2e612387b2 = False
def fn_boot_1_script_src_mjs_t2p_async_7410_744_2e612387b2(state, local_t2p_l1076_f52cbb6b74_0, local_t2p_l1077_62f6da52b6_1, local_t2p_l1078_67d9741ce8_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_7410_744_2e612387b2"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_7410_744_2e612387b2, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_7410_744_2e612387b2:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_7410_744_2e612387b2 = True
    with state._heap.frame(state, (local_t2p_l1076_f52cbb6b74_0, local_t2p_l1077_62f6da52b6_1, local_t2p_l1078_67d9741ce8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1078_67d9741ce8_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1078_67d9741ce8_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_8859_911_d8e1f8ebed = False
def fn_boot_1_script_src_mjs_t2p_async_8859_911_d8e1f8ebed(state, local_t2p_l1398_3ea74f2555_0, local_t2p_l1399_366d1f1bdd_1, local_t2p_l1400_13202c67ed_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_8859_911_d8e1f8ebed"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_8859_911_d8e1f8ebed, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_8859_911_d8e1f8ebed:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_8859_911_d8e1f8ebed = True
    with state._heap.frame(state, (local_t2p_l1398_3ea74f2555_0, local_t2p_l1399_366d1f1bdd_1, local_t2p_l1400_13202c67ed_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1400_13202c67ed_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1400_13202c67ed_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_8859_895_0696cb9994 = False
def fn_boot_1_script_src_mjs_t2p_async_8859_895_0696cb9994(state, local_t2p_l1452_e5cf3b933a_0, local_t2p_l1453_f235627b99_1, local_t2p_l1454_ea662182fb_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_8859_895_0696cb9994"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_8859_895_0696cb9994, unit_58ae29564c0d, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_8859_895_0696cb9994:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_8859_895_0696cb9994 = True
    with state._heap.frame(state, (local_t2p_l1452_e5cf3b933a_0, local_t2p_l1453_f235627b99_1, local_t2p_l1454_ea662182fb_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1454_ea662182fb_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l1454_ea662182fb_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1452_e5cf3b933a_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1453_f235627b99_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke(argument2):
                        return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_8859_894_e0922d4b39(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _Cell(value_15)
                        value_17 = capture1.get()
                        value_18 = _Cell(value_17)
                        return value_14(value_16, value_18)
                    return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_8859_894_e0922d4b39, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_8859_894_e0922d4b39), (state, capture0, capture1,))
                value_19 = _roots.keep(value_14(value_11, value_13))
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_5, value_9, value_20)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_8859_895_649ae436dd = False
def fn_boot_1_script_src_mjs_t2p_async_8859_895_649ae436dd(state, local_t2p_l1455_12aa55b642_0, local_t2p_l1456_c9ca9afa10_1, local_t2p_l1457_fed9838c88_2) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_8859_895_649ae436dd"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_8859_895_649ae436dd, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_8859_895_649ae436dd:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_8859_895_649ae436dd = True
    with state._heap.frame(state, (local_t2p_l1455_12aa55b642_0, local_t2p_l1456_c9ca9afa10_1, local_t2p_l1457_fed9838c88_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1457_fed9838c88_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Promise")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(True)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l1458_85e10000f8_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1458_85e10000f8_8)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_10 = local_t2p_l1458_85e10000f8_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "allSettled"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l1459_5bea5bb229_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1459_5bea5bb229_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l1458_85e10000f8_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l1459_5bea5bb229_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l1460_7bb92ece33_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l1460_7bb92ece33_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l1460_7bb92ece33_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l1458_85e10000f8_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l1459_5bea5bb229_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l1457_fed9838c88_2.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("disposals")
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _roots.keep(_Vector([value_35], 1))
                            local_t2p_l1461_aebc4dd60f_36 = _roots.bind(_Cell(value_36))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l1461_aebc4dd60f_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_43)
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l1457_fed9838c88_2.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l1455_12aa55b642_0.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l1456_c9ca9afa10_1.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51(capture0, capture1):
                    def invoke(argument2):
                        return fn_boot_1_script_src_mjs_t2p_async_8859_895_0696cb9994(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture1.get()
                        value_55 = _Cell(value_54)
                        return value_51(value_53, value_55)
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_8859_895_0696cb9994, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_8859_895_0696cb9994), (state, capture0, capture1,))
                value_56 = _roots.keep(value_51(value_48, value_50))
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_46, value_57)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_9693____188d7dfa15 = False
def fn_boot_1_script_src_mjs_t2p_call_9693____188d7dfa15(state, local_t2p_l1551_ca47dee3aa_0, local_t2p_l1552_aea2c7e525_1, local_t2p_l1553_65593a3de1_2, local_t2p_l1554_cf2f9aaa97_3, local_t2p_l1555_c640b6518d_4, local_t2p_l1556_7a531d00b9_5, local_t2p_l1557_d39b357e03_6):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_9693____188d7dfa15"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_9693____188d7dfa15, unit_8312887ac02f
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_9693____188d7dfa15:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        _linked_fn_boot_1_script_src_mjs_t2p_call_9693____188d7dfa15 = True
    with state._heap.frame(state, (local_t2p_l1551_ca47dee3aa_0, local_t2p_l1552_aea2c7e525_1, local_t2p_l1553_65593a3de1_2, local_t2p_l1554_cf2f9aaa97_3, local_t2p_l1555_c640b6518d_4, local_t2p_l1556_7a531d00b9_5, local_t2p_l1557_d39b357e03_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1551_ca47dee3aa_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1552_aea2c7e525_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1553_65593a3de1_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1557_d39b357e03_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1554_cf2f9aaa97_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1555_c640b6518d_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_fn_9693____24c4e4c8d0(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_10937____ddf96bf18f = False
def fn_boot_1_script_src_mjs_t2p_fn_10937____ddf96bf18f(state, local_t2p_l1741_52cb2ec999_0, local_t2p_l1742_86d2310fff_1, local_t2p_l1743_be3afb5a83_2, local_t2p_l1744_8831f91762_3, local_t2p_l1745_aac493346b_4, local_t2p_l1746_0f8e5d6a4a_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_10937____ddf96bf18f"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_10937____ddf96bf18f, unit_82fe66313db2, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_10937____ddf96bf18f:
        from pcc_js.runtime.units.runtime_source import private_fields_6e200e0c66 as unit_82fe66313db2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_fn_10937____ddf96bf18f = True
    with state._heap.frame(state, (local_t2p_l1741_52cb2ec999_0, local_t2p_l1742_86d2310fff_1, local_t2p_l1743_be3afb5a83_2, local_t2p_l1744_8831f91762_3, local_t2p_l1745_aac493346b_4, local_t2p_l1746_0f8e5d6a4a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l1742_86d2310fff_1.get()
                        local_t2p_l1747_13cc937230_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1747_13cc937230_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_9 = local_t2p_l1746_0f8e5d6a4a_5.get()
                            local_t2p_l1748_bf64237973_9 = value_9
                            _roots.scopes[-1].append(local_t2p_l1748_bf64237973_9)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l1747_13cc937230_7
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = local_t2p_l1741_52cb2ec999_0.get()
                            _stmt_stack[-1].append(value_13)
                            value_14 = _Cell(value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell("#value")
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l1748_bf64237973_9
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_82fe66313db2.fn_t2p_rt_private_fields_ts_jsPrivateFieldS_9642e06c59(state, value_12, value_14, value_15, value_17)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_19 = local_t2p_l1748_bf64237973_9
                        value_20 = value_19
                    value_21 = _roots.keep(value_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_22)
                return value_22
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_call_13086____b1150692b2 = False
def fn_boot_1_script_src_mjs_t2p_call_13086____b1150692b2(state, local_t2p_l2071_b6da5a1728_0, local_t2p_l2072_1a51a01082_1, local_t2p_l2073_d9ae32f1cd_2, local_t2p_l2074_aa09c032c7_3, local_t2p_l2075_a1551d4a7a_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_13086____b1150692b2"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_13086____b1150692b2, unit_75a536f41d06
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_13086____b1150692b2:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        _linked_fn_boot_1_script_src_mjs_t2p_call_13086____b1150692b2 = True
    with state._heap.frame(state, (local_t2p_l2071_b6da5a1728_0, local_t2p_l2072_1a51a01082_1, local_t2p_l2073_d9ae32f1cd_2, local_t2p_l2074_aa09c032c7_3, local_t2p_l2075_a1551d4a7a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2071_b6da5a1728_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2072_1a51a01082_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2073_d9ae32f1cd_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2074_aa09c032c7_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_method_13086___ec3ff94116(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_13127____880643964a = False
def fn_boot_1_script_src_mjs_t2p_call_13127____880643964a(state, local_t2p_l2084_d8c24e59da_0, local_t2p_l2085_1636a98ccb_1, local_t2p_l2086_1afdb1e639_2, local_t2p_l2087_7ab6240dc0_3, local_t2p_l2088_c9c74dd12a_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_13127____880643964a"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_13127____880643964a, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_13127____880643964a:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_call_13127____880643964a = True
    with state._heap.frame(state, (local_t2p_l2084_d8c24e59da_0, local_t2p_l2085_1636a98ccb_1, local_t2p_l2086_1afdb1e639_2, local_t2p_l2087_7ab6240dc0_3, local_t2p_l2088_c9c74dd12a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2084_d8c24e59da_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2085_1636a98ccb_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2086_1afdb1e639_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2087_7ab6240dc0_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f68633390839.fn_boot_1_script_src_mjs_t2p_method_13127___81e5a87352(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_13701____b438d17961 = False
def fn_boot_1_script_src_mjs_t2p_call_13701____b438d17961(state, local_t2p_l2152_c7ee8a98fe_0, local_t2p_l2153_4c8d611b52_1, local_t2p_l2154_e34bf3a406_2, local_t2p_l2155_4d58ccb075_3, local_t2p_l2156_3417de69d5_4, local_t2p_l2157_93a8b1c3f5_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_13701____b438d17961"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_13701____b438d17961, unit_4546ae49b926
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_13701____b438d17961:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        _linked_fn_boot_1_script_src_mjs_t2p_call_13701____b438d17961 = True
    with state._heap.frame(state, (local_t2p_l2152_c7ee8a98fe_0, local_t2p_l2153_4c8d611b52_1, local_t2p_l2154_e34bf3a406_2, local_t2p_l2155_4d58ccb075_3, local_t2p_l2156_3417de69d5_4, local_t2p_l2157_93a8b1c3f5_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2152_c7ee8a98fe_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2153_4c8d611b52_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2157_93a8b1c3f5_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2154_e34bf3a406_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2155_4d58ccb075_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_fn_13701____2feb58c30d(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_boot_1_script_src_mjs_t2p_method_14149___dce0c8b5a0 = False
def fn_boot_1_script_src_mjs_t2p_method_14149___dce0c8b5a0(state, local_t2p_l2191_fdd3f9dae6_0, local_t2p_l2192_5d1ef80db9_1, local_t2p_l2193_ac1846a32d_2, local_t2p_l2194_af407fae4f_3, local_t2p_l2195_c3c4fc91dd_4, local_t2p_l2196_3c6419624f_5, local_t2p_l2197_874d0bf6f4_6, local_t2p_l2198_0cc618c779_7, local_t2p_l2199_cf8cf7ed6a_8, local_t2p_l2200_6ccf5f0f22_9, local_t2p_l2201_f1a41e2beb_10, local_t2p_l2202_b1dbdc3107_11):
    "Generated function: fn_boot_1_script_src_mjs_t2p_method_14149___dce0c8b5a0"
    global _linked_fn_boot_1_script_src_mjs_t2p_method_14149___dce0c8b5a0, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_14149___dce0c8b5a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_method_14149___dce0c8b5a0 = True
    with state._heap.frame(state, (local_t2p_l2191_fdd3f9dae6_0, local_t2p_l2192_5d1ef80db9_1, local_t2p_l2193_ac1846a32d_2, local_t2p_l2194_af407fae4f_3, local_t2p_l2195_c3c4fc91dd_4, local_t2p_l2196_3c6419624f_5, local_t2p_l2197_874d0bf6f4_6, local_t2p_l2198_0cc618c779_7, local_t2p_l2199_cf8cf7ed6a_8, local_t2p_l2200_6ccf5f0f22_9, local_t2p_l2201_f1a41e2beb_10, local_t2p_l2202_b1dbdc3107_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l2202_b1dbdc3107_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("release")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("change")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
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
            try:
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_20)
                return value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn_boot_1_script_src_mjs_t2p_call_14149____d60433a26c(state, local_t2p_l2203_03124d8564_0, local_t2p_l2204_b1cee2ea92_1, local_t2p_l2205_6b8e7f2aa9_2, local_t2p_l2206_50b2a06aa9_3, local_t2p_l2207_7e6b794f58_4, local_t2p_l2208_2e513eded3_5, local_t2p_l2209_153e489c1a_6, local_t2p_l2210_b4a30a906c_7, local_t2p_l2211_88f19e068a_8, local_t2p_l2212_cbd54913f3_9, local_t2p_l2213_3f617efb4d_10, local_t2p_l2214_f5d40c78d1_11, local_t2p_l2215_cc92003ec6_12):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_14149____d60433a26c"
    with state._heap.frame(state, (local_t2p_l2203_03124d8564_0, local_t2p_l2204_b1cee2ea92_1, local_t2p_l2205_6b8e7f2aa9_2, local_t2p_l2206_50b2a06aa9_3, local_t2p_l2207_7e6b794f58_4, local_t2p_l2208_2e513eded3_5, local_t2p_l2209_153e489c1a_6, local_t2p_l2210_b4a30a906c_7, local_t2p_l2211_88f19e068a_8, local_t2p_l2212_cbd54913f3_9, local_t2p_l2213_3f617efb4d_10, local_t2p_l2214_f5d40c78d1_11, local_t2p_l2215_cc92003ec6_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l2203_03124d8564_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2204_b1cee2ea92_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2205_6b8e7f2aa9_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l2206_50b2a06aa9_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2207_7e6b794f58_4.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l2208_2e513eded3_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2209_153e489c1a_6.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l2210_b4a30a906c_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l2211_88f19e068a_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l2212_cbd54913f3_9.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l2213_3f617efb4d_10.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l2214_f5d40c78d1_11.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = fn_boot_1_script_src_mjs_t2p_method_14149___dce0c8b5a0(state, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37)
                _stmt_stack[-1].append(value_38)
                _roots.operands[0].append(value_38)
                return value_38
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_15260_15_53aefccb7c = False
def fn_boot_1_script_src_mjs_t2p_async_15260_15_53aefccb7c(state, local_t2p_l2344_70d877a1d5_0, local_t2p_l2345_cd29fafb41_1, local_t2p_l2346_a1a331084c_2, local_t2p_l2347_7bbaf5969e_3, local_t2p_l2348_bc727b0b5f_4, local_t2p_l2349_f13839ddf0_5) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_15260_15_53aefccb7c"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_15260_15_53aefccb7c, unit_37e901b13eb8, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_15260_15_53aefccb7c:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_15260_15_53aefccb7c = True
    with state._heap.frame(state, (local_t2p_l2344_70d877a1d5_0, local_t2p_l2345_cd29fafb41_1, local_t2p_l2346_a1a331084c_2, local_t2p_l2347_7bbaf5969e_3, local_t2p_l2348_bc727b0b5f_4, local_t2p_l2349_f13839ddf0_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l2349_f13839ddf0_5.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("revisions")
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l2350_da6fda5d85_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l2350_da6fda5d85_12)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_14 = local_t2p_l2350_da6fda5d85_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "set"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2351_6554d40a5d_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2351_6554d40a5d_19)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_21 = local_t2p_l2350_da6fda5d85_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l2351_6554d40a5d_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l2352_17d3714f0e_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l2352_17d3714f0e_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l2352_17d3714f0e_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l2350_da6fda5d85_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l2351_6554d40a5d_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_33 = local_t2p_l2349_f13839ddf0_5.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("row_15673")
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_34, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("id")
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l2349_f13839ddf0_5.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell("row_15673")
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_42, value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("rev")
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_45, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _roots.keep(_Vector([value_40, value_48], 2))
                            local_t2p_l2353_543e622721_49 = _roots.bind(_Cell(value_49))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_51 = _roots.keep(local_t2p_l2353_543e622721_49)
                        value_52 = value_51
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_28, value_30, value_32, value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = value_54
            except (_Return, _Thrown) as _stmt_error:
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
                value_56 = local_t2p_l2349_f13839ddf0_5.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l2344_70d877a1d5_0.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l2345_cd29fafb41_1.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l2346_a1a331084c_2.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l2347_7bbaf5969e_3.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l2348_bc727b0b5f_4.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                def value_68(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_15260_15_d2978557c8(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_69 = capture0.get()
                        value_70 = _storage._copy_e18b50ad06c684(value_69, True)
                        value_71 = _Cell(value_70)
                        value_72 = capture1.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture2.get()
                        value_75 = _storage._copy_e18b50ad06c684(value_74, True)
                        value_76 = _Cell(value_75)
                        value_77 = capture3.get()
                        value_78 = _storage._copy_e18b50ad06c684(value_77, True)
                        value_79 = _Cell(value_78)
                        value_80 = capture4.get()
                        value_81 = _Cell(value_80)
                        return value_68(value_71, value_73, value_76, value_79, value_81)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_15260_15_d2978557c8, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_15260_15_d2978557c8), (state, capture0, capture1, capture2, capture3, capture4,))
                value_82 = _roots.keep(value_68(value_59, value_61, value_63, value_65, value_67))
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_57, value_83)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_15597____064cc82dc1 = False
def fn_boot_1_script_src_mjs_t2p_fn_15597____064cc82dc1(state, local_t2p_l2412_688feffcb4_0, local_t2p_l2413_9752f6d49a_1, local_t2p_l2414_3b0b36a685_2, local_t2p_l2415_94af04defd_3, local_t2p_l2416_b193d931da_4, local_t2p_l2417_81cac4db57_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_15597____064cc82dc1"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_15597____064cc82dc1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_15597____064cc82dc1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_15597____064cc82dc1 = True
    with state._heap.frame(state, (local_t2p_l2412_688feffcb4_0, local_t2p_l2413_9752f6d49a_1, local_t2p_l2414_3b0b36a685_2, local_t2p_l2415_94af04defd_3, local_t2p_l2416_b193d931da_4, local_t2p_l2417_81cac4db57_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l2413_9752f6d49a_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("managed")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l2418_b1236133c1_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l2418_b1236133c1_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_12 = local_t2p_l2418_b1236133c1_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "has"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l2419_b020fd77bd_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l2419_b020fd77bd_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l2418_b1236133c1_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l2419_b020fd77bd_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l2420_5f8d40f5de_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l2420_5f8d40f5de_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l2420_5f8d40f5de_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l2418_b1236133c1_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l2419_b020fd77bd_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l2417_81cac4db57_5.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("id")
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _roots.keep(_Vector([value_35], 1))
                            local_t2p_l2421_01107d367e_36 = _roots.bind(_Cell(value_36))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l2421_01107d367e_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_43)
                value_45 = not (value_44)
                value_46 = value_45
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_46,))
                _stmt_stack[-1].append(value_47)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_call_15399____0b632bfcf6 = False
def fn_boot_1_script_src_mjs_t2p_call_15399____0b632bfcf6(state, local_t2p_l2519_b42d282cda_0, local_t2p_l2520_16dbdfcc6a_1, local_t2p_l2521_f60809a409_2, local_t2p_l2522_df9b567791_3, local_t2p_l2523_477ecb10a0_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_15399____0b632bfcf6"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_15399____0b632bfcf6, unit_58ae29564c0d, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_15399____0b632bfcf6:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_15399____0b632bfcf6 = True
    with state._heap.frame(state, (local_t2p_l2519_b42d282cda_0, local_t2p_l2520_16dbdfcc6a_1, local_t2p_l2521_f60809a409_2, local_t2p_l2522_df9b567791_3, local_t2p_l2523_477ecb10a0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2519_b42d282cda_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2523_477ecb10a0_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2520_16dbdfcc6a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2521_f60809a409_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2523_477ecb10a0_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_fn_15399____b566d02ad8(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_15283_15_a4ae5059fe = False
def fn_boot_1_script_src_mjs_t2p_async_15283_15_a4ae5059fe(state, local_t2p_l2544_88d7b321d3_0, local_t2p_l2545_8807af011f_1, local_t2p_l2546_dce6c42f17_2, local_t2p_l2547_3033cc2a87_3) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_15283_15_a4ae5059fe"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_15283_15_a4ae5059fe, unit_2f7e39581062, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_15283_15_a4ae5059fe:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_15283_15_a4ae5059fe = True
    with state._heap.frame(state, (local_t2p_l2544_88d7b321d3_0, local_t2p_l2545_8807af011f_1, local_t2p_l2546_dce6c42f17_2, local_t2p_l2547_3033cc2a87_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2547_3033cc2a87_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2547_3033cc2a87_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2544_88d7b321d3_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2545_8807af011f_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2546_dce6c42f17_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                def value_17(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_15283_15_9b1adb70a3(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_18 = capture0.get()
                        value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _storage._copy_e18b50ad06c684(value_21, True)
                        value_23 = _Cell(value_22)
                        value_24 = capture2.get()
                        value_25 = _Cell(value_24)
                        return value_17(value_20, value_23, value_25)
                    return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_15283_15_9b1adb70a3, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_15283_15_9b1adb70a3), (state, capture0, capture1, capture2,))
                value_26 = _roots.keep(value_17(value_12, value_14, value_16))
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_6, value_10, value_27)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_7cf57d4ec0 = False
def fn_boot_1_script_src_mjs_t2p_async_16379_16_7cf57d4ec0(state, local_t2p_l2925_dc1e7ef6a5_0, local_t2p_l2926_6ab9830b34_1, local_t2p_l2927_e8a0277a4c_2, local_t2p_l2928_99ec78c52f_3, local_t2p_l2929_f30514be7d_4) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_16379_16_7cf57d4ec0"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_7cf57d4ec0, unit_2a1fc5025fbf, unit_757fa30fdc3a, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_7cf57d4ec0:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_16379_16_7cf57d4ec0 = True
    with state._heap.frame(state, (local_t2p_l2925_dc1e7ef6a5_0, local_t2p_l2926_6ab9830b34_1, local_t2p_l2927_e8a0277a4c_2, local_t2p_l2928_99ec78c52f_3, local_t2p_l2929_f30514be7d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2929_f30514be7d_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_9)
                if value_10:
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2929_f30514be7d_4.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = local_t2p_l2925_dc1e7ef6a5_0.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l2926_6ab9830b34_1.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2927_e8a0277a4c_2.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l2928_99ec78c52f_3.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        def value_21(capture0, capture1, capture2, capture3):
                            def invoke(argument4):
                                return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_16379_16_ed3b388004(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                            def clone():
                                value_22 = capture0.get()
                                value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                                value_24 = _Cell(value_23)
                                value_25 = capture1.get()
                                value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                                value_27 = _Cell(value_26)
                                value_28 = capture2.get()
                                value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                                value_30 = _Cell(value_29)
                                value_31 = capture3.get()
                                value_32 = _Cell(value_31)
                                return value_21(value_24, value_27, value_30, value_32)
                            return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_16379_16_ed3b388004, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_16379_16_ed3b388004), (state, capture0, capture1, capture2, capture3,))
                        value_33 = _roots.keep(value_21(value_14, value_16, value_18, value_20))
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_34)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_36 = local_t2p_l2929_f30514be7d_4.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l2925_dc1e7ef6a5_0.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l2926_6ab9830b34_1.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l2927_e8a0277a4c_2.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l2928_99ec78c52f_3.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        def value_46(capture0, capture1, capture2, capture3):
                            def invoke(argument4):
                                return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_16379_16_91ac4514c8(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                            def clone():
                                value_47 = capture0.get()
                                value_48 = _storage._copy_e18b50ad06c684(value_47, True)
                                value_49 = _Cell(value_48)
                                value_50 = capture1.get()
                                value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                                value_52 = _Cell(value_51)
                                value_53 = capture2.get()
                                value_54 = _storage._copy_e18b50ad06c684(value_53, True)
                                value_55 = _Cell(value_54)
                                value_56 = capture3.get()
                                value_57 = _Cell(value_56)
                                return value_46(value_49, value_52, value_55, value_57)
                            return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_16379_16_91ac4514c8, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_16379_16_91ac4514c8), (state, capture0, capture1, capture2, capture3,))
                        value_58 = _roots.keep(value_46(value_39, value_41, value_43, value_45))
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_37, value_59)
                    except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_call_16874____b220ebb1b7 = False
def fn_boot_1_script_src_mjs_t2p_call_16874____b220ebb1b7(state, local_t2p_l3065_4cc9e4b2f3_0, local_t2p_l3066_e09aba16e3_1, local_t2p_l3067_6697fd0620_2, local_t2p_l3068_29f7341b4e_3, local_t2p_l3069_82e2dd8596_4, local_t2p_l3070_3c97677913_5, local_t2p_l3071_13aeff033f_6, local_t2p_l3072_0e774b8190_7, local_t2p_l3073_c6859974d5_8, local_t2p_l3074_088d5522ce_9, local_t2p_l3075_6087d86eba_10, local_t2p_l3076_2d7ffab9e3_11, local_t2p_l3077_38f4d7bd52_12):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_16874____b220ebb1b7"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_16874____b220ebb1b7, unit_75a536f41d06, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_16874____b220ebb1b7:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_16874____b220ebb1b7 = True
    with state._heap.frame(state, (local_t2p_l3065_4cc9e4b2f3_0, local_t2p_l3066_e09aba16e3_1, local_t2p_l3067_6697fd0620_2, local_t2p_l3068_29f7341b4e_3, local_t2p_l3069_82e2dd8596_4, local_t2p_l3070_3c97677913_5, local_t2p_l3071_13aeff033f_6, local_t2p_l3072_0e774b8190_7, local_t2p_l3073_c6859974d5_8, local_t2p_l3074_088d5522ce_9, local_t2p_l3075_6087d86eba_10, local_t2p_l3076_2d7ffab9e3_11, local_t2p_l3077_38f4d7bd52_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3065_4cc9e4b2f3_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3066_e09aba16e3_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3067_6697fd0620_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3068_29f7341b4e_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3069_82e2dd8596_4.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l3070_3c97677913_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3071_13aeff033f_6.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l3072_0e774b8190_7.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l3073_c6859974d5_8.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l3074_088d5522ce_9.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l3075_6087d86eba_10.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l3076_2d7ffab9e3_11.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l3077_38f4d7bd52_12.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(0.0)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_method_16874___6b958492c2(state, value_15, value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_42)
                _stmt_stack[-1].append(value_43)
                _roots.operands[0].append(value_43)
                return value_43
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17654_17_8b20025b2e = False
def fn_boot_1_script_src_mjs_t2p_async_17654_17_8b20025b2e(state, local_t2p_l3376_4739abbcce_0, local_t2p_l3377_341d354dee_1, local_t2p_l3378_58aed99cc7_2, local_t2p_l3379_48cb190f7e_3, local_t2p_l3380_1cb33f4ac3_4, local_t2p_l3381_f96a8287c5_5, local_t2p_l3382_7dea389c6c_6, local_t2p_l3383_f5da89935e_7, local_t2p_l3384_6e52bfec22_8, local_t2p_l3385_0b80a254b6_9, local_t2p_l3386_3f66ed46ab_10, local_t2p_l3387_ae16cd964f_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17654_17_8b20025b2e"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17654_17_8b20025b2e, unit_757fa30fdc3a, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17654_17_8b20025b2e:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_17654_17_8b20025b2e = True
    with state._heap.frame(state, (local_t2p_l3376_4739abbcce_0, local_t2p_l3377_341d354dee_1, local_t2p_l3378_58aed99cc7_2, local_t2p_l3379_48cb190f7e_3, local_t2p_l3380_1cb33f4ac3_4, local_t2p_l3381_f96a8287c5_5, local_t2p_l3382_7dea389c6c_6, local_t2p_l3383_f5da89935e_7, local_t2p_l3384_6e52bfec22_8, local_t2p_l3385_0b80a254b6_9, local_t2p_l3386_3f66ed46ab_10, local_t2p_l3387_ae16cd964f_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3387_ae16cd964f_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3387_ae16cd964f_11.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3376_4739abbcce_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3377_341d354dee_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3378_58aed99cc7_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l3379_48cb190f7e_3.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3380_1cb33f4ac3_4.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l3381_f96a8287c5_5.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l3382_7dea389c6c_6.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l3383_f5da89935e_7.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l3384_6e52bfec22_8.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l3385_0b80a254b6_9.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l3386_3f66ed46ab_10.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                def value_41(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_17654_17_79311b0b2b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_42 = capture0.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture1.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture2.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture3.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture4.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture5.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture6.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture7.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture8.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture9.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture10.get()
                        value_63 = _Cell(value_62)
                        return value_41(value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63)
                    return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_17654_17_79311b0b2b, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_17654_17_79311b0b2b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_64 = _roots.keep(value_41(value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40))
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_14, value_18, value_65)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17654_17_08b320d8c5 = False
def fn_boot_1_script_src_mjs_t2p_async_17654_17_08b320d8c5(state, local_t2p_l3456_e2f22c3609_0, local_t2p_l3457_b763ec8194_1, local_t2p_l3458_696b705923_2, local_t2p_l3459_74a0134125_3, local_t2p_l3460_6f95e04e75_4, local_t2p_l3461_0318d228cb_5, local_t2p_l3462_c8c926eca0_6, local_t2p_l3463_1e9ec76b6c_7, local_t2p_l3464_8349e618b6_8, local_t2p_l3465_85793c6c64_9, local_t2p_l3466_787f682176_10, local_t2p_l3467_f6af81faf5_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17654_17_08b320d8c5"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17654_17_08b320d8c5, unit_2f7e39581062, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17654_17_08b320d8c5:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_17654_17_08b320d8c5 = True
    with state._heap.frame(state, (local_t2p_l3456_e2f22c3609_0, local_t2p_l3457_b763ec8194_1, local_t2p_l3458_696b705923_2, local_t2p_l3459_74a0134125_3, local_t2p_l3460_6f95e04e75_4, local_t2p_l3461_0318d228cb_5, local_t2p_l3462_c8c926eca0_6, local_t2p_l3463_1e9ec76b6c_7, local_t2p_l3464_8349e618b6_8, local_t2p_l3465_85793c6c64_9, local_t2p_l3466_787f682176_10, local_t2p_l3467_f6af81faf5_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3467_f6af81faf5_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("options_17678")
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3467_f6af81faf5_11.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_14, value_15, value_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l3467_f6af81faf5_11.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3456_e2f22c3609_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l3457_b763ec8194_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3458_696b705923_2.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l3459_74a0134125_3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l3460_6f95e04e75_4.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l3461_0318d228cb_5.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l3462_c8c926eca0_6.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l3463_1e9ec76b6c_7.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l3464_8349e618b6_8.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l3465_85793c6c64_9.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l3466_787f682176_10.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                def value_45(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_17654_17_b6a98526eb(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_46 = capture0.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture1.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture2.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture3.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture4.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture5.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture6.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture7.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture8.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture9.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture10.get()
                        value_67 = _Cell(value_66)
                        return value_45(value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67)
                    return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_17654_17_b6a98526eb, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_17654_17_b6a98526eb), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_68 = _roots.keep(value_45(value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44))
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_69)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_0e33d65039 = False
def fn_boot_1_script_src_mjs_t2p_async_17828_18_0e33d65039(state, local_t2p_l3609_e91a0c825a_0, local_t2p_l3610_62dade459a_1, local_t2p_l3611_5ec9bcf85d_2, local_t2p_l3612_339e56eea8_3, local_t2p_l3613_08e2632442_4, local_t2p_l3614_5a9ae36de9_5, local_t2p_l3615_762fe5fef4_6, local_t2p_l3616_30c472a6d6_7, local_t2p_l3617_f52e1ae3e7_8, local_t2p_l3618_becba5c361_9, local_t2p_l3619_f4fffda9e6_10, local_t2p_l3620_a5f518218e_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17828_18_0e33d65039"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_0e33d65039, unit_2a1fc5025fbf, unit_2f7e39581062, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_0e33d65039:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_0e33d65039 = True
    with state._heap.frame(state, (local_t2p_l3609_e91a0c825a_0, local_t2p_l3610_62dade459a_1, local_t2p_l3611_5ec9bcf85d_2, local_t2p_l3612_339e56eea8_3, local_t2p_l3613_08e2632442_4, local_t2p_l3614_5a9ae36de9_5, local_t2p_l3615_762fe5fef4_6, local_t2p_l3616_30c472a6d6_7, local_t2p_l3617_f52e1ae3e7_8, local_t2p_l3618_becba5c361_9, local_t2p_l3619_f4fffda9e6_10, local_t2p_l3620_a5f518218e_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3620_a5f518218e_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l3620_a5f518218e_11.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l3609_e91a0c825a_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l3610_62dade459a_1.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l3611_5ec9bcf85d_2.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l3612_339e56eea8_3.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l3613_08e2632442_4.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l3614_5a9ae36de9_5.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l3615_762fe5fef4_6.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l3616_30c472a6d6_7.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l3617_f52e1ae3e7_8.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l3618_becba5c361_9.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l3619_f4fffda9e6_10.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        def value_42(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                            def invoke(argument11):
                                return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_17828_18_417a28974b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                            def clone():
                                value_43 = capture0.get()
                                value_44 = _Cell(value_43)
                                value_45 = capture1.get()
                                value_46 = _Cell(value_45)
                                value_47 = capture2.get()
                                value_48 = _Cell(value_47)
                                value_49 = capture3.get()
                                value_50 = _Cell(value_49)
                                value_51 = capture4.get()
                                value_52 = _Cell(value_51)
                                value_53 = capture5.get()
                                value_54 = _Cell(value_53)
                                value_55 = capture6.get()
                                value_56 = _Cell(value_55)
                                value_57 = capture7.get()
                                value_58 = _Cell(value_57)
                                value_59 = capture8.get()
                                value_60 = _Cell(value_59)
                                value_61 = capture9.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture10.get()
                                value_64 = _Cell(value_63)
                                return value_42(value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64)
                            return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_17828_18_417a28974b, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_17828_18_417a28974b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                        value_65 = _roots.keep(value_42(value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41))
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_66)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_68 = local_t2p_l3620_a5f518218e_11.get()
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l3609_e91a0c825a_0.get()
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l3610_62dade459a_1.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l3611_5ec9bcf85d_2.get()
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = local_t2p_l3612_339e56eea8_3.get()
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = local_t2p_l3613_08e2632442_4.get()
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = local_t2p_l3614_5a9ae36de9_5.get()
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = local_t2p_l3615_762fe5fef4_6.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = local_t2p_l3616_30c472a6d6_7.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = local_t2p_l3617_f52e1ae3e7_8.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = local_t2p_l3618_becba5c361_9.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = local_t2p_l3619_f4fffda9e6_10.get()
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        def value_92(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                            def invoke(argument11):
                                return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_17828_18_da7ea47339(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                            def clone():
                                value_93 = capture0.get()
                                value_94 = _Cell(value_93)
                                value_95 = capture1.get()
                                value_96 = _Cell(value_95)
                                value_97 = capture2.get()
                                value_98 = _Cell(value_97)
                                value_99 = capture3.get()
                                value_100 = _Cell(value_99)
                                value_101 = capture4.get()
                                value_102 = _Cell(value_101)
                                value_103 = capture5.get()
                                value_104 = _Cell(value_103)
                                value_105 = capture6.get()
                                value_106 = _Cell(value_105)
                                value_107 = capture7.get()
                                value_108 = _Cell(value_107)
                                value_109 = capture8.get()
                                value_110 = _Cell(value_109)
                                value_111 = capture9.get()
                                value_112 = _Cell(value_111)
                                value_113 = capture10.get()
                                value_114 = _Cell(value_113)
                                return value_92(value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114)
                            return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_17828_18_da7ea47339, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_17828_18_da7ea47339), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                        value_115 = _roots.keep(value_92(value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91))
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_69, value_116)
                    except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_bc17699f8c = False
def fn_boot_1_script_src_mjs_t2p_async_17828_18_bc17699f8c(state, local_t2p_l3742_3b1f60c196_0, local_t2p_l3743_f95a2ebc6f_1, local_t2p_l3744_d36a152cdc_2, local_t2p_l3745_742bdf7deb_3, local_t2p_l3746_72f22738e9_4, local_t2p_l3747_6cc147f393_5, local_t2p_l3748_2ca975e932_6, local_t2p_l3749_ddf729d1cf_7, local_t2p_l3750_ca245db5a2_8, local_t2p_l3751_d7472ef9a3_9, local_t2p_l3752_44b396f017_10, local_t2p_l3753_73125dc865_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17828_18_bc17699f8c"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_bc17699f8c, unit_35b2ee1751ba, unit_3d0c4d3b503e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_bc17699f8c:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_17828_18_bc17699f8c = True
    with state._heap.frame(state, (local_t2p_l3742_3b1f60c196_0, local_t2p_l3743_f95a2ebc6f_1, local_t2p_l3744_d36a152cdc_2, local_t2p_l3745_742bdf7deb_3, local_t2p_l3746_72f22738e9_4, local_t2p_l3747_6cc147f393_5, local_t2p_l3748_2ca975e932_6, local_t2p_l3749_ddf729d1cf_7, local_t2p_l3750_ca245db5a2_8, local_t2p_l3751_d7472ef9a3_9, local_t2p_l3752_44b396f017_10, local_t2p_l3753_73125dc865_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3753_73125dc865_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l3753_73125dc865_11.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("modules")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l3754_1cc061d93d_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l3754_1cc061d93d_20)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_22 = local_t2p_l3754_1cc061d93d_20
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = "import"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l3755_eeeb5850e9_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l3755_eeeb5850e9_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = local_t2p_l3754_1cc061d93d_20
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l3755_eeeb5850e9_27
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_30, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l3756_84c7eec08c_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l3756_84c7eec08c_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = local_t2p_l3756_84c7eec08c_33
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l3754_1cc061d93d_20
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l3755_eeeb5850e9_27
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_41 = local_t2p_l3753_73125dc865_11.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell("id_17842")
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_42, value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = ""
                            value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_49)
                                    local_t2p_l3757_2a1483c944_49 = value_49
                                    _roots.scopes[-1].append(local_t2p_l3757_2a1483c944_49)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_51 = local_t2p_l3757_2a1483c944_49
                                value_52 = value_51
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _roots.keep(_Vector([value_45, value_48, value_53], 3))
                            local_t2p_l3758_ab56c9a8a7_54 = _roots.bind(_Cell(value_54))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_56 = _roots.keep(local_t2p_l3758_ab56c9a8a7_54)
                        value_57 = value_56
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_36, value_38, value_40, value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = value_59
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_14, value_61)
            except (_Return, _Thrown) as _stmt_error:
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
                value_63 = local_t2p_l3753_73125dc865_11.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l3742_3b1f60c196_0.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l3743_f95a2ebc6f_1.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l3744_d36a152cdc_2.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l3745_742bdf7deb_3.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l3746_72f22738e9_4.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l3747_6cc147f393_5.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l3748_2ca975e932_6.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l3749_ddf729d1cf_7.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l3750_ca245db5a2_8.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l3751_d7472ef9a3_9.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l3752_44b396f017_10.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                def value_87(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_17828_18_26c991fb85(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_88 = capture0.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture1.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture2.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture3.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture4.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture5.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture6.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture7.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture8.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture9.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture10.get()
                        value_109 = _Cell(value_108)
                        return value_87(value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_17828_18_26c991fb85, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_17828_18_26c991fb85), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_110 = _roots.keep(value_87(value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86))
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_64, value_111)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_7f3a8a0128 = False
def fn_boot_1_script_src_mjs_t2p_async_17828_17_7f3a8a0128(state, local_t2p_l3840_a6c43235c6_0, local_t2p_l3841_36d9ac32e6_1, local_t2p_l3842_f330ca5038_2, local_t2p_l3843_43470a6081_3, local_t2p_l3844_202d9632a3_4, local_t2p_l3845_213399563f_5, local_t2p_l3846_7a872309e4_6, local_t2p_l3847_641b28ce8b_7, local_t2p_l3848_003e90cef7_8, local_t2p_l3849_6c519710f3_9, local_t2p_l3850_aa3d3e0563_10, local_t2p_l3851_455b25c2f8_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17828_17_7f3a8a0128"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_7f3a8a0128, unit_2f7e39581062, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_7f3a8a0128:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_7f3a8a0128 = True
    with state._heap.frame(state, (local_t2p_l3840_a6c43235c6_0, local_t2p_l3841_36d9ac32e6_1, local_t2p_l3842_f330ca5038_2, local_t2p_l3843_43470a6081_3, local_t2p_l3844_202d9632a3_4, local_t2p_l3845_213399563f_5, local_t2p_l3846_7a872309e4_6, local_t2p_l3847_641b28ce8b_7, local_t2p_l3848_003e90cef7_8, local_t2p_l3849_6c519710f3_9, local_t2p_l3850_aa3d3e0563_10, local_t2p_l3851_455b25c2f8_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l3851_455b25c2f8_11.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l3852_b82dc57332_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l3852_b82dc57332_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l3852_b82dc57332_15
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "releaseConfig"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l3853_5291c51fc2_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l3853_5291c51fc2_22)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_24 = local_t2p_l3852_b82dc57332_15
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l3853_5291c51fc2_22
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l3854_210158c21c_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l3854_210158c21c_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = local_t2p_l3854_210158c21c_28
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l3852_b82dc57332_15
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l3853_5291c51fc2_22
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_36 = local_t2p_l3851_455b25c2f8_11.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("id_17842")
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_37, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _roots.keep(_Vector([value_40], 1))
                            local_t2p_l3855_1a51f03080_41 = _roots.bind(_Cell(value_41))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_43 = _roots.keep(local_t2p_l3855_1a51f03080_41)
                        value_44 = value_43
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_31, value_33, value_35, value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = value_46
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l3851_455b25c2f8_11.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l3840_a6c43235c6_0.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l3841_36d9ac32e6_1.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l3842_f330ca5038_2.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l3843_43470a6081_3.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l3844_202d9632a3_4.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l3845_213399563f_5.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l3846_7a872309e4_6.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l3847_641b28ce8b_7.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l3848_003e90cef7_8.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l3849_6c519710f3_9.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l3850_aa3d3e0563_10.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                def value_72(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_17828_18_620674774d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_73 = capture0.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture1.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture2.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture3.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture4.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture5.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture6.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture7.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture8.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture9.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture10.get()
                        value_94 = _Cell(value_93)
                        return value_72(value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94)
                    return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_17828_18_620674774d, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_17828_18_620674774d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_95 = _roots.keep(value_72(value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71))
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_49, value_96)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_7b296b2cad = False
def fn_boot_1_script_src_mjs_t2p_async_17828_17_7b296b2cad(state, local_t2p_l3896_ec5103c7eb_0, local_t2p_l3897_bbf548d1f6_1, local_t2p_l3898_dcfdfad600_2, local_t2p_l3899_0f9c71178a_3, local_t2p_l3900_dcea64ea88_4, local_t2p_l3901_9c516daf3a_5, local_t2p_l3902_759ce84f36_6, local_t2p_l3903_70d35cc4c7_7, local_t2p_l3904_b9f590ac35_8, local_t2p_l3905_2e8af64e2f_9, local_t2p_l3906_1172a91ae2_10, local_t2p_l3907_0850f2baa0_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17828_17_7b296b2cad"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_7b296b2cad, unit_a1c2deaa9dde, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_7b296b2cad:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_7b296b2cad = True
    with state._heap.frame(state, (local_t2p_l3896_ec5103c7eb_0, local_t2p_l3897_bbf548d1f6_1, local_t2p_l3898_dcfdfad600_2, local_t2p_l3899_0f9c71178a_3, local_t2p_l3900_dcea64ea88_4, local_t2p_l3901_9c516daf3a_5, local_t2p_l3902_759ce84f36_6, local_t2p_l3903_70d35cc4c7_7, local_t2p_l3904_b9f590ac35_8, local_t2p_l3905_2e8af64e2f_9, local_t2p_l3906_1172a91ae2_10, local_t2p_l3907_0850f2baa0_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3907_0850f2baa0_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3907_0850f2baa0_11.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3896_ec5103c7eb_0.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3897_bbf548d1f6_1.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3898_dcfdfad600_2.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l3899_0f9c71178a_3.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3900_dcea64ea88_4.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l3901_9c516daf3a_5.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l3902_759ce84f36_6.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l3903_70d35cc4c7_7.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l3904_b9f590ac35_8.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l3905_2e8af64e2f_9.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l3906_1172a91ae2_10.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                def value_41(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_17828_17_18501a069c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_42 = capture0.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture1.get()
                        value_45 = _Cell(value_44)
                        value_46 = capture2.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture3.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture4.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture5.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture6.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture7.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture8.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture9.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture10.get()
                        value_63 = _Cell(value_62)
                        return value_41(value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_17828_17_18501a069c, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_17828_17_18501a069c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_64 = _roots.keep(value_41(value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40))
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_14, value_18, value_65)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_c0387aa2f5 = False
def fn_boot_1_script_src_mjs_t2p_async_17828_17_c0387aa2f5(state, local_t2p_l3988_cbc3aed77e_0, local_t2p_l3989_04040d5027_1, local_t2p_l3990_3d98eaecdf_2, local_t2p_l3991_efba53eae9_3, local_t2p_l3992_857a8a6be4_4, local_t2p_l3993_6f50e87a91_5, local_t2p_l3994_9c532acf9c_6, local_t2p_l3995_07528b0b93_7, local_t2p_l3996_fa46208a0f_8, local_t2p_l3997_04cf8d28bd_9, local_t2p_l3998_9b8deb3704_10, local_t2p_l3999_ec311db76f_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17828_17_c0387aa2f5"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_c0387aa2f5, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_c0387aa2f5:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_c0387aa2f5 = True
    with state._heap.frame(state, (local_t2p_l3988_cbc3aed77e_0, local_t2p_l3989_04040d5027_1, local_t2p_l3990_3d98eaecdf_2, local_t2p_l3991_efba53eae9_3, local_t2p_l3992_857a8a6be4_4, local_t2p_l3993_6f50e87a91_5, local_t2p_l3994_9c532acf9c_6, local_t2p_l3995_07528b0b93_7, local_t2p_l3996_fa46208a0f_8, local_t2p_l3997_04cf8d28bd_9, local_t2p_l3998_9b8deb3704_10, local_t2p_l3999_ec311db76f_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l3999_ec311db76f_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3999_ec311db76f_11.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("@t2:async:17845:17848:parameterInput")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_14, value_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l3999_ec311db76f_11.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3988_cbc3aed77e_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l3989_04040d5027_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3990_3d98eaecdf_2.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l3991_efba53eae9_3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l3992_857a8a6be4_4.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l3993_6f50e87a91_5.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l3994_9c532acf9c_6.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l3995_07528b0b93_7.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l3996_fa46208a0f_8.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l3997_04cf8d28bd_9.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l3998_9b8deb3704_10.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                def value_45(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_17828_17_08eed147b4(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_46 = capture0.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture1.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture2.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture3.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture4.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture5.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture6.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture7.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture8.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture9.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture10.get()
                        value_67 = _Cell(value_66)
                        return value_45(value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_17828_17_08eed147b4, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_17828_17_08eed147b4), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_68 = _roots.keep(value_45(value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44))
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_69)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_98627b268f = False
def fn_boot_1_script_src_mjs_t2p_async_17828_17_98627b268f(state, local_t2p_l4024_f129c921a3_0, local_t2p_l4025_1d416618bb_1, local_t2p_l4026_e2bfe6575d_2, local_t2p_l4027_06e90fddc7_3, local_t2p_l4028_2bf7fb68eb_4, local_t2p_l4029_c1ef29d10a_5, local_t2p_l4030_06ea4d9bad_6, local_t2p_l4031_c2581fdbaf_7, local_t2p_l4032_d1822dac58_8, local_t2p_l4033_de467397e7_9, local_t2p_l4034_243144205d_10, local_t2p_l4035_c0d797d6c3_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17828_17_98627b268f"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_98627b268f, unit_06e791b0c2d8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_98627b268f:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_17828_17_98627b268f = True
    with state._heap.frame(state, (local_t2p_l4024_f129c921a3_0, local_t2p_l4025_1d416618bb_1, local_t2p_l4026_e2bfe6575d_2, local_t2p_l4027_06e90fddc7_3, local_t2p_l4028_2bf7fb68eb_4, local_t2p_l4029_c1ef29d10a_5, local_t2p_l4030_06ea4d9bad_6, local_t2p_l4031_c2581fdbaf_7, local_t2p_l4032_d1822dac58_8, local_t2p_l4033_de467397e7_9, local_t2p_l4034_243144205d_10, local_t2p_l4035_c0d797d6c3_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4035_c0d797d6c3_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("entry_17836")
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4035_c0d797d6c3_11.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_14, value_15, value_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l4035_c0d797d6c3_11.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l4024_f129c921a3_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l4025_1d416618bb_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l4026_e2bfe6575d_2.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l4027_06e90fddc7_3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l4028_2bf7fb68eb_4.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l4029_c1ef29d10a_5.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l4030_06ea4d9bad_6.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l4031_c2581fdbaf_7.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l4032_d1822dac58_8.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l4033_de467397e7_9.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l4034_243144205d_10.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                def value_45(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_17828_17_56774b02f2(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_46 = capture0.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture1.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture2.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture3.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture4.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture5.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture6.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture7.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture8.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture9.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture10.get()
                        value_67 = _Cell(value_66)
                        return value_45(value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67)
                    return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_17828_17_56774b02f2, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_17828_17_56774b02f2), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_68 = _roots.keep(value_45(value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44))
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_69)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_b914992cf4 = False
def fn_boot_1_script_src_mjs_t2p_async_18342_19_b914992cf4(state, local_t2p_l4197_5c10c27231_0, local_t2p_l4198_1b4684e31d_1, local_t2p_l4199_b8f3c66a10_2, local_t2p_l4200_dc48b5a89f_3, local_t2p_l4201_3d7a34f2fb_4, local_t2p_l4202_8dcf1794ad_5, local_t2p_l4203_cdc76169cd_6, local_t2p_l4204_c571535157_7, local_t2p_l4205_92b1be2e19_8, local_t2p_l4206_a283c9cde2_9, local_t2p_l4207_6dbb198d4e_10, local_t2p_l4208_f232ab0629_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_19_b914992cf4"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_b914992cf4, unit_a28d0c353178, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_b914992cf4:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_19_b914992cf4 = True
    with state._heap.frame(state, (local_t2p_l4197_5c10c27231_0, local_t2p_l4198_1b4684e31d_1, local_t2p_l4199_b8f3c66a10_2, local_t2p_l4200_dc48b5a89f_3, local_t2p_l4201_3d7a34f2fb_4, local_t2p_l4202_8dcf1794ad_5, local_t2p_l4203_cdc76169cd_6, local_t2p_l4204_c571535157_7, local_t2p_l4205_92b1be2e19_8, local_t2p_l4206_a283c9cde2_9, local_t2p_l4207_6dbb198d4e_10, local_t2p_l4208_f232ab0629_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4208_f232ab0629_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("error_19955")
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4208_f232ab0629_11.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_14, value_15, value_19)
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l4208_f232ab0629_11.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l4197_5c10c27231_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l4198_1b4684e31d_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l4199_b8f3c66a10_2.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l4200_dc48b5a89f_3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l4201_3d7a34f2fb_4.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l4202_8dcf1794ad_5.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l4203_cdc76169cd_6.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l4204_c571535157_7.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l4205_92b1be2e19_8.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l4206_a283c9cde2_9.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l4207_6dbb198d4e_10.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                def value_45(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_18342_19_de4869bde5(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_46 = capture0.get()
                        value_47 = _Cell(value_46)
                        value_48 = capture1.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture2.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture3.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture4.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture5.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture6.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture7.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture8.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture9.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture10.get()
                        value_67 = _Cell(value_66)
                        return value_45(value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67)
                    return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_18342_19_de4869bde5, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_18342_19_de4869bde5), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_68 = _roots.keep(value_45(value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44))
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_69)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_ec822edeb6 = False
def fn_boot_1_script_src_mjs_t2p_async_18342_18_ec822edeb6(state, local_t2p_l5468_bac19462ad_0, local_t2p_l5469_fe6a3aa1b2_1, local_t2p_l5470_2ec941ff85_2, local_t2p_l5471_b62c2be938_3, local_t2p_l5472_f8648dd2d1_4, local_t2p_l5473_b75e24297f_5, local_t2p_l5474_94ed169056_6, local_t2p_l5475_5d0c28dc23_7, local_t2p_l5476_3e8eca2f1f_8, local_t2p_l5477_846a28ad1d_9, local_t2p_l5478_922787d4e6_10, local_t2p_l5479_257f2e1607_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_18_ec822edeb6"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_ec822edeb6, unit_2a1fc5025fbf, unit_a28d0c353178, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_ec822edeb6:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_ec822edeb6 = True
    with state._heap.frame(state, (local_t2p_l5468_bac19462ad_0, local_t2p_l5469_fe6a3aa1b2_1, local_t2p_l5470_2ec941ff85_2, local_t2p_l5471_b62c2be938_3, local_t2p_l5472_f8648dd2d1_4, local_t2p_l5473_b75e24297f_5, local_t2p_l5474_94ed169056_6, local_t2p_l5475_5d0c28dc23_7, local_t2p_l5476_3e8eca2f1f_8, local_t2p_l5477_846a28ad1d_9, local_t2p_l5478_922787d4e6_10, local_t2p_l5479_257f2e1607_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l5479_257f2e1607_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("@t2:async:18704:18714:arrayPattern")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(2.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_17, value_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = local_t2p_l5479_257f2e1607_11.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l5468_bac19462ad_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l5469_fe6a3aa1b2_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l5470_2ec941ff85_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l5471_b62c2be938_3.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l5472_f8648dd2d1_4.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l5473_b75e24297f_5.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l5474_94ed169056_6.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l5475_5d0c28dc23_7.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l5476_3e8eca2f1f_8.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l5477_846a28ad1d_9.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l5478_922787d4e6_10.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                def value_44(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_18342_18_6879cb75ae(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_45 = capture0.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture1.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture2.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture3.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture4.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture5.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture6.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture7.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture8.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture9.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture10.get()
                        value_66 = _Cell(value_65)
                        return value_44(value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_18342_18_6879cb75ae, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_18342_18_6879cb75ae), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_67 = _roots.keep(value_44(value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43))
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(1.0)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_21, value_68, value_69)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_7d39c6b949 = False
def fn_boot_1_script_src_mjs_t2p_async_18342_18_7d39c6b949(state, local_t2p_l5702_aa96e3c658_0, local_t2p_l5703_0a87af5bfa_1, local_t2p_l5704_ff0bec69b6_2, local_t2p_l5705_9e113a328d_3, local_t2p_l5706_a3cef51d18_4, local_t2p_l5707_5952b5e6c6_5, local_t2p_l5708_0d2d887909_6, local_t2p_l5709_7c36833eb2_7, local_t2p_l5710_264ebe51c0_8, local_t2p_l5711_aabfa5fbd2_9, local_t2p_l5712_514c91c256_10, local_t2p_l5713_ae3dfc2928_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_18_7d39c6b949"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_7d39c6b949, unit_9cf40e83cb9a, unit_a1c2deaa9dde, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_7d39c6b949:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_7d39c6b949 = True
    with state._heap.frame(state, (local_t2p_l5702_aa96e3c658_0, local_t2p_l5703_0a87af5bfa_1, local_t2p_l5704_ff0bec69b6_2, local_t2p_l5705_9e113a328d_3, local_t2p_l5706_a3cef51d18_4, local_t2p_l5707_5952b5e6c6_5, local_t2p_l5708_0d2d887909_6, local_t2p_l5709_7c36833eb2_7, local_t2p_l5710_264ebe51c0_8, local_t2p_l5711_aabfa5fbd2_9, local_t2p_l5712_514c91c256_10, local_t2p_l5713_ae3dfc2928_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l5713_ae3dfc2928_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("Error")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = "client-modules: entries have not started"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                        value_21 = _Cell(value_20)
                        value_22 = _Vector([value_21], 1)
                        local_t2p_l5714_ab25d09066_22 = _roots.bind(_Cell(value_22))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = _roots.keep(local_t2p_l5714_ab25d09066_22)
                    value_25 = value_24
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_18, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_14, value_28)
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l5713_ae3dfc2928_11.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l5702_aa96e3c658_0.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l5703_0a87af5bfa_1.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l5704_ff0bec69b6_2.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l5705_9e113a328d_3.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l5706_a3cef51d18_4.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l5707_5952b5e6c6_5.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l5708_0d2d887909_6.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l5709_7c36833eb2_7.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l5710_264ebe51c0_8.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l5711_aabfa5fbd2_9.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l5712_514c91c256_10.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                def value_54(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18342_18_0fb637936c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_55 = capture0.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture1.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture2.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture3.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture4.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture5.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture6.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture7.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture8.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture9.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture10.get()
                        value_76 = _Cell(value_75)
                        return value_54(value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18342_18_0fb637936c, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18342_18_0fb637936c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_77 = _roots.keep(value_54(value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53))
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_31, value_78)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_ab2e111d2c = False
def fn_boot_1_script_src_mjs_t2p_async_18342_18_ab2e111d2c(state, local_t2p_l5787_25b3bf8626_0, local_t2p_l5788_4718379eaf_1, local_t2p_l5789_a4be67c35b_2, local_t2p_l5790_b050f8a443_3, local_t2p_l5791_91e8038690_4, local_t2p_l5792_e57c78ea02_5, local_t2p_l5793_775e1b11de_6, local_t2p_l5794_405f697ccb_7, local_t2p_l5795_479a5730b1_8, local_t2p_l5796_203a257432_9, local_t2p_l5797_4b43d91084_10, local_t2p_l5798_a399be8f19_11) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18342_18_ab2e111d2c"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_ab2e111d2c, unit_06e791b0c2d8, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_ab2e111d2c:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_18342_18_ab2e111d2c = True
    with state._heap.frame(state, (local_t2p_l5787_25b3bf8626_0, local_t2p_l5788_4718379eaf_1, local_t2p_l5789_a4be67c35b_2, local_t2p_l5790_b050f8a443_3, local_t2p_l5791_91e8038690_4, local_t2p_l5792_e57c78ea02_5, local_t2p_l5793_775e1b11de_6, local_t2p_l5794_405f697ccb_7, local_t2p_l5795_479a5730b1_8, local_t2p_l5796_203a257432_9, local_t2p_l5797_4b43d91084_10, local_t2p_l5798_a399be8f19_11,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l5798_a399be8f19_11.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l5798_a399be8f19_11.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l5799_286e79ed33_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l5799_286e79ed33_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l5799_286e79ed33_17
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = "current"
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_20, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l5800_466bbf199c_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l5800_466bbf199c_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_26 = local_t2p_l5799_286e79ed33_17
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l5800_466bbf199c_24
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_27, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l5801_9524020f3f_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l5801_9524020f3f_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = local_t2p_l5801_9524020f3f_30
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l5799_286e79ed33_17
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = local_t2p_l5800_466bbf199c_24
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_38 = local_t2p_l5798_a399be8f19_11.get()
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell("generation_18352")
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_39, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _roots.keep(_Vector([value_42], 1))
                            local_t2p_l5802_1f9decd73a_43 = _roots.bind(_Cell(value_43))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_45 = _roots.keep(local_t2p_l5802_1f9decd73a_43)
                        value_46 = value_45
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_33, value_35, value_37, value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = value_48
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_50)
                value_52 = not (value_51)
                value_53 = value_52
                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_14, value_55)
            except (_Return, _Thrown) as _stmt_error:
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
                value_57 = local_t2p_l5798_a399be8f19_11.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l5787_25b3bf8626_0.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l5788_4718379eaf_1.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l5789_a4be67c35b_2.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l5790_b050f8a443_3.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l5791_91e8038690_4.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l5792_e57c78ea02_5.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l5793_775e1b11de_6.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l5794_405f697ccb_7.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l5795_479a5730b1_8.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l5796_203a257432_9.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l5797_4b43d91084_10.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                def value_81(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                    def invoke(argument11):
                        return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18342_18_02e901065e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                    def clone():
                        value_82 = capture0.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture1.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture2.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture3.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture4.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture5.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture6.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture7.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture8.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture9.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture10.get()
                        value_103 = _Cell(value_102)
                        return value_81(value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103)
                    return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18342_18_02e901065e, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_18342_18_02e901065e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                value_104 = _roots.keep(value_81(value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80))
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_58, value_105)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_method_1_6f6d81a63e = False
def fn_boot_1_script_src_mjs_t2p_async_method_1_6f6d81a63e(state, local_t2p_l5839_4cadc41739_0, local_t2p_l5840_022cf891bf_1, local_t2p_l5841_318bec945d_2, local_t2p_l5842_43230ad2f1_3, local_t2p_l5843_02872cac8e_4, local_t2p_l5844_4336b60786_5, local_t2p_l5845_d958a9cfb4_6, local_t2p_l5846_b8ca01a392_7, local_t2p_l5847_231e7e6068_8, local_t2p_l5848_02400780fb_9, local_t2p_l5849_16a9840a0b_10, local_t2p_l5850_e281362635_11, local_t2p_l5851_0cbd94409f_12):
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_method_1_6f6d81a63e"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_method_1_6f6d81a63e, unit_8312887ac02f, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_method_1_6f6d81a63e:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_async_method_1_6f6d81a63e = True
    with state._heap.frame(state, (local_t2p_l5839_4cadc41739_0, local_t2p_l5840_022cf891bf_1, local_t2p_l5841_318bec945d_2, local_t2p_l5842_43230ad2f1_3, local_t2p_l5843_02872cac8e_4, local_t2p_l5844_4336b60786_5, local_t2p_l5845_d958a9cfb4_6, local_t2p_l5846_b8ca01a392_7, local_t2p_l5847_231e7e6068_8, local_t2p_l5848_02400780fb_9, local_t2p_l5849_16a9840a0b_10, local_t2p_l5850_e281362635_11, local_t2p_l5851_0cbd94409f_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5850_e281362635_11.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5851_0cbd94409f_12.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_15, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l5852_90da4a19df_18 = value_18
                _roots.scopes[-1].append(local_t2p_l5852_90da4a19df_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l5852_90da4a19df_18
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell("@t2:async:18352:18362:parameterInput")
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l5851_0cbd94409f_12.get()
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(0.0)
                            _stmt_stack[-1].append(value_27)
                            value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_26, value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_23, value_24, value_29)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_31 = local_t2p_l5852_90da4a19df_18
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell("generation_18352")
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("generation")
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(True)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_32, value_33, value_34, value_35)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_37 = local_t2p_l5852_90da4a19df_18
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l5839_4cadc41739_0.get()
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l5840_022cf891bf_1.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l5841_318bec945d_2.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l5842_43230ad2f1_3.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l5843_02872cac8e_4.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l5844_4336b60786_5.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l5845_d958a9cfb4_6.get()
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = local_t2p_l5846_b8ca01a392_7.get()
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l5847_231e7e6068_8.get()
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l5848_02400780fb_9.get()
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l5849_16a9840a0b_10.get()
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            def value_61(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10):
                                def invoke(argument11):
                                    return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18342_18_e0522a93b5(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, _Cell(argument11))
                                def clone():
                                    value_62 = capture0.get()
                                    value_63 = _Cell(value_62)
                                    value_64 = capture1.get()
                                    value_65 = _Cell(value_64)
                                    value_66 = capture2.get()
                                    value_67 = _Cell(value_66)
                                    value_68 = capture3.get()
                                    value_69 = _Cell(value_68)
                                    value_70 = capture4.get()
                                    value_71 = _Cell(value_70)
                                    value_72 = capture5.get()
                                    value_73 = _Cell(value_72)
                                    value_74 = capture6.get()
                                    value_75 = _Cell(value_74)
                                    value_76 = capture7.get()
                                    value_77 = _Cell(value_76)
                                    value_78 = capture8.get()
                                    value_79 = _Cell(value_78)
                                    value_80 = capture9.get()
                                    value_81 = _Cell(value_80)
                                    value_82 = capture10.get()
                                    value_83 = _Cell(value_82)
                                    return value_61(value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83)
                                return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18342_18_e0522a93b5, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18342_18_e0522a93b5), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10,))
                            value_84 = _roots.keep(value_61(value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60))
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_38, value_85)
                            _stmt_stack[-1].append(value_86)
                            raise _Return(value_86)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_21:
                        if value_21.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l5853_3fe70db058_86 = _roots.bind(_Cell(value_21.value))
                                _stmt_stack.append([])
                                try:
                                    value_88 = local_t2p_l5852_90da4a19df_18
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = local_t2p_l5853_3fe70db058_86.get()
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_89, value_91)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_93 = local_t2p_l5852_90da4a19df_18
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_94)
                                    _stmt_stack[-1].append(value_95)
                                    raise _Return(value_95)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_21:
                    value_20 = value_21
                if not isinstance(value_20, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_20):
                            pass
                    except BaseException as value_21:
                        value_20 = value_21
                if value_20 is not None:
                    raise value_20
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_20171____f282f981f3 = False
def fn_boot_1_script_src_mjs_t2p_fn_20171____f282f981f3(state, local_t2p_l5992_682d954376_0, local_t2p_l5993_170a2c99cc_1, local_t2p_l5994_4779b21388_2, local_t2p_l5995_0b4805409e_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_20171____f282f981f3"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_20171____f282f981f3, unit_4d89f1d7a209, unit_72981a21d3ff, unit_9cf40e83cb9a, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_20171____f282f981f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_20171____f282f981f3 = True
    with state._heap.frame(state, (local_t2p_l5992_682d954376_0, local_t2p_l5993_170a2c99cc_1, local_t2p_l5994_4779b21388_2, local_t2p_l5995_0b4805409e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("Promise")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("")
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(2.0)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("(resolve,reject)=>{const el=document.createElement(`script`);el.async=true;el.src=url;el.addEventListener(`load`,()=>{el.remove();resolve()},{once:true});el.addEventListener(`error`,()=>{el.remove();reject(new Error(`client-modules: bundle script ${url} failed to load`))},{once:true});document.head.append(el)}")
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(False)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(True)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l5995_0b4805409e_3.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        def value_16(capture0):
                            def invoke(argument1, argument2, argument3, argument4):
                                return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_call_20188____f9620b0332(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                            def clone():
                                value_17 = capture0.get()
                                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                                value_19 = _Cell(value_18)
                                return value_16(value_19)
                            return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_call_20188____f9620b0332, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_call_20188____f9620b0332), (state, capture0,))
                        value_20 = _roots.keep(value_16(value_15))
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_9, value_10, value_11, value_12, value_13, value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _roots.keep(_Vector([value_23], 1))
                        local_t2p_l5996_f062c9b08c_24 = _roots.bind(_Cell(value_24))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = _roots.keep(local_t2p_l5996_f062c9b08c_24)
                    value_27 = value_26
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_8, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_25225_25_bdfc6b4e57 = False
def fn_boot_1_script_src_mjs_t2p_async_25225_25_bdfc6b4e57(state, local_t2p_l6816_7529567886_0, local_t2p_l6817_2fe45827bb_1, local_t2p_l6818_243a5d8203_2, local_t2p_l6819_bb07bc6744_3, local_t2p_l6820_6a3d3c128f_4, local_t2p_l6821_1eaa99e19c_5, local_t2p_l6822_aa0f9aacb9_6, local_t2p_l6823_91562e375a_7, local_t2p_l6824_ca104b7fde_8, local_t2p_l6825_d96861518c_9, local_t2p_l6826_c23bd00ae7_10, local_t2p_l6827_f977132f52_11, local_t2p_l6828_596c9e205f_12, local_t2p_l6829_005a089469_13, local_t2p_l6830_211b71c97b_14, local_t2p_l6831_ce62b7d49a_15, local_t2p_l6832_5570d807cd_16, local_t2p_l6833_e4e0868792_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_25225_25_bdfc6b4e57"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_25225_25_bdfc6b4e57, unit_2a1fc5025fbf, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_25225_25_bdfc6b4e57:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_25225_25_bdfc6b4e57 = True
    with state._heap.frame(state, (local_t2p_l6816_7529567886_0, local_t2p_l6817_2fe45827bb_1, local_t2p_l6818_243a5d8203_2, local_t2p_l6819_bb07bc6744_3, local_t2p_l6820_6a3d3c128f_4, local_t2p_l6821_1eaa99e19c_5, local_t2p_l6822_aa0f9aacb9_6, local_t2p_l6823_91562e375a_7, local_t2p_l6824_ca104b7fde_8, local_t2p_l6825_d96861518c_9, local_t2p_l6826_c23bd00ae7_10, local_t2p_l6827_f977132f52_11, local_t2p_l6828_596c9e205f_12, local_t2p_l6829_005a089469_13, local_t2p_l6830_211b71c97b_14, local_t2p_l6831_ce62b7d49a_15, local_t2p_l6832_5570d807cd_16, local_t2p_l6833_e4e0868792_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6833_e4e0868792_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("Promise")
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(True)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l6834_27c2f6f4a2_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l6834_27c2f6f4a2_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_25 = local_t2p_l6834_27c2f6f4a2_23
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = "allSettled"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l6835_b282450e60_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l6835_b282450e60_30)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_32 = local_t2p_l6834_27c2f6f4a2_23
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l6835_b282450e60_30
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l6836_b59aacb286_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l6836_b59aacb286_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = local_t2p_l6836_b59aacb286_36
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l6834_27c2f6f4a2_23
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l6835_b282450e60_30
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_44 = _Vector([], 0)
                                    local_t2p_l6837_2e3117e447_44 = _roots.bind(_Cell(value_44))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_46 = local_t2p_l6837_2e3117e447_44.get()
                                    _stmt_stack[-1].append(value_46)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_47 = local_t2p_l6833_e4e0868792_17.get()
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = _Cell(value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_48)
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = _Cell("mainRealm")
                                            _stmt_stack[-1].append(value_51)
                                            value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                                            _stmt_stack[-1].append(value_52)
                                            local_t2p_l6838_d01bb9bb8c_52 = value_52
                                            _roots.scopes[-1].append(local_t2p_l6838_d01bb9bb8c_52)
                                        with _roots.heap.statement_context:
                                            value_54 = local_t2p_l6838_d01bb9bb8c_52
                                            value_55 = _Cell(value_54)
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = "dispose"
                                            value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                                            _stmt_stack[-1].append(value_57)
                                            value_58 = _Cell(value_57)
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_55, value_58)
                                            _stmt_stack[-1].append(value_59)
                                            local_t2p_l6839_302f9c3791_59 = value_59
                                            _roots.scopes[-1].append(local_t2p_l6839_302f9c3791_59)
                                        with _roots.heap.statement_context:
                                            value_61 = local_t2p_l6838_d01bb9bb8c_52
                                            value_62 = _Cell(value_61)
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = local_t2p_l6839_302f9c3791_59
                                            value_64 = _Cell(value_63)
                                            _stmt_stack[-1].append(value_64)
                                            value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_62, value_64)
                                            _stmt_stack[-1].append(value_65)
                                            local_t2p_l6840_d19d45e9ab_65 = value_65
                                            _roots.scopes[-1].append(local_t2p_l6840_d19d45e9ab_65)
                                        value_67 = local_t2p_l6840_d19d45e9ab_65
                                        value_68 = _Cell(value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = local_t2p_l6838_d01bb9bb8c_52
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = local_t2p_l6839_302f9c3791_59
                                        value_72 = _Cell(value_71)
                                        _stmt_stack[-1].append(value_72)
                                        def value_73():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_74 = _Vector([], 0)
                                                    local_t2p_l6841_6fb87f4140_74 = _roots.bind(_Cell(value_74))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_76 = _roots.keep(local_t2p_l6841_6fb87f4140_74)
                                                value_77 = value_76
                                            return value_77
                                        value_78 = _roots.keep(value_73())
                                        value_79 = _Cell(value_78)
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_68, value_70, value_72, value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = value_80
                                    value_82 = value_46.capacity
                                    try:
                                        value_46.cells.append(_Cell(value_81))
                                        value_83 = len(value_46.cells)
                                        value_46.capacity = value_82 if value_83 <= value_82 else max(value_83, max(1, value_82 * 2))
                                        if value_46.capacity != value_82:
                                            value_46.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_84 = local_t2p_l6837_2e3117e447_44.get()
                                    _stmt_stack[-1].append(value_84)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_85 = local_t2p_l6833_e4e0868792_17.get()
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = _Cell(value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_86)
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = _Cell(value_87)
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = _Cell("packageRealms")
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_88, value_89)
                                            _stmt_stack[-1].append(value_90)
                                            local_t2p_l6842_6a1ce12894_90 = value_90
                                            _roots.scopes[-1].append(local_t2p_l6842_6a1ce12894_90)
                                        with _roots.heap.statement_context:
                                            value_92 = local_t2p_l6842_6a1ce12894_90
                                            value_93 = _Cell(value_92)
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = "dispose"
                                            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = _Cell(value_95)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_93, value_96)
                                            _stmt_stack[-1].append(value_97)
                                            local_t2p_l6843_050d438111_97 = value_97
                                            _roots.scopes[-1].append(local_t2p_l6843_050d438111_97)
                                        with _roots.heap.statement_context:
                                            value_99 = local_t2p_l6842_6a1ce12894_90
                                            value_100 = _Cell(value_99)
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = local_t2p_l6843_050d438111_97
                                            value_102 = _Cell(value_101)
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_100, value_102)
                                            _stmt_stack[-1].append(value_103)
                                            local_t2p_l6844_c32c7366e1_103 = value_103
                                            _roots.scopes[-1].append(local_t2p_l6844_c32c7366e1_103)
                                        value_105 = local_t2p_l6844_c32c7366e1_103
                                        value_106 = _Cell(value_105)
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = local_t2p_l6842_6a1ce12894_90
                                        value_108 = _Cell(value_107)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = local_t2p_l6843_050d438111_97
                                        value_110 = _Cell(value_109)
                                        _stmt_stack[-1].append(value_110)
                                        def value_111():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_112 = _Vector([], 0)
                                                    local_t2p_l6845_2aa9ada94a_112 = _roots.bind(_Cell(value_112))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_114 = _roots.keep(local_t2p_l6845_2aa9ada94a_112)
                                                value_115 = value_114
                                            return value_115
                                        value_116 = _roots.keep(value_111())
                                        value_117 = _Cell(value_116)
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_106, value_108, value_110, value_117)
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = value_118
                                    value_120 = value_84.capacity
                                    try:
                                        value_84.cells.append(_Cell(value_119))
                                        value_121 = len(value_84.cells)
                                        value_84.capacity = value_120 if value_121 <= value_120 else max(value_121, max(1, value_120 * 2))
                                        if value_84.capacity != value_120:
                                            value_84.owner = object()
                                    except (MemoryError, OverflowError):
                                        raise PortableFault(1, None)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_122 = _roots.keep(local_t2p_l6837_2e3117e447_44)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_124 = local_t2p_l6833_e4e0868792_17.get()
                                            _stmt_stack[-1].append(value_124)
                                            value_125 = _Cell(value_124)
                                            _stmt_stack[-1].append(value_125)
                                            value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_125)
                                            _stmt_stack[-1].append(value_126)
                                            value_127 = _Cell(value_126)
                                            _stmt_stack[-1].append(value_127)
                                            value_128 = _Cell("pendingArrival")
                                            _stmt_stack[-1].append(value_128)
                                            value_129 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_127, value_128)
                                            _stmt_stack[-1].append(value_129)
                                            local_t2p_l6846_5f9d776ff1_129 = value_129
                                            _roots.scopes[-1].append(local_t2p_l6846_5f9d776ff1_129)
                                        with _roots.heap.statement_context:
                                            value_131 = local_t2p_l6846_5f9d776ff1_129
                                            value_132 = _Cell(value_131)
                                            _stmt_stack[-1].append(value_132)
                                            value_133 = "values"
                                            value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
                                            _stmt_stack[-1].append(value_134)
                                            value_135 = _Cell(value_134)
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_132, value_135)
                                            _stmt_stack[-1].append(value_136)
                                            local_t2p_l6847_d4cb0b0844_136 = value_136
                                            _roots.scopes[-1].append(local_t2p_l6847_d4cb0b0844_136)
                                        with _roots.heap.statement_context:
                                            value_138 = local_t2p_l6846_5f9d776ff1_129
                                            value_139 = _Cell(value_138)
                                            _stmt_stack[-1].append(value_139)
                                            value_140 = local_t2p_l6847_d4cb0b0844_136
                                            value_141 = _Cell(value_140)
                                            _stmt_stack[-1].append(value_141)
                                            value_142 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_139, value_141)
                                            _stmt_stack[-1].append(value_142)
                                            local_t2p_l6848_fe46c7a976_142 = value_142
                                            _roots.scopes[-1].append(local_t2p_l6848_fe46c7a976_142)
                                        value_144 = local_t2p_l6848_fe46c7a976_142
                                        value_145 = _Cell(value_144)
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = local_t2p_l6846_5f9d776ff1_129
                                        value_147 = _Cell(value_146)
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = local_t2p_l6847_d4cb0b0844_136
                                        value_149 = _Cell(value_148)
                                        _stmt_stack[-1].append(value_149)
                                        def value_150():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_151 = _Vector([], 0)
                                                    local_t2p_l6849_4a55a1f446_151 = _roots.bind(_Cell(value_151))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_153 = _roots.keep(local_t2p_l6849_4a55a1f446_151)
                                                value_154 = value_153
                                            return value_154
                                        value_155 = _roots.keep(value_150())
                                        value_156 = _Cell(value_155)
                                        _stmt_stack[-1].append(value_156)
                                        value_157 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_145, value_147, value_149, value_156)
                                        _stmt_stack[-1].append(value_157)
                                        value_158 = value_157
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_123, value_159)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_161 = _roots.keep(local_t2p_l6837_2e3117e447_44)
                                value_162 = value_161
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_163)
                            _stmt_stack[-1].append(value_164)
                            value_165 = _Cell(value_164)
                            _stmt_stack[-1].append(value_165)
                            value_166 = _roots.keep(_Vector([value_165], 1))
                            local_t2p_l6850_4eb19e63ca_166 = _roots.bind(_Cell(value_166))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_168 = _roots.keep(local_t2p_l6850_4eb19e63ca_166)
                        value_169 = value_168
                    value_170 = _Cell(value_169)
                    _stmt_stack[-1].append(value_170)
                    value_171 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_170)
                    _stmt_stack[-1].append(value_171)
                    value_172 = value_171
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_173)
            except (_Return, _Thrown) as _stmt_error:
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
                value_175 = local_t2p_l6833_e4e0868792_17.get()
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = local_t2p_l6816_7529567886_0.get()
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(value_177)
                _stmt_stack[-1].append(value_178)
                value_179 = local_t2p_l6817_2fe45827bb_1.get()
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = local_t2p_l6818_243a5d8203_2.get()
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = local_t2p_l6819_bb07bc6744_3.get()
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = local_t2p_l6820_6a3d3c128f_4.get()
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = local_t2p_l6821_1eaa99e19c_5.get()
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = local_t2p_l6822_aa0f9aacb9_6.get()
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = local_t2p_l6823_91562e375a_7.get()
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = local_t2p_l6824_ca104b7fde_8.get()
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell(value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = local_t2p_l6825_d96861518c_9.get()
                _stmt_stack[-1].append(value_195)
                value_196 = _Cell(value_195)
                _stmt_stack[-1].append(value_196)
                value_197 = local_t2p_l6826_c23bd00ae7_10.get()
                _stmt_stack[-1].append(value_197)
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = local_t2p_l6827_f977132f52_11.get()
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell(value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = local_t2p_l6828_596c9e205f_12.get()
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = local_t2p_l6829_005a089469_13.get()
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = local_t2p_l6830_211b71c97b_14.get()
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = local_t2p_l6831_ce62b7d49a_15.get()
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = local_t2p_l6832_5570d807cd_16.get()
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                def value_211(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_25225_25_2bbd6bda33(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_212 = capture0.get()
                        value_213 = _Cell(value_212)
                        value_214 = capture1.get()
                        value_215 = _Cell(value_214)
                        value_216 = capture2.get()
                        value_217 = _Cell(value_216)
                        value_218 = capture3.get()
                        value_219 = _Cell(value_218)
                        value_220 = capture4.get()
                        value_221 = _Cell(value_220)
                        value_222 = capture5.get()
                        value_223 = _Cell(value_222)
                        value_224 = capture6.get()
                        value_225 = _Cell(value_224)
                        value_226 = capture7.get()
                        value_227 = _Cell(value_226)
                        value_228 = capture8.get()
                        value_229 = _Cell(value_228)
                        value_230 = capture9.get()
                        value_231 = _Cell(value_230)
                        value_232 = capture10.get()
                        value_233 = _Cell(value_232)
                        value_234 = capture11.get()
                        value_235 = _Cell(value_234)
                        value_236 = capture12.get()
                        value_237 = _Cell(value_236)
                        value_238 = capture13.get()
                        value_239 = _Cell(value_238)
                        value_240 = capture14.get()
                        value_241 = _Cell(value_240)
                        value_242 = capture15.get()
                        value_243 = _Cell(value_242)
                        value_244 = capture16.get()
                        value_245 = _Cell(value_244)
                        return value_211(value_213, value_215, value_217, value_219, value_221, value_223, value_225, value_227, value_229, value_231, value_233, value_235, value_237, value_239, value_241, value_243, value_245)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_25225_25_2bbd6bda33, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_25225_25_2bbd6bda33), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_246 = _roots.keep(value_211(value_178, value_180, value_182, value_184, value_186, value_188, value_190, value_192, value_194, value_196, value_198, value_200, value_202, value_204, value_206, value_208, value_210))
                value_247 = _Cell(value_246)
                _stmt_stack[-1].append(value_247)
                value_248 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_176, value_247)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_6395753c3e = False
def fn_boot_1_script_src_mjs_t2p_async_28482_28_6395753c3e(state, local_t2p_l7558_15e94a3028_0, local_t2p_l7559_7c3844a768_1, local_t2p_l7560_3b790ba6f7_2, local_t2p_l7561_68898b129b_3, local_t2p_l7562_44f5180ace_4, local_t2p_l7563_046567f3af_5, local_t2p_l7564_45a719a720_6, local_t2p_l7565_c401849972_7, local_t2p_l7566_cf03e2240c_8, local_t2p_l7567_f3e4d37a60_9, local_t2p_l7568_cd3552703f_10, local_t2p_l7569_3d451d2de3_11, local_t2p_l7570_fa7080b290_12, local_t2p_l7571_e17f4a0b1d_13, local_t2p_l7572_8dc8dcf6a1_14, local_t2p_l7573_d62cbf3836_15, local_t2p_l7574_f5e69e5a94_16, local_t2p_l7575_deea6f83b4_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28482_28_6395753c3e"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_6395753c3e, unit_35b2ee1751ba, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_6395753c3e:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_28482_28_6395753c3e = True
    with state._heap.frame(state, (local_t2p_l7558_15e94a3028_0, local_t2p_l7559_7c3844a768_1, local_t2p_l7560_3b790ba6f7_2, local_t2p_l7561_68898b129b_3, local_t2p_l7562_44f5180ace_4, local_t2p_l7563_046567f3af_5, local_t2p_l7564_45a719a720_6, local_t2p_l7565_c401849972_7, local_t2p_l7566_cf03e2240c_8, local_t2p_l7567_f3e4d37a60_9, local_t2p_l7568_cd3552703f_10, local_t2p_l7569_3d451d2de3_11, local_t2p_l7570_fa7080b290_12, local_t2p_l7571_e17f4a0b1d_13, local_t2p_l7572_8dc8dcf6a1_14, local_t2p_l7573_d62cbf3836_15, local_t2p_l7574_f5e69e5a94_16, local_t2p_l7575_deea6f83b4_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l7575_deea6f83b4_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("deps_28529")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l7575_deea6f83b4_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l7575_deea6f83b4_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l7558_15e94a3028_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l7559_7c3844a768_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l7560_3b790ba6f7_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l7561_68898b129b_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l7562_44f5180ace_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l7563_046567f3af_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l7564_45a719a720_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l7565_c401849972_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l7566_cf03e2240c_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l7567_f3e4d37a60_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l7568_cd3552703f_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l7569_3d451d2de3_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l7570_fa7080b290_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l7571_e17f4a0b1d_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l7572_8dc8dcf6a1_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l7573_d62cbf3836_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l7574_f5e69e5a94_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28482_28_31094450c8(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28482_28_31094450c8, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_28482_28_31094450c8), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28824_30_9e5f470831 = False
def fn_boot_1_script_src_mjs_t2p_async_28824_30_9e5f470831(state, local_t2p_l7851_a2582297c6_0, local_t2p_l7852_e7500b6e96_1, local_t2p_l7853_8056a5c4ce_2, local_t2p_l7854_ee465f83ff_3, local_t2p_l7855_f2a482d120_4, local_t2p_l7856_022a8e2001_5, local_t2p_l7857_7d4208fd08_6, local_t2p_l7858_dd7ef2a860_7, local_t2p_l7859_4ac98fe386_8, local_t2p_l7860_569a3c4e97_9, local_t2p_l7861_05f8dc639c_10, local_t2p_l7862_72bc52c019_11, local_t2p_l7863_45f34bfa04_12, local_t2p_l7864_fb6ebf8664_13, local_t2p_l7865_80d40ba200_14, local_t2p_l7866_9299fa1265_15, local_t2p_l7867_d462d1c092_16, local_t2p_l7868_e9d014b622_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28824_30_9e5f470831"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28824_30_9e5f470831, unit_232313f05355, unit_2f7e39581062, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28824_30_9e5f470831:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_28824_30_9e5f470831 = True
    with state._heap.frame(state, (local_t2p_l7851_a2582297c6_0, local_t2p_l7852_e7500b6e96_1, local_t2p_l7853_8056a5c4ce_2, local_t2p_l7854_ee465f83ff_3, local_t2p_l7855_f2a482d120_4, local_t2p_l7856_022a8e2001_5, local_t2p_l7857_7d4208fd08_6, local_t2p_l7858_dd7ef2a860_7, local_t2p_l7859_4ac98fe386_8, local_t2p_l7860_569a3c4e97_9, local_t2p_l7861_05f8dc639c_10, local_t2p_l7862_72bc52c019_11, local_t2p_l7863_45f34bfa04_12, local_t2p_l7864_fb6ebf8664_13, local_t2p_l7865_80d40ba200_14, local_t2p_l7866_9299fa1265_15, local_t2p_l7867_d462d1c092_16, local_t2p_l7868_e9d014b622_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l7868_e9d014b622_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l7868_e9d014b622_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("outcome_29552")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = "registered"
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_25, value_28)
                value_30 = not (value_29)
                value_31 = value_30
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_33)
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = local_t2p_l7868_e9d014b622_17.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l7851_a2582297c6_0.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l7852_e7500b6e96_1.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l7853_8056a5c4ce_2.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l7854_ee465f83ff_3.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l7855_f2a482d120_4.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l7856_022a8e2001_5.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l7857_7d4208fd08_6.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l7858_dd7ef2a860_7.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l7859_4ac98fe386_8.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l7860_569a3c4e97_9.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l7861_05f8dc639c_10.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l7862_72bc52c019_11.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l7863_45f34bfa04_12.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l7864_fb6ebf8664_13.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l7865_80d40ba200_14.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l7866_9299fa1265_15.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l7867_d462d1c092_16.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                def value_71(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_28824_30_1198d1b9dd(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_72 = capture0.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture1.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture2.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture3.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture4.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture5.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture6.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture7.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture8.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture9.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture10.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture11.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture12.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture13.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture14.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture15.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture16.get()
                        value_105 = _Cell(value_104)
                        return value_71(value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105)
                    return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_28824_30_1198d1b9dd, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_28824_30_1198d1b9dd), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_106 = _roots.keep(value_71(value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70))
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_36, value_107)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28824_30_bd28c10cd0 = False
def fn_boot_1_script_src_mjs_t2p_async_28824_30_bd28c10cd0(state, local_t2p_l8087_85de5c1a13_0, local_t2p_l8088_5441bc94c8_1, local_t2p_l8089_003a3fe9a7_2, local_t2p_l8090_4fbfaffebe_3, local_t2p_l8091_2042a139ea_4, local_t2p_l8092_b41a597ed0_5, local_t2p_l8093_ca107e7dd0_6, local_t2p_l8094_10949e45de_7, local_t2p_l8095_94cb069e31_8, local_t2p_l8096_45cc366f12_9, local_t2p_l8097_c4575fa6f0_10, local_t2p_l8098_68aabac2c5_11, local_t2p_l8099_2b9bded47b_12, local_t2p_l8100_d91bc0c403_13, local_t2p_l8101_ec8d4b30dd_14, local_t2p_l8102_84edcfc95d_15, local_t2p_l8103_aaef642f1c_16, local_t2p_l8104_fe5c5e87eb_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28824_30_bd28c10cd0"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28824_30_bd28c10cd0, unit_75a536f41d06, unit_978244ecfe9e, unit_a1c2deaa9dde, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28824_30_bd28c10cd0:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_28824_30_bd28c10cd0 = True
    with state._heap.frame(state, (local_t2p_l8087_85de5c1a13_0, local_t2p_l8088_5441bc94c8_1, local_t2p_l8089_003a3fe9a7_2, local_t2p_l8090_4fbfaffebe_3, local_t2p_l8091_2042a139ea_4, local_t2p_l8092_b41a597ed0_5, local_t2p_l8093_ca107e7dd0_6, local_t2p_l8094_10949e45de_7, local_t2p_l8095_94cb069e31_8, local_t2p_l8096_45cc366f12_9, local_t2p_l8097_c4575fa6f0_10, local_t2p_l8098_68aabac2c5_11, local_t2p_l8099_2b9bded47b_12, local_t2p_l8100_d91bc0c403_13, local_t2p_l8101_ec8d4b30dd_14, local_t2p_l8102_84edcfc95d_15, local_t2p_l8103_aaef642f1c_16, local_t2p_l8104_fe5c5e87eb_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8104_fe5c5e87eb_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l8104_fe5c5e87eb_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l8087_85de5c1a13_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l8088_5441bc94c8_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l8089_003a3fe9a7_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l8090_4fbfaffebe_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l8091_2042a139ea_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l8092_b41a597ed0_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l8093_ca107e7dd0_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l8094_10949e45de_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l8095_94cb069e31_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l8096_45cc366f12_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l8097_c4575fa6f0_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l8098_68aabac2c5_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l8099_2b9bded47b_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l8100_d91bc0c403_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l8101_ec8d4b30dd_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l8102_84edcfc95d_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l8103_aaef642f1c_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_28824_30_19b0c428ef(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_61 = capture0.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture3.get()
                                value_68 = _Cell(value_67)
                                value_69 = capture4.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture5.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture6.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture7.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture8.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture9.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture10.get()
                                value_82 = _Cell(value_81)
                                value_83 = capture11.get()
                                value_84 = _Cell(value_83)
                                value_85 = capture12.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture13.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture14.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture15.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture16.get()
                                value_94 = _Cell(value_93)
                                return value_60(value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94)
                            return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_28824_30_19b0c428ef, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_28824_30_19b0c428ef), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_95 = _roots.keep(value_60(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59))
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_96)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_98 = local_t2p_l8104_fe5c5e87eb_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l8087_85de5c1a13_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l8088_5441bc94c8_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l8089_003a3fe9a7_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l8090_4fbfaffebe_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l8091_2042a139ea_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l8092_b41a597ed0_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l8093_ca107e7dd0_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l8094_10949e45de_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l8095_94cb069e31_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l8096_45cc366f12_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l8097_c4575fa6f0_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l8098_68aabac2c5_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l8099_2b9bded47b_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l8100_d91bc0c403_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l8101_ec8d4b30dd_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l8102_84edcfc95d_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l8103_aaef642f1c_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_28824_30_84b1ffafa1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_135 = capture0.get()
                                value_136 = _Cell(value_135)
                                value_137 = capture1.get()
                                value_138 = _Cell(value_137)
                                value_139 = capture2.get()
                                value_140 = _Cell(value_139)
                                value_141 = capture3.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture4.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture5.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture6.get()
                                value_148 = _Cell(value_147)
                                value_149 = capture7.get()
                                value_150 = _Cell(value_149)
                                value_151 = capture8.get()
                                value_152 = _Cell(value_151)
                                value_153 = capture9.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture10.get()
                                value_156 = _Cell(value_155)
                                value_157 = capture11.get()
                                value_158 = _Cell(value_157)
                                value_159 = capture12.get()
                                value_160 = _Cell(value_159)
                                value_161 = capture13.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture14.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture15.get()
                                value_166 = _Cell(value_165)
                                value_167 = capture16.get()
                                value_168 = _Cell(value_167)
                                return value_134(value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166, value_168)
                            return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_28824_30_84b1ffafa1, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_28824_30_84b1ffafa1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_169 = _roots.keep(value_134(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133))
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_99, value_170)
                    except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_39bb3fe11a = False
def fn_boot_1_script_src_mjs_t2p_async_29246_29_39bb3fe11a(state, local_t2p_l8471_658c7ebe61_0, local_t2p_l8472_2c9f4f64ba_1, local_t2p_l8473_4c57588af4_2, local_t2p_l8474_6870e16d1b_3, local_t2p_l8475_b3c04cb184_4, local_t2p_l8476_657c73fe76_5, local_t2p_l8477_5a453b852b_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_29246_29_39bb3fe11a"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_39bb3fe11a, unit_35b2ee1751ba, unit_978244ecfe9e, unit_a28d0c353178, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_39bb3fe11a:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_39bb3fe11a = True
    with state._heap.frame(state, (local_t2p_l8471_658c7ebe61_0, local_t2p_l8472_2c9f4f64ba_1, local_t2p_l8473_4c57588af4_2, local_t2p_l8474_6870e16d1b_3, local_t2p_l8475_b3c04cb184_4, local_t2p_l8476_657c73fe76_5, local_t2p_l8477_5a453b852b_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8477_5a453b852b_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l8477_5a453b852b_6.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l8471_658c7ebe61_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l8472_2c9f4f64ba_1.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l8473_4c57588af4_2.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l8474_6870e16d1b_3.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l8475_b3c04cb184_4.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l8476_657c73fe76_5.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        def value_27(capture0, capture1, capture2, capture3, capture4, capture5):
                            def invoke(argument6):
                                return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_29246_29_9853447605(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                            def clone():
                                value_28 = capture0.get()
                                value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                                value_30 = _Cell(value_29)
                                value_31 = capture1.get()
                                value_32 = _Cell(value_31)
                                value_33 = capture2.get()
                                value_34 = _Cell(value_33)
                                value_35 = capture3.get()
                                value_36 = _Cell(value_35)
                                value_37 = capture4.get()
                                value_38 = _Cell(value_37)
                                value_39 = capture5.get()
                                value_40 = _Cell(value_39)
                                return value_27(value_30, value_32, value_34, value_36, value_38, value_40)
                            return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_29246_29_9853447605, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_29246_29_9853447605), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                        value_41 = _roots.keep(value_27(value_16, value_18, value_20, value_22, value_24, value_26))
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_42)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_44 = local_t2p_l8477_5a453b852b_6.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l8471_658c7ebe61_0.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l8472_2c9f4f64ba_1.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l8473_4c57588af4_2.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l8474_6870e16d1b_3.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l8475_b3c04cb184_4.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l8476_657c73fe76_5.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        def value_58(capture0, capture1, capture2, capture3, capture4, capture5):
                            def invoke(argument6):
                                return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_29246_29_b48a8c5303(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                            def clone():
                                value_59 = capture0.get()
                                value_60 = _storage._copy_e18b50ad06c684(value_59, True)
                                value_61 = _Cell(value_60)
                                value_62 = capture1.get()
                                value_63 = _Cell(value_62)
                                value_64 = capture2.get()
                                value_65 = _Cell(value_64)
                                value_66 = capture3.get()
                                value_67 = _Cell(value_66)
                                value_68 = capture4.get()
                                value_69 = _Cell(value_68)
                                value_70 = capture5.get()
                                value_71 = _Cell(value_70)
                                return value_58(value_61, value_63, value_65, value_67, value_69, value_71)
                            return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_29246_29_b48a8c5303, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_29246_29_b48a8c5303), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                        value_72 = _roots.keep(value_58(value_47, value_49, value_51, value_53, value_55, value_57))
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_45, value_73)
                    except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_85b539d65c = False
def fn_boot_1_script_src_mjs_t2p_async_29246_29_85b539d65c(state, local_t2p_l8503_1e5151020b_0, local_t2p_l8504_e3f12fe961_1, local_t2p_l8505_c0f3a140a8_2, local_t2p_l8506_c640f37467_3, local_t2p_l8507_8dad477b2d_4, local_t2p_l8508_e874088eb5_5, local_t2p_l8509_63115b81af_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_29246_29_85b539d65c"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_85b539d65c, unit_757fa30fdc3a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_85b539d65c:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_29246_29_85b539d65c = True
    with state._heap.frame(state, (local_t2p_l8503_1e5151020b_0, local_t2p_l8504_e3f12fe961_1, local_t2p_l8505_c0f3a140a8_2, local_t2p_l8506_c640f37467_3, local_t2p_l8507_8dad477b2d_4, local_t2p_l8508_e874088eb5_5, local_t2p_l8509_63115b81af_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8509_63115b81af_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = "transport-failed"
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_9, value_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = local_t2p_l8509_63115b81af_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8503_1e5151020b_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8504_e3f12fe961_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8505_c0f3a140a8_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l8506_c640f37467_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l8507_8dad477b2d_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l8508_e874088eb5_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_29246_29_deeaebdf85(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture2.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture3.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture4.get()
                        value_39 = _Cell(value_38)
                        value_40 = capture5.get()
                        value_41 = _Cell(value_40)
                        return value_28(value_31, value_33, value_35, value_37, value_39, value_41)
                    return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_29246_29_deeaebdf85, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_29246_29_deeaebdf85), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_42 = _roots.keep(value_28(value_17, value_19, value_21, value_23, value_25, value_27))
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_43)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_0a847fcaf9 = False
def fn_boot_1_script_src_mjs_t2p_async_28824_29_0a847fcaf9(state, local_t2p_l8635_1052460f9e_0, local_t2p_l8636_ed6313f59d_1, local_t2p_l8637_e0481b56c5_2, local_t2p_l8638_858a3d1822_3, local_t2p_l8639_fba00abb98_4, local_t2p_l8640_334f518d0a_5, local_t2p_l8641_5aa673a22b_6, local_t2p_l8642_b3d4558efc_7, local_t2p_l8643_983826829c_8, local_t2p_l8644_59ef5e9af8_9, local_t2p_l8645_f47afd44ce_10, local_t2p_l8646_4dee4d9c8a_11, local_t2p_l8647_b030f772c8_12, local_t2p_l8648_d5bf7e70ef_13, local_t2p_l8649_123ceeed6f_14, local_t2p_l8650_7821e915fb_15, local_t2p_l8651_fd53707ff4_16, local_t2p_l8652_1dfcf40b99_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28824_29_0a847fcaf9"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_0a847fcaf9, unit_a1c2deaa9dde, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_0a847fcaf9:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_0a847fcaf9 = True
    with state._heap.frame(state, (local_t2p_l8635_1052460f9e_0, local_t2p_l8636_ed6313f59d_1, local_t2p_l8637_e0481b56c5_2, local_t2p_l8638_858a3d1822_3, local_t2p_l8639_fba00abb98_4, local_t2p_l8640_334f518d0a_5, local_t2p_l8641_5aa673a22b_6, local_t2p_l8642_b3d4558efc_7, local_t2p_l8643_983826829c_8, local_t2p_l8644_59ef5e9af8_9, local_t2p_l8645_f47afd44ce_10, local_t2p_l8646_4dee4d9c8a_11, local_t2p_l8647_b030f772c8_12, local_t2p_l8648_d5bf7e70ef_13, local_t2p_l8649_123ceeed6f_14, local_t2p_l8650_7821e915fb_15, local_t2p_l8651_fd53707ff4_16, local_t2p_l8652_1dfcf40b99_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8652_1dfcf40b99_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("failures_29220")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l8652_1dfcf40b99_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l8652_1dfcf40b99_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l8635_1052460f9e_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l8636_ed6313f59d_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l8637_e0481b56c5_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l8638_858a3d1822_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l8639_fba00abb98_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l8640_334f518d0a_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l8641_5aa673a22b_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l8642_b3d4558efc_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l8643_983826829c_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l8644_59ef5e9af8_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l8645_f47afd44ce_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l8646_4dee4d9c8a_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l8647_b030f772c8_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l8648_d5bf7e70ef_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l8649_123ceeed6f_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l8650_7821e915fb_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l8651_fd53707ff4_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_28824_29_5985fd11b9(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_28824_29_5985fd11b9, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_28824_29_5985fd11b9), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_907e7fab13 = False
def fn_boot_1_script_src_mjs_t2p_async_28824_29_907e7fab13(state, local_t2p_l8709_be236dc978_0, local_t2p_l8710_4e11fcf149_1, local_t2p_l8711_03a0159d96_2, local_t2p_l8712_4f99a7ad0c_3, local_t2p_l8713_a06c5b02fa_4, local_t2p_l8714_527c0f9454_5, local_t2p_l8715_db4f7bef7c_6, local_t2p_l8716_4586440cd7_7, local_t2p_l8717_bc2f2c87c9_8, local_t2p_l8718_ecfa66af74_9, local_t2p_l8719_d69d713e25_10, local_t2p_l8720_26aba180d9_11, local_t2p_l8721_7f3bcd0eba_12, local_t2p_l8722_878e1483db_13, local_t2p_l8723_5e5442b228_14, local_t2p_l8724_6c2283a21c_15, local_t2p_l8725_4990b0625e_16, local_t2p_l8726_2b9c578e26_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28824_29_907e7fab13"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_907e7fab13, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_907e7fab13:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_907e7fab13 = True
    with state._heap.frame(state, (local_t2p_l8709_be236dc978_0, local_t2p_l8710_4e11fcf149_1, local_t2p_l8711_03a0159d96_2, local_t2p_l8712_4f99a7ad0c_3, local_t2p_l8713_a06c5b02fa_4, local_t2p_l8714_527c0f9454_5, local_t2p_l8715_db4f7bef7c_6, local_t2p_l8716_4586440cd7_7, local_t2p_l8717_bc2f2c87c9_8, local_t2p_l8718_ecfa66af74_9, local_t2p_l8719_d69d713e25_10, local_t2p_l8720_26aba180d9_11, local_t2p_l8721_7f3bcd0eba_12, local_t2p_l8722_878e1483db_13, local_t2p_l8723_5e5442b228_14, local_t2p_l8724_6c2283a21c_15, local_t2p_l8725_4990b0625e_16, local_t2p_l8726_2b9c578e26_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8726_2b9c578e26_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("preferred_29109")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l8726_2b9c578e26_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l8726_2b9c578e26_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l8709_be236dc978_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l8710_4e11fcf149_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l8711_03a0159d96_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l8712_4f99a7ad0c_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l8713_a06c5b02fa_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l8714_527c0f9454_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l8715_db4f7bef7c_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l8716_4586440cd7_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l8717_bc2f2c87c9_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l8718_ecfa66af74_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l8719_d69d713e25_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l8720_26aba180d9_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l8721_7f3bcd0eba_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l8722_878e1483db_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l8723_5e5442b228_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l8724_6c2283a21c_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l8725_4990b0625e_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_28824_29_ca2d13de8d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_28824_29_ca2d13de8d, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_28824_29_ca2d13de8d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_d39d9b3e73 = False
def fn_boot_1_script_src_mjs_t2p_async_28824_29_d39d9b3e73(state, local_t2p_l8787_04eb108d42_0, local_t2p_l8788_c13d5ce03a_1, local_t2p_l8789_9eb0dda057_2, local_t2p_l8790_8ef772d8cb_3, local_t2p_l8791_2196f49703_4, local_t2p_l8792_48eb5777bc_5, local_t2p_l8793_13330f59bd_6, local_t2p_l8794_106ddfb033_7, local_t2p_l8795_39e161c750_8, local_t2p_l8796_8f6fa4dd23_9, local_t2p_l8797_5fec94af68_10, local_t2p_l8798_9186709a1b_11, local_t2p_l8799_bcd6668580_12, local_t2p_l8800_7d9328ca8a_13, local_t2p_l8801_229c13ec08_14, local_t2p_l8802_e8e7fe7646_15, local_t2p_l8803_67797f4d96_16, local_t2p_l8804_53f21061d2_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28824_29_d39d9b3e73"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_d39d9b3e73, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_d39d9b3e73:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_28824_29_d39d9b3e73 = True
    with state._heap.frame(state, (local_t2p_l8787_04eb108d42_0, local_t2p_l8788_c13d5ce03a_1, local_t2p_l8789_9eb0dda057_2, local_t2p_l8790_8ef772d8cb_3, local_t2p_l8791_2196f49703_4, local_t2p_l8792_48eb5777bc_5, local_t2p_l8793_13330f59bd_6, local_t2p_l8794_106ddfb033_7, local_t2p_l8795_39e161c750_8, local_t2p_l8796_8f6fa4dd23_9, local_t2p_l8797_5fec94af68_10, local_t2p_l8798_9186709a1b_11, local_t2p_l8799_bcd6668580_12, local_t2p_l8800_7d9328ca8a_13, local_t2p_l8801_229c13ec08_14, local_t2p_l8802_e8e7fe7646_15, local_t2p_l8803_67797f4d96_16, local_t2p_l8804_53f21061d2_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8804_53f21061d2_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_20, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28824_28_a517d9c2bc = False
def fn_boot_1_script_src_mjs_t2p_async_28824_28_a517d9c2bc(state, local_t2p_l8965_bf62d1b805_0, local_t2p_l8966_b50618e6c5_1, local_t2p_l8967_1d60a35ef5_2, local_t2p_l8968_048c4f4ee8_3, local_t2p_l8969_eb83463e24_4, local_t2p_l8970_166184e360_5, local_t2p_l8971_bc0f876e29_6, local_t2p_l8972_c9007f9cfc_7, local_t2p_l8973_a9595eda2e_8, local_t2p_l8974_a8d45cc116_9, local_t2p_l8975_735039f4f1_10, local_t2p_l8976_579a977059_11, local_t2p_l8977_8e9d1fef8e_12, local_t2p_l8978_169e11ac19_13, local_t2p_l8979_68e80f2bde_14, local_t2p_l8980_aa313b158a_15, local_t2p_l8981_158537e77e_16, local_t2p_l8982_f42d8ad2c8_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28824_28_a517d9c2bc"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28824_28_a517d9c2bc, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28824_28_a517d9c2bc:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_28824_28_a517d9c2bc = True
    with state._heap.frame(state, (local_t2p_l8965_bf62d1b805_0, local_t2p_l8966_b50618e6c5_1, local_t2p_l8967_1d60a35ef5_2, local_t2p_l8968_048c4f4ee8_3, local_t2p_l8969_eb83463e24_4, local_t2p_l8970_166184e360_5, local_t2p_l8971_bc0f876e29_6, local_t2p_l8972_c9007f9cfc_7, local_t2p_l8973_a9595eda2e_8, local_t2p_l8974_a8d45cc116_9, local_t2p_l8975_735039f4f1_10, local_t2p_l8976_579a977059_11, local_t2p_l8977_8e9d1fef8e_12, local_t2p_l8978_169e11ac19_13, local_t2p_l8979_68e80f2bde_14, local_t2p_l8980_aa313b158a_15, local_t2p_l8981_158537e77e_16, local_t2p_l8982_f42d8ad2c8_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8982_f42d8ad2c8_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = "id"
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l8982_f42d8ad2c8_17.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l8965_bf62d1b805_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l8966_b50618e6c5_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l8967_1d60a35ef5_2.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l8968_048c4f4ee8_3.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l8969_eb83463e24_4.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l8970_166184e360_5.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l8971_bc0f876e29_6.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l8972_c9007f9cfc_7.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l8973_a9595eda2e_8.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l8974_a8d45cc116_9.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l8975_735039f4f1_10.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l8976_579a977059_11.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l8977_8e9d1fef8e_12.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l8978_169e11ac19_13.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l8979_68e80f2bde_14.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l8980_aa313b158a_15.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l8981_158537e77e_16.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                def value_61(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_28824_28_ea9470652c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_62 = capture0.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture1.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture2.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture3.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture4.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture5.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture6.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture7.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture8.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture9.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture10.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture11.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture12.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture13.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture14.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture15.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture16.get()
                        value_95 = _Cell(value_94)
                        return value_61(value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95)
                    return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_28824_28_ea9470652c, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_28824_28_ea9470652c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_96 = _roots.keep(value_61(value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60))
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_97)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28824_28_03c77531ed = False
def fn_boot_1_script_src_mjs_t2p_async_28824_28_03c77531ed(state, local_t2p_l9037_253bacbe55_0, local_t2p_l9038_bec48ae89d_1, local_t2p_l9039_6c7365a353_2, local_t2p_l9040_c7199e80a2_3, local_t2p_l9041_b27a310cd1_4, local_t2p_l9042_b683850467_5, local_t2p_l9043_db55ee10f3_6, local_t2p_l9044_62f3d81af8_7, local_t2p_l9045_8fc1160d90_8, local_t2p_l9046_565eb055c8_9, local_t2p_l9047_c61f7c00e5_10, local_t2p_l9048_8891230c84_11, local_t2p_l9049_f2a219c5fc_12, local_t2p_l9050_d7c553e483_13, local_t2p_l9051_dc1704d816_14, local_t2p_l9052_8e85ad6dfd_15, local_t2p_l9053_3c0f336b4b_16, local_t2p_l9054_a9c6b82efc_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28824_28_03c77531ed"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28824_28_03c77531ed, unit_2a1fc5025fbf, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28824_28_03c77531ed:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_28824_28_03c77531ed = True
    with state._heap.frame(state, (local_t2p_l9037_253bacbe55_0, local_t2p_l9038_bec48ae89d_1, local_t2p_l9039_6c7365a353_2, local_t2p_l9040_c7199e80a2_3, local_t2p_l9041_b27a310cd1_4, local_t2p_l9042_b683850467_5, local_t2p_l9043_db55ee10f3_6, local_t2p_l9044_62f3d81af8_7, local_t2p_l9045_8fc1160d90_8, local_t2p_l9046_565eb055c8_9, local_t2p_l9047_c61f7c00e5_10, local_t2p_l9048_8891230c84_11, local_t2p_l9049_f2a219c5fc_12, local_t2p_l9050_d7c553e483_13, local_t2p_l9051_dc1704d816_14, local_t2p_l9052_8e85ad6dfd_15, local_t2p_l9053_3c0f336b4b_16, local_t2p_l9054_a9c6b82efc_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9054_a9c6b82efc_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("row_28837")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9054_a9c6b82efc_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l9054_a9c6b82efc_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l9037_253bacbe55_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l9038_bec48ae89d_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l9039_6c7365a353_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l9040_c7199e80a2_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9041_b27a310cd1_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l9042_b683850467_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l9043_db55ee10f3_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l9044_62f3d81af8_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l9045_8fc1160d90_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l9046_565eb055c8_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l9047_c61f7c00e5_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l9048_8891230c84_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l9049_f2a219c5fc_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l9050_d7c553e483_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l9051_dc1704d816_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l9052_8e85ad6dfd_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l9053_3c0f336b4b_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_28824_28_614a9b8828(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_28824_28_614a9b8828, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_28824_28_614a9b8828), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30372_31_f3b0fb6f35 = False
def fn_boot_1_script_src_mjs_t2p_async_30372_31_f3b0fb6f35(state, local_t2p_l9291_1e548695fc_0, local_t2p_l9292_d7f0b3b6ac_1, local_t2p_l9293_4c34d21d97_2, local_t2p_l9294_786c62a0dd_3, local_t2p_l9295_6f90c359ac_4, local_t2p_l9296_e918c2a0c2_5, local_t2p_l9297_eb6dbbdd84_6, local_t2p_l9298_a8df5d23ba_7, local_t2p_l9299_3f7b5718ec_8, local_t2p_l9300_ed10f2a5f7_9, local_t2p_l9301_85341629fb_10, local_t2p_l9302_88fe43a65b_11, local_t2p_l9303_03f8baecda_12, local_t2p_l9304_83b8fea438_13, local_t2p_l9305_f8829de7e8_14, local_t2p_l9306_2883f67704_15, local_t2p_l9307_af8b23156b_16, local_t2p_l9308_156e8402fb_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30372_31_f3b0fb6f35"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30372_31_f3b0fb6f35, unit_72981a21d3ff, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30372_31_f3b0fb6f35:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_30372_31_f3b0fb6f35 = True
    with state._heap.frame(state, (local_t2p_l9291_1e548695fc_0, local_t2p_l9292_d7f0b3b6ac_1, local_t2p_l9293_4c34d21d97_2, local_t2p_l9294_786c62a0dd_3, local_t2p_l9295_6f90c359ac_4, local_t2p_l9296_e918c2a0c2_5, local_t2p_l9297_eb6dbbdd84_6, local_t2p_l9298_a8df5d23ba_7, local_t2p_l9299_3f7b5718ec_8, local_t2p_l9300_ed10f2a5f7_9, local_t2p_l9301_85341629fb_10, local_t2p_l9302_88fe43a65b_11, local_t2p_l9303_03f8baecda_12, local_t2p_l9304_83b8fea438_13, local_t2p_l9305_f8829de7e8_14, local_t2p_l9306_2883f67704_15, local_t2p_l9307_af8b23156b_16, local_t2p_l9308_156e8402fb_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9308_156e8402fb_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("packageName_31001")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9308_156e8402fb_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l9308_156e8402fb_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l9291_1e548695fc_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l9292_d7f0b3b6ac_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l9293_4c34d21d97_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l9294_786c62a0dd_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9295_6f90c359ac_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l9296_e918c2a0c2_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l9297_eb6dbbdd84_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l9298_a8df5d23ba_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l9299_3f7b5718ec_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l9300_ed10f2a5f7_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l9301_85341629fb_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l9302_88fe43a65b_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l9303_03f8baecda_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l9304_83b8fea438_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l9305_f8829de7e8_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l9306_2883f67704_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l9307_af8b23156b_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_30372_31_ba8b3828ed(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_30372_31_ba8b3828ed, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_30372_31_ba8b3828ed), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_d026499983 = False
def fn_boot_1_script_src_mjs_t2p_async_30372_30_d026499983(state, local_t2p_l9309_bb0e13c891_0, local_t2p_l9310_9927d1926c_1, local_t2p_l9311_0d7eb7fa99_2, local_t2p_l9312_3040d5aed2_3, local_t2p_l9313_ff89789414_4, local_t2p_l9314_27fce25c28_5, local_t2p_l9315_cf30ec6a5e_6, local_t2p_l9316_c1c7d6bf72_7, local_t2p_l9317_a74baf440c_8, local_t2p_l9318_d24b610eff_9, local_t2p_l9319_4ce66b1a08_10, local_t2p_l9320_766fec8417_11, local_t2p_l9321_fb23d49c72_12, local_t2p_l9322_735cefe206_13, local_t2p_l9323_d367667964_14, local_t2p_l9324_d958ad92e6_15, local_t2p_l9325_98d00a77dd_16, local_t2p_l9326_5453479b4a_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30372_30_d026499983"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_d026499983, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_d026499983:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_d026499983 = True
    with state._heap.frame(state, (local_t2p_l9309_bb0e13c891_0, local_t2p_l9310_9927d1926c_1, local_t2p_l9311_0d7eb7fa99_2, local_t2p_l9312_3040d5aed2_3, local_t2p_l9313_ff89789414_4, local_t2p_l9314_27fce25c28_5, local_t2p_l9315_cf30ec6a5e_6, local_t2p_l9316_c1c7d6bf72_7, local_t2p_l9317_a74baf440c_8, local_t2p_l9318_d24b610eff_9, local_t2p_l9319_4ce66b1a08_10, local_t2p_l9320_766fec8417_11, local_t2p_l9321_fb23d49c72_12, local_t2p_l9322_735cefe206_13, local_t2p_l9323_d367667964_14, local_t2p_l9324_d958ad92e6_15, local_t2p_l9325_98d00a77dd_16, local_t2p_l9326_5453479b4a_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9326_5453479b4a_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("packageName_31001")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("packageName")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_20, value_21, value_22, value_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = local_t2p_l9326_5453479b4a_17.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l9309_bb0e13c891_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l9310_9927d1926c_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l9311_0d7eb7fa99_2.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l9312_3040d5aed2_3.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l9313_ff89789414_4.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9314_27fce25c28_5.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l9315_cf30ec6a5e_6.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l9316_c1c7d6bf72_7.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l9317_a74baf440c_8.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l9318_d24b610eff_9.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l9319_4ce66b1a08_10.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l9320_766fec8417_11.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l9321_fb23d49c72_12.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l9322_735cefe206_13.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l9323_d367667964_14.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l9324_d958ad92e6_15.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l9325_98d00a77dd_16.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                def value_61(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return fn_boot_1_script_src_mjs_t2p_async_30372_31_f3b0fb6f35(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_62 = capture0.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture1.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture2.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture3.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture4.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture5.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture6.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture7.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture8.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture9.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture10.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture11.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture12.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture13.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture14.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture15.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture16.get()
                        value_95 = _Cell(value_94)
                        return value_61(value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95)
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_30372_31_f3b0fb6f35, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_30372_31_f3b0fb6f35), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_96 = _roots.keep(value_61(value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60))
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_97)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_79a50331cb = False
def fn_boot_1_script_src_mjs_t2p_async_30372_30_79a50331cb(state, local_t2p_l9866_fec3aae54f_0, local_t2p_l9867_dc7843995d_1, local_t2p_l9868_d4c79c2bd0_2, local_t2p_l9869_52c592ad88_3, local_t2p_l9870_6cbe6e90ec_4, local_t2p_l9871_4217349b77_5, local_t2p_l9872_23f00317b6_6, local_t2p_l9873_008141fa6a_7, local_t2p_l9874_c0ef462189_8, local_t2p_l9875_2e878f121b_9, local_t2p_l9876_d178f08563_10, local_t2p_l9877_dc77011c82_11, local_t2p_l9878_2f29ee58d3_12, local_t2p_l9879_4686e55719_13, local_t2p_l9880_354b1a1148_14, local_t2p_l9881_1f330bd490_15, local_t2p_l9882_6be6ef8b67_16, local_t2p_l9883_0a5cb7b745_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30372_30_79a50331cb"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_79a50331cb, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_79a50331cb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_79a50331cb = True
    with state._heap.frame(state, (local_t2p_l9866_fec3aae54f_0, local_t2p_l9867_dc7843995d_1, local_t2p_l9868_d4c79c2bd0_2, local_t2p_l9869_52c592ad88_3, local_t2p_l9870_6cbe6e90ec_4, local_t2p_l9871_4217349b77_5, local_t2p_l9872_23f00317b6_6, local_t2p_l9873_008141fa6a_7, local_t2p_l9874_c0ef462189_8, local_t2p_l9875_2e878f121b_9, local_t2p_l9876_d178f08563_10, local_t2p_l9877_dc77011c82_11, local_t2p_l9878_2f29ee58d3_12, local_t2p_l9879_4686e55719_13, local_t2p_l9880_354b1a1148_14, local_t2p_l9881_1f330bd490_15, local_t2p_l9882_6be6ef8b67_16, local_t2p_l9883_0a5cb7b745_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9883_0a5cb7b745_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l9883_0a5cb7b745_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_20, value_24)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_7aa51b796c = False
def fn_boot_1_script_src_mjs_t2p_async_30372_30_7aa51b796c(state, local_t2p_l9948_ec0da9a10e_0, local_t2p_l9949_deab8814d4_1, local_t2p_l9950_e8ff760928_2, local_t2p_l9951_460a76537f_3, local_t2p_l9952_960372de12_4, local_t2p_l9953_58a7de5f0f_5, local_t2p_l9954_a189286bcd_6, local_t2p_l9955_75cb27439f_7, local_t2p_l9956_1b21a0623f_8, local_t2p_l9957_2bb43c75b8_9, local_t2p_l9958_f4a765cf42_10, local_t2p_l9959_7d715aaf17_11, local_t2p_l9960_1e90b3a9cc_12, local_t2p_l9961_7c1ae1fafa_13, local_t2p_l9962_512c38cec8_14, local_t2p_l9963_a542ab422f_15, local_t2p_l9964_18964034fc_16, local_t2p_l9965_b0a4fc03b6_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30372_30_7aa51b796c"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_7aa51b796c, unit_4546ae49b926, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_7aa51b796c:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_30372_30_7aa51b796c = True
    with state._heap.frame(state, (local_t2p_l9948_ec0da9a10e_0, local_t2p_l9949_deab8814d4_1, local_t2p_l9950_e8ff760928_2, local_t2p_l9951_460a76537f_3, local_t2p_l9952_960372de12_4, local_t2p_l9953_58a7de5f0f_5, local_t2p_l9954_a189286bcd_6, local_t2p_l9955_75cb27439f_7, local_t2p_l9956_1b21a0623f_8, local_t2p_l9957_2bb43c75b8_9, local_t2p_l9958_f4a765cf42_10, local_t2p_l9959_7d715aaf17_11, local_t2p_l9960_1e90b3a9cc_12, local_t2p_l9961_7c1ae1fafa_13, local_t2p_l9962_512c38cec8_14, local_t2p_l9963_a542ab422f_15, local_t2p_l9964_18964034fc_16, local_t2p_l9965_b0a4fc03b6_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l9965_b0a4fc03b6_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("cycleStart_30422")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l9965_b0a4fc03b6_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l9965_b0a4fc03b6_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l9948_ec0da9a10e_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l9949_deab8814d4_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l9950_e8ff760928_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l9951_460a76537f_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l9952_960372de12_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l9953_58a7de5f0f_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l9954_a189286bcd_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l9955_75cb27439f_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l9956_1b21a0623f_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l9957_2bb43c75b8_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l9958_f4a765cf42_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l9959_7d715aaf17_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l9960_1e90b3a9cc_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l9961_7c1ae1fafa_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l9962_512c38cec8_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l9963_a542ab422f_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l9964_18964034fc_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_30372_30_46c0463239(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_30372_30_46c0463239, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_30372_30_46c0463239), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_7295b66da1 = False
def fn_boot_1_script_src_mjs_t2p_async_31207_31_7295b66da1(state, local_t2p_l10338_30e761df34_0, local_t2p_l10339_f99d48cce0_1, local_t2p_l10340_fc12f51408_2, local_t2p_l10341_b908cb912e_3, local_t2p_l10342_c92833b950_4, local_t2p_l10343_5b3c59b0dc_5, local_t2p_l10344_4c8bc5a8b9_6, local_t2p_l10345_38901f589e_7, local_t2p_l10346_f5ec9054fc_8, local_t2p_l10347_8e0f3a3af0_9, local_t2p_l10348_d115d6b0a6_10, local_t2p_l10349_bc8eea4eae_11, local_t2p_l10350_5206cee900_12, local_t2p_l10351_ea4357e3b4_13, local_t2p_l10352_98c3829717_14, local_t2p_l10353_fca45a4a25_15, local_t2p_l10354_a3042a4e90_16, local_t2p_l10355_6ed1326749_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_31207_31_7295b66da1"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_7295b66da1, unit_a28d0c353178, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_7295b66da1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_async_31207_31_7295b66da1 = True
    with state._heap.frame(state, (local_t2p_l10338_30e761df34_0, local_t2p_l10339_f99d48cce0_1, local_t2p_l10340_fc12f51408_2, local_t2p_l10341_b908cb912e_3, local_t2p_l10342_c92833b950_4, local_t2p_l10343_5b3c59b0dc_5, local_t2p_l10344_4c8bc5a8b9_6, local_t2p_l10345_38901f589e_7, local_t2p_l10346_f5ec9054fc_8, local_t2p_l10347_8e0f3a3af0_9, local_t2p_l10348_d115d6b0a6_10, local_t2p_l10349_bc8eea4eae_11, local_t2p_l10350_5206cee900_12, local_t2p_l10351_ea4357e3b4_13, local_t2p_l10352_98c3829717_14, local_t2p_l10353_fca45a4a25_15, local_t2p_l10354_a3042a4e90_16, local_t2p_l10355_6ed1326749_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10355_6ed1326749_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l10355_6ed1326749_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l10338_30e761df34_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l10339_f99d48cce0_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l10340_fc12f51408_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l10341_b908cb912e_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l10342_c92833b950_4.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l10343_5b3c59b0dc_5.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l10344_4c8bc5a8b9_6.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l10345_38901f589e_7.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l10346_f5ec9054fc_8.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l10347_8e0f3a3af0_9.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l10348_d115d6b0a6_10.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l10349_bc8eea4eae_11.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l10350_5206cee900_12.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l10351_ea4357e3b4_13.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l10352_98c3829717_14.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l10353_fca45a4a25_15.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l10354_a3042a4e90_16.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                def value_59(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_31207_31_8fdfba45f0(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_60 = capture0.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture1.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture2.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture3.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture4.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture5.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture6.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture7.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture8.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture9.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture10.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture11.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture12.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture13.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture14.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture15.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture16.get()
                        value_93 = _Cell(value_92)
                        return value_59(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93)
                    return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_31207_31_8fdfba45f0, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_31207_31_8fdfba45f0), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_94 = _roots.keep(value_59(value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58))
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_20, value_24, value_95)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_87e51ff9cf = False
def fn_boot_1_script_src_mjs_t2p_async_33147_33_87e51ff9cf(state, local_t2p_l10879_9fffb55621_0, local_t2p_l10880_1d27a175cd_1, local_t2p_l10881_c4d7cbd4b9_2, local_t2p_l10882_943786f3d6_3, local_t2p_l10883_ee2b26bcef_4, local_t2p_l10884_b1c11eb086_5, local_t2p_l10885_468a8fc3fa_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33147_33_87e51ff9cf"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_87e51ff9cf, unit_232313f05355, unit_73e301235121, unit_8312887ac02f, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_87e51ff9cf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_87e51ff9cf = True
    with state._heap.frame(state, (local_t2p_l10879_9fffb55621_0, local_t2p_l10880_1d27a175cd_1, local_t2p_l10881_c4d7cbd4b9_2, local_t2p_l10882_943786f3d6_3, local_t2p_l10883_ee2b26bcef_4, local_t2p_l10884_b1c11eb086_5, local_t2p_l10885_468a8fc3fa_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10885_468a8fc3fa_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l10881_c4d7cbd4b9_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_16 = local_t2p_l10885_468a8fc3fa_6.get()
                                        _stmt_stack[-1].append(value_16)
                                        value_17 = _Cell(value_16)
                                        _stmt_stack[-1].append(value_17)
                                        value_18 = _Cell("options_33158")
                                        _stmt_stack[-1].append(value_18)
                                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, value_18)
                                        _stmt_stack[-1].append(value_19)
                                        local_t2p_l10886_994b6d1cb0_19 = value_19
                                        _roots.scopes[-1].append(local_t2p_l10886_994b6d1cb0_19)
                                    value_21 = local_t2p_l10886_994b6d1cb0_19
                                    value_22 = value_21.tag
                                    value_23 = value_22 == 0
                                    value_24 = value_23
                                    if not value_23:
                                        value_25 = local_t2p_l10886_994b6d1cb0_19
                                        value_26 = value_25.tag
                                        value_27 = value_26 == 1
                                        value_24 = value_27
                                    if value_24:
                                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_29)
                                        value_28 = value_29
                                    else:
                                        value_30 = local_t2p_l10886_994b6d1cb0_19
                                        value_31 = _Cell(value_30)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = _Cell("deps")
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                                        _stmt_stack[-1].append(value_33)
                                        value_28 = value_33
                                    value_34 = _roots.keep(value_28)
                                local_t2p_l10887_ee1f6b2b48_34 = value_34
                                _roots.scopes[-1].append(local_t2p_l10887_ee1f6b2b48_34)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_36 = local_t2p_l10887_ee1f6b2b48_34
                            value_37 = value_36.tag
                            value_38 = value_37 == 0
                            value_39 = value_38
                            if not value_38:
                                value_40 = local_t2p_l10887_ee1f6b2b48_34
                                value_41 = value_40.tag
                                value_42 = value_41 == 1
                                value_39 = value_42
                            if value_39:
                                with _roots.heap.scope_context:
                                    try:
                                        value_44 = _Vector([], 0)
                                        local_t2p_l10888_49c9cb3f54_44 = _roots.bind(_Cell(value_44))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_46 = _roots.keep(local_t2p_l10888_49c9cb3f54_44)
                                    value_47 = value_46
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_48)
                                _stmt_stack[-1].append(value_49)
                                value_43 = value_49
                            else:
                                value_50 = local_t2p_l10887_ee1f6b2b48_34
                                value_43 = value_50
                            value_51 = _roots.keep(value_43)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = "require.async("
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_56 = _Cell("JSON")
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell(True)
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_56, value_57)
                                _stmt_stack[-1].append(value_58)
                                local_t2p_l10889_de1c4b58c0_58 = value_58
                                _roots.scopes[-1].append(local_t2p_l10889_de1c4b58c0_58)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_60 = local_t2p_l10889_de1c4b58c0_58
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = "stringify"
                                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_61, value_64)
                                _stmt_stack[-1].append(value_65)
                                local_t2p_l10890_74ae902fd9_65 = value_65
                                _roots.scopes[-1].append(local_t2p_l10890_74ae902fd9_65)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_67 = local_t2p_l10889_de1c4b58c0_58
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = local_t2p_l10890_74ae902fd9_65
                                value_70 = _Cell(value_69)
                                _stmt_stack[-1].append(value_70)
                                value_71 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_68, value_70)
                                _stmt_stack[-1].append(value_71)
                                local_t2p_l10891_b38cd4f3c5_71 = value_71
                                _roots.scopes[-1].append(local_t2p_l10891_b38cd4f3c5_71)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_73 = local_t2p_l10891_b38cd4f3c5_71
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = local_t2p_l10889_de1c4b58c0_58
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = local_t2p_l10890_74ae902fd9_65
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_79 = local_t2p_l10885_468a8fc3fa_6.get()
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell("spec_33153")
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_80, value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _roots.keep(_Vector([value_83], 1))
                                    local_t2p_l10892_dee292d8d0_84 = _roots.bind(_Cell(value_84))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_86 = _roots.keep(local_t2p_l10892_dee292d8d0_84)
                                value_87 = value_86
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_74, value_76, value_78, value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = value_89
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = ")"
                        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_93, value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_55, value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _roots.keep(_Vector([value_52, value_100], 2))
                        local_t2p_l10893_c686dd6126_101 = _roots.bind(_Cell(value_101))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_103 = _roots.keep(local_t2p_l10893_c686dd6126_101)
                    value_104 = value_103
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell("chunkFilesOf")
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(True)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_13, value_15, value_105, value_106, value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_9, value_109)
            except (_Return, _Thrown) as _stmt_error:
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
                value_111 = local_t2p_l10885_468a8fc3fa_6.get()
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = local_t2p_l10879_9fffb55621_0.get()
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = local_t2p_l10880_1d27a175cd_1.get()
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = local_t2p_l10881_c4d7cbd4b9_2.get()
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = local_t2p_l10882_943786f3d6_3.get()
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = local_t2p_l10883_ee2b26bcef_4.get()
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = local_t2p_l10884_b1c11eb086_5.get()
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                def value_125(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_33147_33_13d12e3b86(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_126 = capture0.get()
                        value_127 = _storage._copy_e18b50ad06c684(value_126, True)
                        value_128 = _Cell(value_127)
                        value_129 = capture1.get()
                        value_130 = _Cell(value_129)
                        value_131 = capture2.get()
                        value_132 = _Cell(value_131)
                        value_133 = capture3.get()
                        value_134 = _storage._copy_e18b50ad06c684(value_133, True)
                        value_135 = _Cell(value_134)
                        value_136 = capture4.get()
                        value_137 = _Cell(value_136)
                        value_138 = capture5.get()
                        value_139 = _Cell(value_138)
                        return value_125(value_128, value_130, value_132, value_135, value_137, value_139)
                    return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_33147_33_13d12e3b86, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_33147_33_13d12e3b86), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_140 = _roots.keep(value_125(value_114, value_116, value_118, value_120, value_122, value_124))
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_112, value_141)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_f764f4f344 = False
def fn_boot_1_script_src_mjs_t2p_async_33147_33_f764f4f344(state, local_t2p_l10996_774c0705f7_0, local_t2p_l10997_cf94b3283d_1, local_t2p_l10998_4d31072661_2, local_t2p_l10999_54fbb2e947_3, local_t2p_l11000_8b9b28fcc3_4, local_t2p_l11001_e16a07c699_5, local_t2p_l11002_0d93c3f0f6_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33147_33_f764f4f344"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_f764f4f344, unit_72981a21d3ff, unit_8312887ac02f, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_f764f4f344:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_33147_33_f764f4f344 = True
    with state._heap.frame(state, (local_t2p_l10996_774c0705f7_0, local_t2p_l10997_cf94b3283d_1, local_t2p_l10998_4d31072661_2, local_t2p_l10999_54fbb2e947_3, local_t2p_l11000_8b9b28fcc3_4, local_t2p_l11001_e16a07c699_5, local_t2p_l11002_0d93c3f0f6_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l11002_0d93c3f0f6_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_11)
                if value_12:
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l11002_0d93c3f0f6_6.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = local_t2p_l10996_774c0705f7_0.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l10997_cf94b3283d_1.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l10998_4d31072661_2.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l10999_54fbb2e947_3.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l11000_8b9b28fcc3_4.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l11001_e16a07c699_5.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        def value_27(capture0, capture1, capture2, capture3, capture4, capture5):
                            def invoke(argument6):
                                return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_33147_33_70af88c2bc(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                            def clone():
                                value_28 = capture0.get()
                                value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                                value_30 = _Cell(value_29)
                                value_31 = capture1.get()
                                value_32 = _Cell(value_31)
                                value_33 = capture2.get()
                                value_34 = _Cell(value_33)
                                value_35 = capture3.get()
                                value_36 = _storage._copy_e18b50ad06c684(value_35, True)
                                value_37 = _Cell(value_36)
                                value_38 = capture4.get()
                                value_39 = _Cell(value_38)
                                value_40 = capture5.get()
                                value_41 = _Cell(value_40)
                                return value_27(value_30, value_32, value_34, value_37, value_39, value_41)
                            return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_33147_33_70af88c2bc, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_33147_33_70af88c2bc), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                        value_42 = _roots.keep(value_27(value_16, value_18, value_20, value_22, value_24, value_26))
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_43)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_45 = local_t2p_l11002_0d93c3f0f6_6.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l10996_774c0705f7_0.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l10997_cf94b3283d_1.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l10998_4d31072661_2.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l10999_54fbb2e947_3.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l11000_8b9b28fcc3_4.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l11001_e16a07c699_5.get()
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        def value_59(capture0, capture1, capture2, capture3, capture4, capture5):
                            def invoke(argument6):
                                return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_33147_33_40039fa4dc(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                            def clone():
                                value_60 = capture0.get()
                                value_61 = _storage._copy_e18b50ad06c684(value_60, True)
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture3.get()
                                value_68 = _storage._copy_e18b50ad06c684(value_67, True)
                                value_69 = _Cell(value_68)
                                value_70 = capture4.get()
                                value_71 = _Cell(value_70)
                                value_72 = capture5.get()
                                value_73 = _Cell(value_72)
                                return value_59(value_62, value_64, value_66, value_69, value_71, value_73)
                            return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_33147_33_40039fa4dc, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_33147_33_40039fa4dc), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                        value_74 = _roots.keep(value_59(value_48, value_50, value_52, value_54, value_56, value_58))
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_46, value_75)
                    except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_call_32342____f02100778f = False
def fn_boot_1_script_src_mjs_t2p_call_32342____f02100778f(state, local_t2p_l11089_c120bb55a6_0, local_t2p_l11090_ecf1779b1c_1, local_t2p_l11091_a317524c89_2, local_t2p_l11092_f743e1d3e2_3, local_t2p_l11093_f06afa1a29_4, local_t2p_l11094_3bba2d1d31_5, local_t2p_l11095_0652172ced_6, local_t2p_l11096_2fcbd066b8_7, local_t2p_l11097_9369f87c4c_8, local_t2p_l11098_da18395524_9, local_t2p_l11099_c21bd38dd9_10, local_t2p_l11100_65b80d37d9_11, local_t2p_l11101_3bfcbd903c_12, local_t2p_l11102_d4181ecd46_13, local_t2p_l11103_00816c99f8_14, local_t2p_l11104_67cd724e1c_15, local_t2p_l11105_f3d072f62d_16, local_t2p_l11106_45166e0e8c_17, local_t2p_l11107_c80c573e1a_18):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_32342____f02100778f"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_32342____f02100778f, unit_757fa30fdc3a, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_32342____f02100778f:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_32342____f02100778f = True
    with state._heap.frame(state, (local_t2p_l11089_c120bb55a6_0, local_t2p_l11090_ecf1779b1c_1, local_t2p_l11091_a317524c89_2, local_t2p_l11092_f743e1d3e2_3, local_t2p_l11093_f06afa1a29_4, local_t2p_l11094_3bba2d1d31_5, local_t2p_l11095_0652172ced_6, local_t2p_l11096_2fcbd066b8_7, local_t2p_l11097_9369f87c4c_8, local_t2p_l11098_da18395524_9, local_t2p_l11099_c21bd38dd9_10, local_t2p_l11100_65b80d37d9_11, local_t2p_l11101_3bfcbd903c_12, local_t2p_l11102_d4181ecd46_13, local_t2p_l11103_00816c99f8_14, local_t2p_l11104_67cd724e1c_15, local_t2p_l11105_f3d072f62d_16, local_t2p_l11106_45166e0e8c_17, local_t2p_l11107_c80c573e1a_18,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l11089_c120bb55a6_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l11090_ecf1779b1c_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l11091_a317524c89_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l11092_f743e1d3e2_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l11093_f06afa1a29_4.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l11094_3bba2d1d31_5.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l11095_0652172ced_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l11096_2fcbd066b8_7.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l11097_9369f87c4c_8.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l11098_da18395524_9.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l11099_c21bd38dd9_10.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l11100_65b80d37d9_11.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l11101_3bfcbd903c_12.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l11102_d4181ecd46_13.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l11103_00816c99f8_14.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l11104_67cd724e1c_15.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l11105_f3d072f62d_16.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l11106_45166e0e8c_17.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l11107_c80c573e1a_18.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(0.0)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l11107_c80c573e1a_18.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(1.0)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_62, value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l11107_c80c573e1a_18.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(2.0)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_67, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_method_32342___a8c395cafc(state, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_60, value_65, value_70)
                _stmt_stack[-1].append(value_71)
                _roots.operands[0].append(value_71)
                return value_71
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33614_34_c0a937fab5 = False
def fn_boot_1_script_src_mjs_t2p_async_33614_34_c0a937fab5(state, local_t2p_l11224_1e70684af5_0, local_t2p_l11225_231db68336_1, local_t2p_l11226_b76039bc93_2, local_t2p_l11227_2f9c93da7a_3, local_t2p_l11228_a87cdae8e8_4, local_t2p_l11229_98389e0409_5, local_t2p_l11230_04b4c98b4e_6, local_t2p_l11231_c533f3058c_7, local_t2p_l11232_6cf8540aa9_8, local_t2p_l11233_c5964b24ec_9, local_t2p_l11234_f5d42100fa_10, local_t2p_l11235_ae01d340dc_11, local_t2p_l11236_740cb51544_12, local_t2p_l11237_50dae9f5d5_13, local_t2p_l11238_a4860ed5b4_14, local_t2p_l11239_1876e26a67_15, local_t2p_l11240_69d4f114ed_16, local_t2p_l11241_ce56b1f3dc_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33614_34_c0a937fab5"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33614_34_c0a937fab5, unit_978244ecfe9e, unit_a1c2deaa9dde, unit_a28d0c353178, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33614_34_c0a937fab5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_async_33614_34_c0a937fab5 = True
    with state._heap.frame(state, (local_t2p_l11224_1e70684af5_0, local_t2p_l11225_231db68336_1, local_t2p_l11226_b76039bc93_2, local_t2p_l11227_2f9c93da7a_3, local_t2p_l11228_a87cdae8e8_4, local_t2p_l11229_98389e0409_5, local_t2p_l11230_04b4c98b4e_6, local_t2p_l11231_c533f3058c_7, local_t2p_l11232_6cf8540aa9_8, local_t2p_l11233_c5964b24ec_9, local_t2p_l11234_f5d42100fa_10, local_t2p_l11235_ae01d340dc_11, local_t2p_l11236_740cb51544_12, local_t2p_l11237_50dae9f5d5_13, local_t2p_l11238_a4860ed5b4_14, local_t2p_l11239_1876e26a67_15, local_t2p_l11240_69d4f114ed_16, local_t2p_l11241_ce56b1f3dc_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11241_ce56b1f3dc_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l11241_ce56b1f3dc_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l11224_1e70684af5_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l11225_231db68336_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l11226_b76039bc93_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l11227_2f9c93da7a_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l11228_a87cdae8e8_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l11229_98389e0409_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l11230_04b4c98b4e_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l11231_c533f3058c_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l11232_6cf8540aa9_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l11233_c5964b24ec_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l11234_f5d42100fa_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l11235_ae01d340dc_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l11236_740cb51544_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l11237_50dae9f5d5_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l11238_a4860ed5b4_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l11239_1876e26a67_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l11240_69d4f114ed_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_33614_34_88d0cb992b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_61 = capture0.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture3.get()
                                value_68 = _Cell(value_67)
                                value_69 = capture4.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture5.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture6.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture7.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture8.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture9.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture10.get()
                                value_82 = _Cell(value_81)
                                value_83 = capture11.get()
                                value_84 = _Cell(value_83)
                                value_85 = capture12.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture13.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture14.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture15.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture16.get()
                                value_94 = _Cell(value_93)
                                return value_60(value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94)
                            return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_33614_34_88d0cb992b, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_33614_34_88d0cb992b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_95 = _roots.keep(value_60(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59))
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_96)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_98 = local_t2p_l11241_ce56b1f3dc_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l11224_1e70684af5_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l11225_231db68336_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l11226_b76039bc93_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l11227_2f9c93da7a_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l11228_a87cdae8e8_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l11229_98389e0409_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l11230_04b4c98b4e_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l11231_c533f3058c_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l11232_6cf8540aa9_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l11233_c5964b24ec_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l11234_f5d42100fa_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l11235_ae01d340dc_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l11236_740cb51544_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l11237_50dae9f5d5_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l11238_a4860ed5b4_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l11239_1876e26a67_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l11240_69d4f114ed_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_33614_34_c779e923a9(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_135 = capture0.get()
                                value_136 = _Cell(value_135)
                                value_137 = capture1.get()
                                value_138 = _Cell(value_137)
                                value_139 = capture2.get()
                                value_140 = _Cell(value_139)
                                value_141 = capture3.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture4.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture5.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture6.get()
                                value_148 = _Cell(value_147)
                                value_149 = capture7.get()
                                value_150 = _Cell(value_149)
                                value_151 = capture8.get()
                                value_152 = _Cell(value_151)
                                value_153 = capture9.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture10.get()
                                value_156 = _Cell(value_155)
                                value_157 = capture11.get()
                                value_158 = _Cell(value_157)
                                value_159 = capture12.get()
                                value_160 = _Cell(value_159)
                                value_161 = capture13.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture14.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture15.get()
                                value_166 = _Cell(value_165)
                                value_167 = capture16.get()
                                value_168 = _Cell(value_167)
                                return value_134(value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166, value_168)
                            return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_33614_34_c779e923a9, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_33614_34_c779e923a9), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_169 = _roots.keep(value_134(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133))
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_99, value_170)
                    except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_39837a950c = False
def fn_boot_1_script_src_mjs_t2p_async_33614_33_39837a950c(state, local_t2p_l11564_445ba359b0_0, local_t2p_l11565_c445343445_1, local_t2p_l11566_ab9a7a40c8_2, local_t2p_l11567_a51205b125_3, local_t2p_l11568_f78f335896_4, local_t2p_l11569_3be9150967_5, local_t2p_l11570_5a49186423_6, local_t2p_l11571_97a81e5489_7, local_t2p_l11572_3c3af9d15e_8, local_t2p_l11573_5bb89cc175_9, local_t2p_l11574_9c10af1a2d_10, local_t2p_l11575_ee0bb6a581_11, local_t2p_l11576_9feb9a943a_12, local_t2p_l11577_2bedff8602_13, local_t2p_l11578_4a6c659575_14, local_t2p_l11579_cb44047d7e_15, local_t2p_l11580_8ffaedf1d2_16, local_t2p_l11581_c486da6ac1_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33614_33_39837a950c"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_39837a950c, unit_58ae29564c0d, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_39837a950c:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_39837a950c = True
    with state._heap.frame(state, (local_t2p_l11564_445ba359b0_0, local_t2p_l11565_c445343445_1, local_t2p_l11566_ab9a7a40c8_2, local_t2p_l11567_a51205b125_3, local_t2p_l11568_f78f335896_4, local_t2p_l11569_3be9150967_5, local_t2p_l11570_5a49186423_6, local_t2p_l11571_97a81e5489_7, local_t2p_l11572_3c3af9d15e_8, local_t2p_l11573_5bb89cc175_9, local_t2p_l11574_9c10af1a2d_10, local_t2p_l11575_ee0bb6a581_11, local_t2p_l11576_9feb9a943a_12, local_t2p_l11577_2bedff8602_13, local_t2p_l11578_4a6c659575_14, local_t2p_l11579_cb44047d7e_15, local_t2p_l11580_8ffaedf1d2_16, local_t2p_l11581_c486da6ac1_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11581_c486da6ac1_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_21 = local_t2p_l11581_c486da6ac1_17.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell("generations")
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                                _stmt_stack[-1].append(value_26)
                                local_t2p_l11582_3a90e031b3_26 = value_26
                                _roots.scopes[-1].append(local_t2p_l11582_3a90e031b3_26)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_28 = local_t2p_l11582_3a90e031b3_26
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = "get"
                                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                                _stmt_stack[-1].append(value_33)
                                local_t2p_l11583_87de44ba30_33 = value_33
                                _roots.scopes[-1].append(local_t2p_l11583_87de44ba30_33)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_35 = local_t2p_l11582_3a90e031b3_26
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = local_t2p_l11583_87de44ba30_33
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                                _stmt_stack[-1].append(value_39)
                                local_t2p_l11584_50b713906a_39 = value_39
                                _roots.scopes[-1].append(local_t2p_l11584_50b713906a_39)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_41 = local_t2p_l11584_50b713906a_39
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l11582_3a90e031b3_26
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l11583_87de44ba30_33
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_47 = local_t2p_l11581_c486da6ac1_17.get()
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell("ownerId_33626")
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_48, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _roots.keep(_Vector([value_51], 1))
                                    local_t2p_l11585_aa484b328b_52 = _roots.bind(_Cell(value_52))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_54 = _roots.keep(local_t2p_l11585_aa484b328b_52)
                                value_55 = value_54
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_42, value_44, value_46, value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = value_57
                        local_t2p_l11586_42af35d011_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l11586_42af35d011_58)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = local_t2p_l11586_42af35d011_58
                    value_61 = value_60.tag
                    value_62 = value_61 == 0
                    value_63 = value_62
                    if not value_62:
                        value_64 = local_t2p_l11586_42af35d011_58
                        value_65 = value_64.tag
                        value_66 = value_65 == 1
                        value_63 = value_66
                    if value_63:
                        value_68 = 0.0
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_68,))
                        _stmt_stack[-1].append(value_69)
                        value_67 = value_69
                    else:
                        value_70 = local_t2p_l11586_42af35d011_58
                        value_67 = value_70
                    value_71 = _roots.keep(value_67)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_72)
            except (_Return, _Thrown) as _stmt_error:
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
                value_74 = local_t2p_l11581_c486da6ac1_17.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l11564_445ba359b0_0.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l11565_c445343445_1.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l11566_ab9a7a40c8_2.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l11567_a51205b125_3.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l11568_f78f335896_4.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l11569_3be9150967_5.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l11570_5a49186423_6.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l11571_97a81e5489_7.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l11572_3c3af9d15e_8.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l11573_5bb89cc175_9.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = local_t2p_l11574_9c10af1a2d_10.get()
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = local_t2p_l11575_ee0bb6a581_11.get()
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = local_t2p_l11576_9feb9a943a_12.get()
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = local_t2p_l11577_2bedff8602_13.get()
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = local_t2p_l11578_4a6c659575_14.get()
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = local_t2p_l11579_cb44047d7e_15.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = local_t2p_l11580_8ffaedf1d2_16.get()
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                def value_110(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_33614_33_05c7c21014(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_111 = capture0.get()
                        value_112 = _Cell(value_111)
                        value_113 = capture1.get()
                        value_114 = _Cell(value_113)
                        value_115 = capture2.get()
                        value_116 = _Cell(value_115)
                        value_117 = capture3.get()
                        value_118 = _Cell(value_117)
                        value_119 = capture4.get()
                        value_120 = _Cell(value_119)
                        value_121 = capture5.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture6.get()
                        value_124 = _Cell(value_123)
                        value_125 = capture7.get()
                        value_126 = _Cell(value_125)
                        value_127 = capture8.get()
                        value_128 = _Cell(value_127)
                        value_129 = capture9.get()
                        value_130 = _Cell(value_129)
                        value_131 = capture10.get()
                        value_132 = _Cell(value_131)
                        value_133 = capture11.get()
                        value_134 = _Cell(value_133)
                        value_135 = capture12.get()
                        value_136 = _Cell(value_135)
                        value_137 = capture13.get()
                        value_138 = _Cell(value_137)
                        value_139 = capture14.get()
                        value_140 = _Cell(value_139)
                        value_141 = capture15.get()
                        value_142 = _Cell(value_141)
                        value_143 = capture16.get()
                        value_144 = _Cell(value_143)
                        return value_110(value_112, value_114, value_116, value_118, value_120, value_122, value_124, value_126, value_128, value_130, value_132, value_134, value_136, value_138, value_140, value_142, value_144)
                    return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_33614_33_05c7c21014, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_33614_33_05c7c21014), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_145 = _roots.keep(value_110(value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109))
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_75, value_146)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_057a9d8c47 = False
def fn_boot_1_script_src_mjs_t2p_async_33614_33_057a9d8c47(state, local_t2p_l11772_6296b0c41d_0, local_t2p_l11773_2f753c13c7_1, local_t2p_l11774_851101518c_2, local_t2p_l11775_39465fdbef_3, local_t2p_l11776_c02fdaac9d_4, local_t2p_l11777_f01623f02c_5, local_t2p_l11778_96f2d9a28e_6, local_t2p_l11779_4b5f01160e_7, local_t2p_l11780_ac9d2ca167_8, local_t2p_l11781_5b8894d9c3_9, local_t2p_l11782_397410beda_10, local_t2p_l11783_322d4d56c2_11, local_t2p_l11784_6ae9d8ab0d_12, local_t2p_l11785_7e6f81bfa4_13, local_t2p_l11786_640d954d9c_14, local_t2p_l11787_c7c7157d43_15, local_t2p_l11788_25b8a3800d_16, local_t2p_l11789_ea81691d0d_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33614_33_057a9d8c47"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_057a9d8c47, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_057a9d8c47:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_33614_33_057a9d8c47 = True
    with state._heap.frame(state, (local_t2p_l11772_6296b0c41d_0, local_t2p_l11773_2f753c13c7_1, local_t2p_l11774_851101518c_2, local_t2p_l11775_39465fdbef_3, local_t2p_l11776_c02fdaac9d_4, local_t2p_l11777_f01623f02c_5, local_t2p_l11778_96f2d9a28e_6, local_t2p_l11779_4b5f01160e_7, local_t2p_l11780_ac9d2ca167_8, local_t2p_l11781_5b8894d9c3_9, local_t2p_l11782_397410beda_10, local_t2p_l11783_322d4d56c2_11, local_t2p_l11784_6ae9d8ab0d_12, local_t2p_l11785_7e6f81bfa4_13, local_t2p_l11786_640d954d9c_14, local_t2p_l11787_c7c7157d43_15, local_t2p_l11788_25b8a3800d_16, local_t2p_l11789_ea81691d0d_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11789_ea81691d0d_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l11789_ea81691d0d_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("@t2:async:33643:33650:parameterInput")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l11789_ea81691d0d_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l11772_6296b0c41d_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l11773_2f753c13c7_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l11774_851101518c_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l11775_39465fdbef_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l11776_c02fdaac9d_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l11777_f01623f02c_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l11778_96f2d9a28e_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l11779_4b5f01160e_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l11780_ac9d2ca167_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l11781_5b8894d9c3_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l11782_397410beda_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l11783_322d4d56c2_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l11784_6ae9d8ab0d_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l11785_7e6f81bfa4_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l11786_640d954d9c_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l11787_c7c7157d43_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l11788_25b8a3800d_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_33614_33_85f5c47cde(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_33614_33_85f5c47cde, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_33614_33_85f5c47cde), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_72afb7ae36 = False
def fn_boot_1_script_src_mjs_t2p_async_34191_34_72afb7ae36(state, local_t2p_l12477_9950dce504_0, local_t2p_l12478_3486cb8855_1, local_t2p_l12479_f987475315_2, local_t2p_l12480_65c999c5cb_3, local_t2p_l12481_5be2b5cd4b_4, local_t2p_l12482_43fa36cd2d_5, local_t2p_l12483_0cde7017a9_6, local_t2p_l12484_13bd0e4d73_7, local_t2p_l12485_d4ffda01fd_8, local_t2p_l12486_ec48f3cfe9_9, local_t2p_l12487_b4c9b47c5f_10, local_t2p_l12488_f2906bbefd_11, local_t2p_l12489_e9917f9123_12, local_t2p_l12490_83460de367_13, local_t2p_l12491_ef33bcbf7f_14, local_t2p_l12492_a72bbdfc6d_15, local_t2p_l12493_cf0a22261b_16, local_t2p_l12494_89f90c3a09_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34191_34_72afb7ae36"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_72afb7ae36, unit_232313f05355, unit_2a1fc5025fbf, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_72afb7ae36:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_72afb7ae36 = True
    with state._heap.frame(state, (local_t2p_l12477_9950dce504_0, local_t2p_l12478_3486cb8855_1, local_t2p_l12479_f987475315_2, local_t2p_l12480_65c999c5cb_3, local_t2p_l12481_5be2b5cd4b_4, local_t2p_l12482_43fa36cd2d_5, local_t2p_l12483_0cde7017a9_6, local_t2p_l12484_13bd0e4d73_7, local_t2p_l12485_d4ffda01fd_8, local_t2p_l12486_ec48f3cfe9_9, local_t2p_l12487_b4c9b47c5f_10, local_t2p_l12488_f2906bbefd_11, local_t2p_l12489_e9917f9123_12, local_t2p_l12490_83460de367_13, local_t2p_l12491_ef33bcbf7f_14, local_t2p_l12492_a72bbdfc6d_15, local_t2p_l12493_cf0a22261b_16, local_t2p_l12494_89f90c3a09_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12494_89f90c3a09_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l12494_89f90c3a09_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("row_34396")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                with _roots.heap.scope_context:
                    try:
                        value_26 = 0.0
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_26,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_28)
                    value_29 = value_28
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_25, value_30)
                value_32 = value_31
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l12494_89f90c3a09_17.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l12477_9950dce504_0.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l12478_3486cb8855_1.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l12479_f987475315_2.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l12480_65c999c5cb_3.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l12481_5be2b5cd4b_4.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l12482_43fa36cd2d_5.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l12483_0cde7017a9_6.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l12484_13bd0e4d73_7.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l12485_d4ffda01fd_8.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l12486_ec48f3cfe9_9.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l12487_b4c9b47c5f_10.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l12488_f2906bbefd_11.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l12489_e9917f9123_12.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l12490_83460de367_13.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l12491_ef33bcbf7f_14.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l12492_a72bbdfc6d_15.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l12493_cf0a22261b_16.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                def value_72(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_34191_34_1f7d777fc5(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_73 = capture0.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture1.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture2.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture3.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture4.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture5.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture6.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture7.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture8.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture9.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture10.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture11.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture12.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture13.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture14.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture15.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture16.get()
                        value_106 = _Cell(value_105)
                        return value_72(value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_34191_34_1f7d777fc5, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_34191_34_1f7d777fc5), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_107 = _roots.keep(value_72(value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71))
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_37, value_108)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_d59a3974d2 = False
def fn_boot_1_script_src_mjs_t2p_async_34191_34_d59a3974d2(state, local_t2p_l12611_e11ceb6072_0, local_t2p_l12612_3b49f19bca_1, local_t2p_l12613_bd4d681719_2, local_t2p_l12614_40d2818a5a_3, local_t2p_l12615_1050faa95e_4, local_t2p_l12616_97b12b9314_5, local_t2p_l12617_c5bf6393c0_6, local_t2p_l12618_9dcb4c79d9_7, local_t2p_l12619_b9523fa5be_8, local_t2p_l12620_1d181484fa_9, local_t2p_l12621_acb6c3a3da_10, local_t2p_l12622_c504bef2ed_11, local_t2p_l12623_50a480dc2a_12, local_t2p_l12624_dcc76e56f7_13, local_t2p_l12625_0d5ea45e4b_14, local_t2p_l12626_9f8c1bdcc1_15, local_t2p_l12627_017cd2ce0d_16, local_t2p_l12628_8c25d08ed5_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34191_34_d59a3974d2"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_d59a3974d2, unit_35b2ee1751ba, unit_72981a21d3ff, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_d59a3974d2:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_d59a3974d2 = True
    with state._heap.frame(state, (local_t2p_l12611_e11ceb6072_0, local_t2p_l12612_3b49f19bca_1, local_t2p_l12613_bd4d681719_2, local_t2p_l12614_40d2818a5a_3, local_t2p_l12615_1050faa95e_4, local_t2p_l12616_97b12b9314_5, local_t2p_l12617_c5bf6393c0_6, local_t2p_l12618_9dcb4c79d9_7, local_t2p_l12619_b9523fa5be_8, local_t2p_l12620_1d181484fa_9, local_t2p_l12621_acb6c3a3da_10, local_t2p_l12622_c504bef2ed_11, local_t2p_l12623_50a480dc2a_12, local_t2p_l12624_dcc76e56f7_13, local_t2p_l12625_0d5ea45e4b_14, local_t2p_l12626_9f8c1bdcc1_15, local_t2p_l12627_017cd2ce0d_16, local_t2p_l12628_8c25d08ed5_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12628_8c25d08ed5_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l12628_8c25d08ed5_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l12611_e11ceb6072_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l12612_3b49f19bca_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l12613_bd4d681719_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l12614_40d2818a5a_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l12615_1050faa95e_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l12616_97b12b9314_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l12617_c5bf6393c0_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l12618_9dcb4c79d9_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l12619_b9523fa5be_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l12620_1d181484fa_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l12621_acb6c3a3da_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l12622_c504bef2ed_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l12623_50a480dc2a_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l12624_dcc76e56f7_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l12625_0d5ea45e4b_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l12626_9f8c1bdcc1_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l12627_017cd2ce0d_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_34191_34_35b74c2d3c(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_61 = capture0.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture3.get()
                                value_68 = _Cell(value_67)
                                value_69 = capture4.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture5.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture6.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture7.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture8.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture9.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture10.get()
                                value_82 = _Cell(value_81)
                                value_83 = capture11.get()
                                value_84 = _Cell(value_83)
                                value_85 = capture12.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture13.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture14.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture15.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture16.get()
                                value_94 = _Cell(value_93)
                                return value_60(value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94)
                            return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_34191_34_35b74c2d3c, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_34191_34_35b74c2d3c), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_95 = _roots.keep(value_60(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59))
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_96)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_98 = local_t2p_l12628_8c25d08ed5_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l12611_e11ceb6072_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l12612_3b49f19bca_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l12613_bd4d681719_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l12614_40d2818a5a_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l12615_1050faa95e_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l12616_97b12b9314_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l12617_c5bf6393c0_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l12618_9dcb4c79d9_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l12619_b9523fa5be_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l12620_1d181484fa_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l12621_acb6c3a3da_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l12622_c504bef2ed_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l12623_50a480dc2a_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l12624_dcc76e56f7_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l12625_0d5ea45e4b_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l12626_9f8c1bdcc1_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l12627_017cd2ce0d_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_34191_34_6a98bcb755(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_135 = capture0.get()
                                value_136 = _Cell(value_135)
                                value_137 = capture1.get()
                                value_138 = _Cell(value_137)
                                value_139 = capture2.get()
                                value_140 = _Cell(value_139)
                                value_141 = capture3.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture4.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture5.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture6.get()
                                value_148 = _Cell(value_147)
                                value_149 = capture7.get()
                                value_150 = _Cell(value_149)
                                value_151 = capture8.get()
                                value_152 = _Cell(value_151)
                                value_153 = capture9.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture10.get()
                                value_156 = _Cell(value_155)
                                value_157 = capture11.get()
                                value_158 = _Cell(value_157)
                                value_159 = capture12.get()
                                value_160 = _Cell(value_159)
                                value_161 = capture13.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture14.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture15.get()
                                value_166 = _Cell(value_165)
                                value_167 = capture16.get()
                                value_168 = _Cell(value_167)
                                return value_134(value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166, value_168)
                            return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_34191_34_6a98bcb755, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_34191_34_6a98bcb755), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_169 = _roots.keep(value_134(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133))
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_99, value_170)
                    except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_8bb13d75a7 = False
def fn_boot_1_script_src_mjs_t2p_async_34191_34_8bb13d75a7(state, local_t2p_l12629_6932682602_0, local_t2p_l12630_5c8f7e8917_1, local_t2p_l12631_aaf3c5bacb_2, local_t2p_l12632_963edfaa54_3, local_t2p_l12633_c5ead78dee_4, local_t2p_l12634_7548f8fdfa_5, local_t2p_l12635_8c11f0c886_6, local_t2p_l12636_ad89f201fa_7, local_t2p_l12637_8b733d8b46_8, local_t2p_l12638_ddc2d2255b_9, local_t2p_l12639_9659a19380_10, local_t2p_l12640_0f98d3f9e6_11, local_t2p_l12641_f1b8fbd683_12, local_t2p_l12642_5d2c407e71_13, local_t2p_l12643_8df44c30e8_14, local_t2p_l12644_59f99d8966_15, local_t2p_l12645_56c0eb60d9_16, local_t2p_l12646_6a3d18e665_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34191_34_8bb13d75a7"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_8bb13d75a7, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_8bb13d75a7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_8bb13d75a7 = True
    with state._heap.frame(state, (local_t2p_l12629_6932682602_0, local_t2p_l12630_5c8f7e8917_1, local_t2p_l12631_aaf3c5bacb_2, local_t2p_l12632_963edfaa54_3, local_t2p_l12633_c5ead78dee_4, local_t2p_l12634_7548f8fdfa_5, local_t2p_l12635_8c11f0c886_6, local_t2p_l12636_ad89f201fa_7, local_t2p_l12637_8b733d8b46_8, local_t2p_l12638_ddc2d2255b_9, local_t2p_l12639_9659a19380_10, local_t2p_l12640_0f98d3f9e6_11, local_t2p_l12641_f1b8fbd683_12, local_t2p_l12642_5d2c407e71_13, local_t2p_l12643_8df44c30e8_14, local_t2p_l12644_59f99d8966_15, local_t2p_l12645_56c0eb60d9_16, local_t2p_l12646_6a3d18e665_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12646_6a3d18e665_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l12646_6a3d18e665_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("loadCache")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l12647_1580ef30bd_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l12647_1580ef30bd_26)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_28 = local_t2p_l12647_1580ef30bd_26
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = "has"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l12648_698475b37d_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l12648_698475b37d_33)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_35 = local_t2p_l12647_1580ef30bd_26
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l12648_698475b37d_33
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l12649_73481683f9_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l12649_73481683f9_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = local_t2p_l12649_73481683f9_39
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l12647_1580ef30bd_26
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l12648_698475b37d_33
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l12646_6a3d18e665_17.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("id_34300")
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_48, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _roots.keep(_Vector([value_51], 1))
                            local_t2p_l12650_8c887f364a_52 = _roots.bind(_Cell(value_52))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_54 = _roots.keep(local_t2p_l12650_8c887f364a_52)
                        value_55 = value_54
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_42, value_44, value_46, value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_59)
            except (_Return, _Thrown) as _stmt_error:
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
                value_61 = local_t2p_l12646_6a3d18e665_17.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l12629_6932682602_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l12630_5c8f7e8917_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l12631_aaf3c5bacb_2.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l12632_963edfaa54_3.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l12633_c5ead78dee_4.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l12634_7548f8fdfa_5.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l12635_8c11f0c886_6.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l12636_ad89f201fa_7.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l12637_8b733d8b46_8.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l12638_ddc2d2255b_9.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l12639_9659a19380_10.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l12640_0f98d3f9e6_11.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l12641_f1b8fbd683_12.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l12642_5d2c407e71_13.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l12643_8df44c30e8_14.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l12644_59f99d8966_15.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l12645_56c0eb60d9_16.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                def value_97(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return fn_boot_1_script_src_mjs_t2p_async_34191_34_d59a3974d2(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_98 = capture0.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture1.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture2.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture3.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture4.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture5.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture6.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture7.get()
                        value_113 = _Cell(value_112)
                        value_114 = capture8.get()
                        value_115 = _Cell(value_114)
                        value_116 = capture9.get()
                        value_117 = _Cell(value_116)
                        value_118 = capture10.get()
                        value_119 = _Cell(value_118)
                        value_120 = capture11.get()
                        value_121 = _Cell(value_120)
                        value_122 = capture12.get()
                        value_123 = _Cell(value_122)
                        value_124 = capture13.get()
                        value_125 = _Cell(value_124)
                        value_126 = capture14.get()
                        value_127 = _Cell(value_126)
                        value_128 = capture15.get()
                        value_129 = _Cell(value_128)
                        value_130 = capture16.get()
                        value_131 = _Cell(value_130)
                        return value_97(value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131)
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_34191_34_d59a3974d2, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_34191_34_d59a3974d2), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_132 = _roots.keep(value_97(value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96))
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_62, value_133)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_7ccfad5ab2 = False
def fn_boot_1_script_src_mjs_t2p_async_34191_34_7ccfad5ab2(state, local_t2p_l12858_6c7823a55a_0, local_t2p_l12859_e7b0d23792_1, local_t2p_l12860_4df2a6410e_2, local_t2p_l12861_108ed474d3_3, local_t2p_l12862_2fc844bafe_4, local_t2p_l12863_8705bd5768_5, local_t2p_l12864_8827edf416_6, local_t2p_l12865_203241dce1_7, local_t2p_l12866_b38f61c307_8, local_t2p_l12867_aec6ed200f_9, local_t2p_l12868_ba9ae2bf8b_10, local_t2p_l12869_411e74d849_11, local_t2p_l12870_31bb6b5dab_12, local_t2p_l12871_6627a23202_13, local_t2p_l12872_e5a7a4ead7_14, local_t2p_l12873_33648eb7ee_15, local_t2p_l12874_3ec55c68ba_16, local_t2p_l12875_642b9fc840_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34191_34_7ccfad5ab2"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_7ccfad5ab2, unit_72981a21d3ff, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_7ccfad5ab2:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_34191_34_7ccfad5ab2 = True
    with state._heap.frame(state, (local_t2p_l12858_6c7823a55a_0, local_t2p_l12859_e7b0d23792_1, local_t2p_l12860_4df2a6410e_2, local_t2p_l12861_108ed474d3_3, local_t2p_l12862_2fc844bafe_4, local_t2p_l12863_8705bd5768_5, local_t2p_l12864_8827edf416_6, local_t2p_l12865_203241dce1_7, local_t2p_l12866_b38f61c307_8, local_t2p_l12867_aec6ed200f_9, local_t2p_l12868_ba9ae2bf8b_10, local_t2p_l12869_411e74d849_11, local_t2p_l12870_31bb6b5dab_12, local_t2p_l12871_6627a23202_13, local_t2p_l12872_e5a7a4ead7_14, local_t2p_l12873_33648eb7ee_15, local_t2p_l12874_3ec55c68ba_16, local_t2p_l12875_642b9fc840_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12875_642b9fc840_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("fileName_34211")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l12875_642b9fc840_17.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_20, value_21, value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l12875_642b9fc840_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l12858_6c7823a55a_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l12859_e7b0d23792_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l12860_4df2a6410e_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l12861_108ed474d3_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l12862_2fc844bafe_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l12863_8705bd5768_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l12864_8827edf416_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l12865_203241dce1_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l12866_b38f61c307_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l12867_aec6ed200f_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l12868_ba9ae2bf8b_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l12869_411e74d849_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l12870_31bb6b5dab_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l12871_6627a23202_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l12872_e5a7a4ead7_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l12873_33648eb7ee_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l12874_3ec55c68ba_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_34191_34_9f9f680ce4(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture1.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture4.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture5.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture6.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture7.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture8.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture9.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture10.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture11.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture12.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture13.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture14.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture15.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture16.get()
                        value_97 = _Cell(value_96)
                        return value_63(value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97)
                    return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_34191_34_9f9f680ce4, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_async_34191_34_9f9f680ce4), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_98 = _roots.keep(value_63(value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62))
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_28, value_99)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_method_3_15454dd756 = False
def fn_boot_1_script_src_mjs_t2p_async_method_3_15454dd756(state, local_t2p_l13195_1bc94c67c7_0, local_t2p_l13196_322214c78c_1, local_t2p_l13197_a5e78cb24d_2, local_t2p_l13198_c22c54ae0a_3, local_t2p_l13199_46b7b6f078_4, local_t2p_l13200_889ae040d6_5, local_t2p_l13201_3db1cdf6f3_6, local_t2p_l13202_6368d49fc1_7, local_t2p_l13203_78cea51cf0_8, local_t2p_l13204_029f4a2c86_9, local_t2p_l13205_014eea88fb_10, local_t2p_l13206_b5ac584154_11, local_t2p_l13207_03d2a602da_12, local_t2p_l13208_39b26aacac_13, local_t2p_l13209_ab9fc41d38_14, local_t2p_l13210_ef0f9427e2_15, local_t2p_l13211_3a449d0e39_16, local_t2p_l13212_be156618cd_17, local_t2p_l13213_3993b25fd1_18):
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_method_3_15454dd756"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_method_3_15454dd756, unit_4546ae49b926, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_method_3_15454dd756:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_async_method_3_15454dd756 = True
    with state._heap.frame(state, (local_t2p_l13195_1bc94c67c7_0, local_t2p_l13196_322214c78c_1, local_t2p_l13197_a5e78cb24d_2, local_t2p_l13198_c22c54ae0a_3, local_t2p_l13199_46b7b6f078_4, local_t2p_l13200_889ae040d6_5, local_t2p_l13201_3db1cdf6f3_6, local_t2p_l13202_6368d49fc1_7, local_t2p_l13203_78cea51cf0_8, local_t2p_l13204_029f4a2c86_9, local_t2p_l13205_014eea88fb_10, local_t2p_l13206_b5ac584154_11, local_t2p_l13207_03d2a602da_12, local_t2p_l13208_39b26aacac_13, local_t2p_l13209_ab9fc41d38_14, local_t2p_l13210_ef0f9427e2_15, local_t2p_l13211_3a449d0e39_16, local_t2p_l13212_be156618cd_17, local_t2p_l13213_3993b25fd1_18,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l13212_be156618cd_17.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l13213_3993b25fd1_18.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l13214_057c66d52a_24 = value_24
                _roots.scopes[-1].append(local_t2p_l13214_057c66d52a_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l13214_057c66d52a_24
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("@t2:async:35306:35313:parameterInput")
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l13213_3993b25fd1_18.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(0.0)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_29, value_30, value_35)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_37 = local_t2p_l13214_057c66d52a_24
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("@t2:async:35314:35323:parameterInput")
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l13213_3993b25fd1_18.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(1.0)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_41, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_38, value_39, value_44)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_46 = local_t2p_l13214_057c66d52a_24
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell("@t2:async:35324:35334:parameterInput")
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l13213_3993b25fd1_18.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(2.0)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_50, value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_47, value_48, value_53)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_55 = local_t2p_l13214_057c66d52a_24
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell("ownerId_35306")
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell("ownerId")
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(True)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_56, value_57, value_58, value_59)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_61 = local_t2p_l13214_057c66d52a_24
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell("fileNames_35314")
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell("fileNames")
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(True)
                            _stmt_stack[-1].append(value_65)
                            value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_62, value_63, value_64, value_65)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_67 = local_t2p_l13214_057c66d52a_24
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell("generation_35324")
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell("generation")
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(True)
                            _stmt_stack[-1].append(value_71)
                            value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_68, value_69, value_70, value_71)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_73 = local_t2p_l13214_057c66d52a_24
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = local_t2p_l13195_1bc94c67c7_0.get()
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = local_t2p_l13196_322214c78c_1.get()
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = local_t2p_l13197_a5e78cb24d_2.get()
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = local_t2p_l13198_c22c54ae0a_3.get()
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = local_t2p_l13199_46b7b6f078_4.get()
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l13200_889ae040d6_5.get()
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l13201_3db1cdf6f3_6.get()
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l13202_6368d49fc1_7.get()
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l13203_78cea51cf0_8.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = local_t2p_l13204_029f4a2c86_9.get()
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l13205_014eea88fb_10.get()
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = local_t2p_l13206_b5ac584154_11.get()
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = local_t2p_l13207_03d2a602da_12.get()
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = local_t2p_l13208_39b26aacac_13.get()
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l13209_ab9fc41d38_14.get()
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l13210_ef0f9427e2_15.get()
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l13211_3a449d0e39_16.get()
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            def value_109(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                                def invoke(argument17):
                                    return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_35293_35_3f2b41c25a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                                def clone():
                                    value_110 = capture0.get()
                                    value_111 = _Cell(value_110)
                                    value_112 = capture1.get()
                                    value_113 = _Cell(value_112)
                                    value_114 = capture2.get()
                                    value_115 = _Cell(value_114)
                                    value_116 = capture3.get()
                                    value_117 = _Cell(value_116)
                                    value_118 = capture4.get()
                                    value_119 = _Cell(value_118)
                                    value_120 = capture5.get()
                                    value_121 = _Cell(value_120)
                                    value_122 = capture6.get()
                                    value_123 = _Cell(value_122)
                                    value_124 = capture7.get()
                                    value_125 = _Cell(value_124)
                                    value_126 = capture8.get()
                                    value_127 = _Cell(value_126)
                                    value_128 = capture9.get()
                                    value_129 = _Cell(value_128)
                                    value_130 = capture10.get()
                                    value_131 = _Cell(value_130)
                                    value_132 = capture11.get()
                                    value_133 = _Cell(value_132)
                                    value_134 = capture12.get()
                                    value_135 = _Cell(value_134)
                                    value_136 = capture13.get()
                                    value_137 = _Cell(value_136)
                                    value_138 = capture14.get()
                                    value_139 = _Cell(value_138)
                                    value_140 = capture15.get()
                                    value_141 = _Cell(value_140)
                                    value_142 = capture16.get()
                                    value_143 = _Cell(value_142)
                                    return value_109(value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133, value_135, value_137, value_139, value_141, value_143)
                                return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_35293_35_3f2b41c25a, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_35293_35_3f2b41c25a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                            value_144 = _roots.keep(value_109(value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108))
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_74, value_145)
                            _stmt_stack[-1].append(value_146)
                            raise _Return(value_146)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_27:
                        if value_27.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l13215_4e772cd69e_146 = _roots.bind(_Cell(value_27.value))
                                _stmt_stack.append([])
                                try:
                                    value_148 = local_t2p_l13214_057c66d52a_24
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = local_t2p_l13215_4e772cd69e_146.get()
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell(value_150)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_149, value_151)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_153 = local_t2p_l13214_057c66d52a_24
                                    value_154 = _Cell(value_153)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_154)
                                    _stmt_stack[-1].append(value_155)
                                    raise _Return(value_155)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_27:
                    value_26 = value_27
                if not isinstance(value_26, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_26):
                            pass
                    except BaseException as value_27:
                        value_26 = value_27
                if value_26 is not None:
                    raise value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35905_35_9a7834f36d = False
def fn_boot_1_script_src_mjs_t2p_async_35905_35_9a7834f36d(state, local_t2p_l13278_8cb8058278_0, local_t2p_l13279_90e15bca9f_1, local_t2p_l13280_6115cbf18f_2, local_t2p_l13281_20e6e5217c_3, local_t2p_l13282_5cfb8a55eb_4, local_t2p_l13283_89eeca1633_5, local_t2p_l13284_ceee2d94cb_6, local_t2p_l13285_c06cb13176_7, local_t2p_l13286_5a80be00b8_8, local_t2p_l13287_4fd872eac3_9, local_t2p_l13288_5d2ad5930e_10, local_t2p_l13289_eaeff9362e_11, local_t2p_l13290_12f28337ff_12, local_t2p_l13291_1314cdbfc1_13, local_t2p_l13292_1f4bd0dd2d_14, local_t2p_l13293_4274a21608_15, local_t2p_l13294_c879a35ca7_16, local_t2p_l13295_6f9ef50908_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35905_35_9a7834f36d"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35905_35_9a7834f36d, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35905_35_9a7834f36d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_35905_35_9a7834f36d = True
    with state._heap.frame(state, (local_t2p_l13278_8cb8058278_0, local_t2p_l13279_90e15bca9f_1, local_t2p_l13280_6115cbf18f_2, local_t2p_l13281_20e6e5217c_3, local_t2p_l13282_5cfb8a55eb_4, local_t2p_l13283_89eeca1633_5, local_t2p_l13284_ceee2d94cb_6, local_t2p_l13285_c06cb13176_7, local_t2p_l13286_5a80be00b8_8, local_t2p_l13287_4fd872eac3_9, local_t2p_l13288_5d2ad5930e_10, local_t2p_l13289_eaeff9362e_11, local_t2p_l13290_12f28337ff_12, local_t2p_l13291_1314cdbfc1_13, local_t2p_l13292_1f4bd0dd2d_14, local_t2p_l13293_4274a21608_15, local_t2p_l13294_c879a35ca7_16, local_t2p_l13295_6f9ef50908_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13295_6f9ef50908_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_20, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36393_36_7f878adef2 = False
def fn_boot_1_script_src_mjs_t2p_async_36393_36_7f878adef2(state, local_t2p_l13314_8ab38657b2_0, local_t2p_l13315_209902cabe_1, local_t2p_l13316_1665ecdd56_2, local_t2p_l13317_c456476752_3, local_t2p_l13318_59abbbcfa6_4) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36393_36_7f878adef2"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36393_36_7f878adef2, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36393_36_7f878adef2:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_36393_36_7f878adef2 = True
    with state._heap.frame(state, (local_t2p_l13314_8ab38657b2_0, local_t2p_l13315_209902cabe_1, local_t2p_l13316_1665ecdd56_2, local_t2p_l13317_c456476752_3, local_t2p_l13318_59abbbcfa6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l13318_59abbbcfa6_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_7, value_9)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35905_36_9f41f30d5a = False
def fn_boot_1_script_src_mjs_t2p_async_35905_36_9f41f30d5a(state, local_t2p_l13616_0861c6a78e_0, local_t2p_l13617_cfa38f4705_1, local_t2p_l13618_dc9539c645_2, local_t2p_l13619_6a9c6b95c0_3, local_t2p_l13620_5d73d1ef63_4, local_t2p_l13621_b132aac157_5, local_t2p_l13622_f15d68e802_6, local_t2p_l13623_c476be0d7d_7, local_t2p_l13624_2628f322f0_8, local_t2p_l13625_c042be9faf_9, local_t2p_l13626_f73915ec9e_10, local_t2p_l13627_d1b3894a43_11, local_t2p_l13628_18042074cd_12, local_t2p_l13629_0e893565b7_13, local_t2p_l13630_8c48b85cbc_14, local_t2p_l13631_ba1c38e715_15, local_t2p_l13632_40638fb60a_16, local_t2p_l13633_e77f762f5d_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35905_36_9f41f30d5a"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35905_36_9f41f30d5a, unit_37e901b13eb8, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35905_36_9f41f30d5a:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_boot_1_script_src_mjs_t2p_async_35905_36_9f41f30d5a = True
    with state._heap.frame(state, (local_t2p_l13616_0861c6a78e_0, local_t2p_l13617_cfa38f4705_1, local_t2p_l13618_dc9539c645_2, local_t2p_l13619_6a9c6b95c0_3, local_t2p_l13620_5d73d1ef63_4, local_t2p_l13621_b132aac157_5, local_t2p_l13622_f15d68e802_6, local_t2p_l13623_c476be0d7d_7, local_t2p_l13624_2628f322f0_8, local_t2p_l13625_c042be9faf_9, local_t2p_l13626_f73915ec9e_10, local_t2p_l13627_d1b3894a43_11, local_t2p_l13628_18042074cd_12, local_t2p_l13629_0e893565b7_13, local_t2p_l13630_8c48b85cbc_14, local_t2p_l13631_ba1c38e715_15, local_t2p_l13632_40638fb60a_16, local_t2p_l13633_e77f762f5d_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13633_e77f762f5d_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l13633_e77f762f5d_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("existing_35970")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("exports")
                _stmt_stack[-1].append(value_26)
                value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_28)
            except (_Return, _Thrown) as _stmt_error:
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
                value_30 = local_t2p_l13633_e77f762f5d_17.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l13616_0861c6a78e_0.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l13617_cfa38f4705_1.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l13618_dc9539c645_2.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l13619_6a9c6b95c0_3.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l13620_5d73d1ef63_4.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l13621_b132aac157_5.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l13622_f15d68e802_6.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l13623_c476be0d7d_7.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l13624_2628f322f0_8.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l13625_c042be9faf_9.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l13626_f73915ec9e_10.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l13627_d1b3894a43_11.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l13628_18042074cd_12.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l13629_0e893565b7_13.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l13630_8c48b85cbc_14.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l13631_ba1c38e715_15.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l13632_40638fb60a_16.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                def value_66(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_35905_36_1f9c08de0b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_67 = capture0.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture1.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture2.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture3.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture4.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture5.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture6.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture7.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture8.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture9.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture10.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture11.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture12.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture13.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture14.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture15.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture16.get()
                        value_100 = _Cell(value_99)
                        return value_66(value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_35905_36_1f9c08de0b, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_35905_36_1f9c08de0b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_101 = _roots.keep(value_66(value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65))
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_31, value_102)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_3f000cda46 = False
def fn_boot_1_script_src_mjs_t2p_async_36478_36_3f000cda46(state, local_t2p_l13991_a5b4454602_0, local_t2p_l13992_9aa9b20f8c_1, local_t2p_l13993_71ee3c6e6b_2, local_t2p_l13994_b16a4c2d43_3, local_t2p_l13995_baee01c9eb_4, local_t2p_l13996_09a77ca6d0_5, local_t2p_l13997_71e6ed7c4f_6, local_t2p_l13998_e1b1464997_7, local_t2p_l13999_3690ccfc4b_8, local_t2p_l14000_f45c552edd_9, local_t2p_l14001_e6473092e0_10, local_t2p_l14002_55bdbc0c4c_11, local_t2p_l14003_68aa9eaf79_12, local_t2p_l14004_bcd9483298_13, local_t2p_l14005_a0fd6d17ca_14, local_t2p_l14006_9f47459ff9_15, local_t2p_l14007_31f66e02ca_16, local_t2p_l14008_a8dac235d9_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36478_36_3f000cda46"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_3f000cda46, unit_06e791b0c2d8, unit_978244ecfe9e, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_3f000cda46:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_9 as unit_06e791b0c2d8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_3f000cda46 = True
    with state._heap.frame(state, (local_t2p_l13991_a5b4454602_0, local_t2p_l13992_9aa9b20f8c_1, local_t2p_l13993_71ee3c6e6b_2, local_t2p_l13994_b16a4c2d43_3, local_t2p_l13995_baee01c9eb_4, local_t2p_l13996_09a77ca6d0_5, local_t2p_l13997_71e6ed7c4f_6, local_t2p_l13998_e1b1464997_7, local_t2p_l13999_3690ccfc4b_8, local_t2p_l14000_f45c552edd_9, local_t2p_l14001_e6473092e0_10, local_t2p_l14002_55bdbc0c4c_11, local_t2p_l14003_68aa9eaf79_12, local_t2p_l14004_bcd9483298_13, local_t2p_l14005_a0fd6d17ca_14, local_t2p_l14006_9f47459ff9_15, local_t2p_l14007_31f66e02ca_16, local_t2p_l14008_a8dac235d9_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l14008_a8dac235d9_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l14008_a8dac235d9_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l13991_a5b4454602_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l13992_9aa9b20f8c_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l13993_71ee3c6e6b_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l13994_b16a4c2d43_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l13995_baee01c9eb_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l13996_09a77ca6d0_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l13997_71e6ed7c4f_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l13998_e1b1464997_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l13999_3690ccfc4b_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l14000_f45c552edd_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l14001_e6473092e0_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l14002_55bdbc0c4c_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l14003_68aa9eaf79_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l14004_bcd9483298_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l14005_a0fd6d17ca_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l14006_9f47459ff9_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l14007_31f66e02ca_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_36478_36_a4647ea5d8(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_61 = capture0.get()
                                value_62 = _Cell(value_61)
                                value_63 = capture1.get()
                                value_64 = _Cell(value_63)
                                value_65 = capture2.get()
                                value_66 = _Cell(value_65)
                                value_67 = capture3.get()
                                value_68 = _Cell(value_67)
                                value_69 = capture4.get()
                                value_70 = _Cell(value_69)
                                value_71 = capture5.get()
                                value_72 = _Cell(value_71)
                                value_73 = capture6.get()
                                value_74 = _Cell(value_73)
                                value_75 = capture7.get()
                                value_76 = _Cell(value_75)
                                value_77 = capture8.get()
                                value_78 = _Cell(value_77)
                                value_79 = capture9.get()
                                value_80 = _Cell(value_79)
                                value_81 = capture10.get()
                                value_82 = _Cell(value_81)
                                value_83 = capture11.get()
                                value_84 = _Cell(value_83)
                                value_85 = capture12.get()
                                value_86 = _Cell(value_85)
                                value_87 = capture13.get()
                                value_88 = _Cell(value_87)
                                value_89 = capture14.get()
                                value_90 = _Cell(value_89)
                                value_91 = capture15.get()
                                value_92 = _Cell(value_91)
                                value_93 = capture16.get()
                                value_94 = _Cell(value_93)
                                return value_60(value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94)
                            return _Function(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_36478_36_a4647ea5d8, invoke, clone, state._function_code(unit_06e791b0c2d8.fn_boot_1_script_src_mjs_t2p_async_36478_36_a4647ea5d8), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_95 = _roots.keep(value_60(value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59))
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_25, value_96)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_98 = local_t2p_l14008_a8dac235d9_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l13991_a5b4454602_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l13992_9aa9b20f8c_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l13993_71ee3c6e6b_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l13994_b16a4c2d43_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l13995_baee01c9eb_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l13996_09a77ca6d0_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l13997_71e6ed7c4f_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l13998_e1b1464997_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l13999_3690ccfc4b_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l14000_f45c552edd_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l14001_e6473092e0_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l14002_55bdbc0c4c_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l14003_68aa9eaf79_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l14004_bcd9483298_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l14005_a0fd6d17ca_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l14006_9f47459ff9_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l14007_31f66e02ca_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_36478_36_d04e49dc71(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                            def clone():
                                value_135 = capture0.get()
                                value_136 = _Cell(value_135)
                                value_137 = capture1.get()
                                value_138 = _Cell(value_137)
                                value_139 = capture2.get()
                                value_140 = _Cell(value_139)
                                value_141 = capture3.get()
                                value_142 = _Cell(value_141)
                                value_143 = capture4.get()
                                value_144 = _Cell(value_143)
                                value_145 = capture5.get()
                                value_146 = _Cell(value_145)
                                value_147 = capture6.get()
                                value_148 = _Cell(value_147)
                                value_149 = capture7.get()
                                value_150 = _Cell(value_149)
                                value_151 = capture8.get()
                                value_152 = _Cell(value_151)
                                value_153 = capture9.get()
                                value_154 = _Cell(value_153)
                                value_155 = capture10.get()
                                value_156 = _Cell(value_155)
                                value_157 = capture11.get()
                                value_158 = _Cell(value_157)
                                value_159 = capture12.get()
                                value_160 = _Cell(value_159)
                                value_161 = capture13.get()
                                value_162 = _Cell(value_161)
                                value_163 = capture14.get()
                                value_164 = _Cell(value_163)
                                value_165 = capture15.get()
                                value_166 = _Cell(value_165)
                                value_167 = capture16.get()
                                value_168 = _Cell(value_167)
                                return value_134(value_136, value_138, value_140, value_142, value_144, value_146, value_148, value_150, value_152, value_154, value_156, value_158, value_160, value_162, value_164, value_166, value_168)
                            return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_36478_36_d04e49dc71, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_36478_36_d04e49dc71), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                        value_169 = _roots.keep(value_134(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127, value_129, value_131, value_133))
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_99, value_170)
                    except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_0f33d7edad = False
def fn_boot_1_script_src_mjs_t2p_async_36478_36_0f33d7edad(state, local_t2p_l14148_c0b9f60c96_0, local_t2p_l14149_3eb706fcc4_1, local_t2p_l14150_3a20eec245_2, local_t2p_l14151_c4b4ec005b_3, local_t2p_l14152_99f3783729_4, local_t2p_l14153_4d8da36cb7_5, local_t2p_l14154_dfe6e15202_6, local_t2p_l14155_1161312b1e_7, local_t2p_l14156_25eee7d844_8, local_t2p_l14157_7ee7d08af7_9, local_t2p_l14158_132d9e831c_10, local_t2p_l14159_d05ad78c98_11, local_t2p_l14160_fba4540297_12, local_t2p_l14161_afed57dc11_13, local_t2p_l14162_710216e50e_14, local_t2p_l14163_1523f6e217_15, local_t2p_l14164_8a1271de37_16, local_t2p_l14165_1bad952889_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36478_36_0f33d7edad"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_0f33d7edad, unit_4546ae49b926, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_0f33d7edad:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_36478_36_0f33d7edad = True
    with state._heap.frame(state, (local_t2p_l14148_c0b9f60c96_0, local_t2p_l14149_3eb706fcc4_1, local_t2p_l14150_3a20eec245_2, local_t2p_l14151_c4b4ec005b_3, local_t2p_l14152_99f3783729_4, local_t2p_l14153_4d8da36cb7_5, local_t2p_l14154_dfe6e15202_6, local_t2p_l14155_1161312b1e_7, local_t2p_l14156_25eee7d844_8, local_t2p_l14157_7ee7d08af7_9, local_t2p_l14158_132d9e831c_10, local_t2p_l14159_d05ad78c98_11, local_t2p_l14160_fba4540297_12, local_t2p_l14161_afed57dc11_13, local_t2p_l14162_710216e50e_14, local_t2p_l14163_1523f6e217_15, local_t2p_l14164_8a1271de37_16, local_t2p_l14165_1bad952889_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l14165_1bad952889_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l14165_1bad952889_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l14166_3eb0924be4_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l14166_3eb0924be4_23)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_25 = local_t2p_l14166_3eb0924be4_23
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = "resolveModuleId"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l14167_e125142ae3_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l14167_e125142ae3_30)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_32 = local_t2p_l14166_3eb0924be4_23
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l14167_e125142ae3_30
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l14168_48c718c48e_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l14168_48c718c48e_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = local_t2p_l14168_48c718c48e_36
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l14166_3eb0924be4_23
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l14167_e125142ae3_30
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_44 = local_t2p_l14165_1bad952889_17.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("id_36487")
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_45, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _roots.keep(_Vector([value_48], 1))
                            local_t2p_l14169_ccf6694267_49 = _roots.bind(_Cell(value_49))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_51 = _roots.keep(local_t2p_l14169_ccf6694267_49)
                        value_52 = value_51
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = value_54
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_56)
            except (_Return, _Thrown) as _stmt_error:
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
                value_58 = local_t2p_l14165_1bad952889_17.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l14148_c0b9f60c96_0.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l14149_3eb706fcc4_1.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l14150_3a20eec245_2.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l14151_c4b4ec005b_3.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l14152_99f3783729_4.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l14153_4d8da36cb7_5.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l14154_dfe6e15202_6.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = local_t2p_l14155_1161312b1e_7.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l14156_25eee7d844_8.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l14157_7ee7d08af7_9.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = local_t2p_l14158_132d9e831c_10.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l14159_d05ad78c98_11.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = local_t2p_l14160_fba4540297_12.get()
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = local_t2p_l14161_afed57dc11_13.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l14162_710216e50e_14.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l14163_1523f6e217_15.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l14164_8a1271de37_16.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                def value_94(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_36478_36_80a40f4b6f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_95 = capture0.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture1.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture2.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture3.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture4.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture5.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture6.get()
                        value_108 = _Cell(value_107)
                        value_109 = capture7.get()
                        value_110 = _Cell(value_109)
                        value_111 = capture8.get()
                        value_112 = _Cell(value_111)
                        value_113 = capture9.get()
                        value_114 = _Cell(value_113)
                        value_115 = capture10.get()
                        value_116 = _Cell(value_115)
                        value_117 = capture11.get()
                        value_118 = _Cell(value_117)
                        value_119 = capture12.get()
                        value_120 = _Cell(value_119)
                        value_121 = capture13.get()
                        value_122 = _Cell(value_121)
                        value_123 = capture14.get()
                        value_124 = _Cell(value_123)
                        value_125 = capture15.get()
                        value_126 = _Cell(value_125)
                        value_127 = capture16.get()
                        value_128 = _Cell(value_127)
                        return value_94(value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114, value_116, value_118, value_120, value_122, value_124, value_126, value_128)
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_36478_36_80a40f4b6f, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_36478_36_80a40f4b6f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_129 = _roots.keep(value_94(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93))
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_59, value_130)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36908_37_16d1b941ab = False
def fn_boot_1_script_src_mjs_t2p_async_36908_37_16d1b941ab(state, local_t2p_l14360_10a48c6bdd_0, local_t2p_l14361_e4ae609645_1, local_t2p_l14362_a389b01627_2, local_t2p_l14363_92bfca5de5_3, local_t2p_l14364_c00f4650e4_4, local_t2p_l14365_31e217d42a_5, local_t2p_l14366_90ca78afab_6, local_t2p_l14367_ba29a01fde_7, local_t2p_l14368_967bf2f504_8, local_t2p_l14369_4ab2bafabb_9, local_t2p_l14370_c126c95f49_10, local_t2p_l14371_8996171a82_11, local_t2p_l14372_ad2d00c065_12, local_t2p_l14373_f79aef1ec4_13, local_t2p_l14374_ed4bb515a8_14, local_t2p_l14375_725c354375_15, local_t2p_l14376_49deb4746d_16, local_t2p_l14377_9bbbce8b56_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36908_37_16d1b941ab"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36908_37_16d1b941ab, unit_232313f05355, unit_35b2ee1751ba, unit_51fda80c043a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36908_37_16d1b941ab:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_36908_37_16d1b941ab = True
    with state._heap.frame(state, (local_t2p_l14360_10a48c6bdd_0, local_t2p_l14361_e4ae609645_1, local_t2p_l14362_a389b01627_2, local_t2p_l14363_92bfca5de5_3, local_t2p_l14364_c00f4650e4_4, local_t2p_l14365_31e217d42a_5, local_t2p_l14366_90ca78afab_6, local_t2p_l14367_ba29a01fde_7, local_t2p_l14368_967bf2f504_8, local_t2p_l14369_4ab2bafabb_9, local_t2p_l14370_c126c95f49_10, local_t2p_l14371_8996171a82_11, local_t2p_l14372_ad2d00c065_12, local_t2p_l14373_f79aef1ec4_13, local_t2p_l14374_ed4bb515a8_14, local_t2p_l14375_725c354375_15, local_t2p_l14376_49deb4746d_16, local_t2p_l14377_9bbbce8b56_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l14377_9bbbce8b56_17.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("importErrors")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l14378_ca8d31db3f_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l14378_ca8d31db3f_24)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_26 = local_t2p_l14378_ca8d31db3f_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = "set"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_27, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l14379_c7e2078a45_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l14379_c7e2078a45_31)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_33 = local_t2p_l14378_ca8d31db3f_24
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l14379_c7e2078a45_31
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l14380_09539a2491_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l14380_09539a2491_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = local_t2p_l14380_09539a2491_37
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l14378_ca8d31db3f_24
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l14379_c7e2078a45_31
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_45 = local_t2p_l14377_9bbbce8b56_17.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell("id_36929")
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_46, value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = local_t2p_l14377_9bbbce8b56_17.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell("error_37027")
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_51, value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell("Error")
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(True)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_55, value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_54, value_58)
                            value_60 = value_59
                            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_60,))
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_62)
                            if value_63:
                                value_65 = local_t2p_l14377_9bbbce8b56_17.get()
                                _stmt_stack[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell("error_37027")
                                _stmt_stack[-1].append(value_67)
                                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_66, value_67)
                                _stmt_stack[-1].append(value_68)
                                value_64 = value_68
                            else:
                                value_69 = _Cell("Error")
                                _stmt_stack[-1].append(value_69)
                                value_70 = _Cell(True)
                                _stmt_stack[-1].append(value_70)
                                value_71 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_69, value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_73 = local_t2p_l14369_4ab2bafabb_9.get()
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = _Cell(value_73)
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _Cell(value_77)
                                        _stmt_stack[-1].append(value_78)
                                        def value_79():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_80 = local_t2p_l14377_9bbbce8b56_17.get()
                                                    _stmt_stack[-1].append(value_80)
                                                    value_81 = _Cell(value_80)
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = _Cell("error_37027")
                                                    _stmt_stack[-1].append(value_82)
                                                    value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_81, value_82)
                                                    _stmt_stack[-1].append(value_83)
                                                    value_84 = _Cell(value_83)
                                                    _stmt_stack[-1].append(value_84)
                                                    value_85 = _roots.keep(_Vector([value_84], 1))
                                                    local_t2p_l14381_3fcb33020a_85 = _roots.bind(_Cell(value_85))
                                                value_87 = _roots.keep(local_t2p_l14381_3fcb33020a_85)
                                                value_88 = value_87
                                            return value_88
                                        value_89 = _roots.keep(value_79())
                                        value_90 = _Cell(value_89)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = _Cell("describeError")
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = _Cell(True)
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_76, value_78, value_90, value_91, value_92)
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = _Cell(value_93)
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = _roots.keep(_Vector([value_94], 1))
                                        local_t2p_l14382_0d5c550961_95 = _roots.bind(_Cell(value_95))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_97 = _roots.keep(local_t2p_l14382_0d5c550961_95)
                                    value_98 = value_97
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_72, value_99)
                                _stmt_stack[-1].append(value_100)
                                value_64 = value_100
                            value_101 = _Cell(value_64)
                            _stmt_stack[-1].append(value_101)
                            value_102 = _roots.keep(_Vector([value_49, value_101], 2))
                            local_t2p_l14383_6b39aaca36_102 = _roots.bind(_Cell(value_102))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_104 = _roots.keep(local_t2p_l14383_6b39aaca36_102)
                        value_105 = value_104
                    value_106 = _Cell(value_105)
                    _stmt_stack[-1].append(value_106)
                    value_107 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_40, value_42, value_44, value_106)
                    _stmt_stack[-1].append(value_107)
                    value_108 = value_107
            except (_Return, _Thrown) as _stmt_error:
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
                value_109 = local_t2p_l14377_9bbbce8b56_17.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = local_t2p_l14360_10a48c6bdd_0.get()
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = local_t2p_l14361_e4ae609645_1.get()
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = local_t2p_l14362_a389b01627_2.get()
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = local_t2p_l14363_92bfca5de5_3.get()
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = local_t2p_l14364_c00f4650e4_4.get()
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = local_t2p_l14365_31e217d42a_5.get()
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = local_t2p_l14366_90ca78afab_6.get()
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = local_t2p_l14367_ba29a01fde_7.get()
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = local_t2p_l14368_967bf2f504_8.get()
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = local_t2p_l14369_4ab2bafabb_9.get()
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = local_t2p_l14370_c126c95f49_10.get()
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = local_t2p_l14371_8996171a82_11.get()
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = local_t2p_l14372_ad2d00c065_12.get()
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = local_t2p_l14373_f79aef1ec4_13.get()
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = local_t2p_l14374_ed4bb515a8_14.get()
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = local_t2p_l14375_725c354375_15.get()
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell(value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = local_t2p_l14376_49deb4746d_16.get()
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                def value_145(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_36908_37_15dc167abc(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_146 = capture0.get()
                        value_147 = _Cell(value_146)
                        value_148 = capture1.get()
                        value_149 = _Cell(value_148)
                        value_150 = capture2.get()
                        value_151 = _Cell(value_150)
                        value_152 = capture3.get()
                        value_153 = _Cell(value_152)
                        value_154 = capture4.get()
                        value_155 = _Cell(value_154)
                        value_156 = capture5.get()
                        value_157 = _Cell(value_156)
                        value_158 = capture6.get()
                        value_159 = _Cell(value_158)
                        value_160 = capture7.get()
                        value_161 = _Cell(value_160)
                        value_162 = capture8.get()
                        value_163 = _Cell(value_162)
                        value_164 = capture9.get()
                        value_165 = _Cell(value_164)
                        value_166 = capture10.get()
                        value_167 = _Cell(value_166)
                        value_168 = capture11.get()
                        value_169 = _Cell(value_168)
                        value_170 = capture12.get()
                        value_171 = _Cell(value_170)
                        value_172 = capture13.get()
                        value_173 = _Cell(value_172)
                        value_174 = capture14.get()
                        value_175 = _Cell(value_174)
                        value_176 = capture15.get()
                        value_177 = _Cell(value_176)
                        value_178 = capture16.get()
                        value_179 = _Cell(value_178)
                        return value_145(value_147, value_149, value_151, value_153, value_155, value_157, value_159, value_161, value_163, value_165, value_167, value_169, value_171, value_173, value_175, value_177, value_179)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_36908_37_15dc167abc, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_36908_37_15dc167abc), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_180 = _roots.keep(value_145(value_112, value_114, value_116, value_118, value_120, value_122, value_124, value_126, value_128, value_130, value_132, value_134, value_136, value_138, value_140, value_142, value_144))
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_110, value_181)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_method_3_11e1ba5c68 = False
def fn_boot_1_script_src_mjs_t2p_async_method_3_11e1ba5c68(state, local_t2p_l14717_b7bcb63983_0, local_t2p_l14718_aa169fabac_1, local_t2p_l14719_7322c72666_2, local_t2p_l14720_7041ea5974_3, local_t2p_l14721_17a1dfbbc1_4, local_t2p_l14722_fdd265bcbe_5, local_t2p_l14723_64568e2a1a_6, local_t2p_l14724_afa0db2a25_7, local_t2p_l14725_8ff36c512f_8, local_t2p_l14726_0542a9a680_9, local_t2p_l14727_b3a530012a_10, local_t2p_l14728_f18b852670_11, local_t2p_l14729_3d625c33b7_12, local_t2p_l14730_c55b2289dc_13, local_t2p_l14731_fa9e377608_14, local_t2p_l14732_babac05c8c_15, local_t2p_l14733_e7391c8947_16, local_t2p_l14734_d538052c38_17, local_t2p_l14735_60277f9572_18):
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_method_3_11e1ba5c68"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_method_3_11e1ba5c68, unit_a28d0c353178, unit_c5fed1039dd5, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_method_3_11e1ba5c68:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_method_3_11e1ba5c68 = True
    with state._heap.frame(state, (local_t2p_l14717_b7bcb63983_0, local_t2p_l14718_aa169fabac_1, local_t2p_l14719_7322c72666_2, local_t2p_l14720_7041ea5974_3, local_t2p_l14721_17a1dfbbc1_4, local_t2p_l14722_fdd265bcbe_5, local_t2p_l14723_64568e2a1a_6, local_t2p_l14724_afa0db2a25_7, local_t2p_l14725_8ff36c512f_8, local_t2p_l14726_0542a9a680_9, local_t2p_l14727_b3a530012a_10, local_t2p_l14728_f18b852670_11, local_t2p_l14729_3d625c33b7_12, local_t2p_l14730_c55b2289dc_13, local_t2p_l14731_fa9e377608_14, local_t2p_l14732_babac05c8c_15, local_t2p_l14733_e7391c8947_16, local_t2p_l14734_d538052c38_17, local_t2p_l14735_60277f9572_18,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l14734_d538052c38_17.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l14735_60277f9572_18.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l14736_5430557295_24 = value_24
                _roots.scopes[-1].append(local_t2p_l14736_5430557295_24)
            except (_Return, _Thrown) as _stmt_error:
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
                value_26 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l14736_5430557295_24
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("@t2:async:36929:36931:parameterInput")
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l14735_60277f9572_18.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(0.0)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_32, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_29, value_30, value_35)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_37 = local_t2p_l14736_5430557295_24
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("@t2:async:36932:36941:parameterInput")
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l14735_60277f9572_18.get()
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(1.0)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_41, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_38, value_39, value_44)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_46 = local_t2p_l14736_5430557295_24
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell("id_36929")
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("id")
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(True)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_47, value_48, value_49, value_50)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_52 = local_t2p_l14736_5430557295_24
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell("operation_36932")
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell("operation")
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(True)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_53, value_54, value_55, value_56)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_58 = local_t2p_l14736_5430557295_24
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = local_t2p_l14717_b7bcb63983_0.get()
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l14718_aa169fabac_1.get()
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = local_t2p_l14719_7322c72666_2.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l14720_7041ea5974_3.get()
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l14721_17a1dfbbc1_4.get()
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = local_t2p_l14722_fdd265bcbe_5.get()
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = local_t2p_l14723_64568e2a1a_6.get()
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = local_t2p_l14724_afa0db2a25_7.get()
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = local_t2p_l14725_8ff36c512f_8.get()
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = local_t2p_l14726_0542a9a680_9.get()
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = local_t2p_l14727_b3a530012a_10.get()
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = local_t2p_l14728_f18b852670_11.get()
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = local_t2p_l14729_3d625c33b7_12.get()
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = local_t2p_l14730_c55b2289dc_13.get()
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = local_t2p_l14731_fa9e377608_14.get()
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = local_t2p_l14732_babac05c8c_15.get()
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = local_t2p_l14733_e7391c8947_16.get()
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            def value_94(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                                def invoke(argument17):
                                    return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_36908_36_e9482d9086(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                                def clone():
                                    value_95 = capture0.get()
                                    value_96 = _Cell(value_95)
                                    value_97 = capture1.get()
                                    value_98 = _Cell(value_97)
                                    value_99 = capture2.get()
                                    value_100 = _Cell(value_99)
                                    value_101 = capture3.get()
                                    value_102 = _Cell(value_101)
                                    value_103 = capture4.get()
                                    value_104 = _Cell(value_103)
                                    value_105 = capture5.get()
                                    value_106 = _Cell(value_105)
                                    value_107 = capture6.get()
                                    value_108 = _Cell(value_107)
                                    value_109 = capture7.get()
                                    value_110 = _Cell(value_109)
                                    value_111 = capture8.get()
                                    value_112 = _Cell(value_111)
                                    value_113 = capture9.get()
                                    value_114 = _Cell(value_113)
                                    value_115 = capture10.get()
                                    value_116 = _Cell(value_115)
                                    value_117 = capture11.get()
                                    value_118 = _Cell(value_117)
                                    value_119 = capture12.get()
                                    value_120 = _Cell(value_119)
                                    value_121 = capture13.get()
                                    value_122 = _Cell(value_121)
                                    value_123 = capture14.get()
                                    value_124 = _Cell(value_123)
                                    value_125 = capture15.get()
                                    value_126 = _Cell(value_125)
                                    value_127 = capture16.get()
                                    value_128 = _Cell(value_127)
                                    return value_94(value_96, value_98, value_100, value_102, value_104, value_106, value_108, value_110, value_112, value_114, value_116, value_118, value_120, value_122, value_124, value_126, value_128)
                                return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_36908_36_e9482d9086, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_36908_36_e9482d9086), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                            value_129 = _roots.keep(value_94(value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93))
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_59, value_130)
                            _stmt_stack[-1].append(value_131)
                            raise _Return(value_131)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_27:
                        if value_27.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l14737_70ca047996_131 = _roots.bind(_Cell(value_27.value))
                                _stmt_stack.append([])
                                try:
                                    value_133 = local_t2p_l14736_5430557295_24
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = local_t2p_l14737_70ca047996_131.get()
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_134, value_136)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_138 = local_t2p_l14736_5430557295_24
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_139)
                                    _stmt_stack[-1].append(value_140)
                                    raise _Return(value_140)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_27:
                    value_26 = value_27
                if not isinstance(value_26, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_26):
                            pass
                    except BaseException as value_27:
                        value_26 = value_27
                if value_26 is not None:
                    raise value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_23661____1083a2aee1 = False
def fn_boot_1_script_src_mjs_t2p_fn_23661____1083a2aee1(state, local_t2p_l15229_37b2492917_0, local_t2p_l15230_8072575d86_1, local_t2p_l15231_f522b98fd1_2, local_t2p_l15232_f6c3d64aea_3, local_t2p_l15233_019a849e63_4, local_t2p_l15234_c158ca3357_5, local_t2p_l15235_d83bef793c_6):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_23661____1083a2aee1"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_23661____1083a2aee1, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_23661____1083a2aee1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_23661____1083a2aee1 = True
    with state._heap.frame(state, (local_t2p_l15229_37b2492917_0, local_t2p_l15230_8072575d86_1, local_t2p_l15231_f522b98fd1_2, local_t2p_l15232_f6c3d64aea_3, local_t2p_l15233_019a849e63_4, local_t2p_l15234_c158ca3357_5, local_t2p_l15235_d83bef793c_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_8 = local_t2p_l15230_8072575d86_1.get()
                        local_t2p_l15236_69ade468d3_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l15236_69ade468d3_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l15236_69ade468d3_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "updateManifest"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l15237_4464847d1a_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l15237_4464847d1a_15)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l15236_69ade468d3_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l15237_4464847d1a_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l15238_9026b90abc_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l15238_9026b90abc_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l15238_9026b90abc_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l15236_69ade468d3_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l15237_4464847d1a_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = local_t2p_l15234_c158ca3357_5.get()
                            value_30 = _Cell(value_29)
                            value_31 = local_t2p_l15235_d83bef793c_6.get()
                            value_32 = _Cell(value_31)
                            value_33 = _Vector([value_30, value_32], 2)
                            local_t2p_l15239_ffce8b75c0_33 = _roots.bind(_Cell(value_33))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_35 = _roots.keep(local_t2p_l15239_ffce8b75c0_33)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_24071____afa8890505 = False
def fn_boot_1_script_src_mjs_t2p_call_24071____afa8890505(state, local_t2p_l15313_db4088e46e_0, local_t2p_l15314_e23da487d7_1, local_t2p_l15315_3fcf9d23f2_2, local_t2p_l15316_f65dfa23fe_3, local_t2p_l15317_05dd83c0eb_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_24071____afa8890505"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_24071____afa8890505, unit_2f7e39581062, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_24071____afa8890505:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_24071____afa8890505 = True
    with state._heap.frame(state, (local_t2p_l15313_db4088e46e_0, local_t2p_l15314_e23da487d7_1, local_t2p_l15315_3fcf9d23f2_2, local_t2p_l15316_f65dfa23fe_3, local_t2p_l15317_05dd83c0eb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l15313_db4088e46e_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l15317_05dd83c0eb_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l15314_e23da487d7_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l15315_3fcf9d23f2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l15317_05dd83c0eb_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_fn_24071____c891e6eff4(state, value_7, value_9, value_11, value_13, value_18)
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
