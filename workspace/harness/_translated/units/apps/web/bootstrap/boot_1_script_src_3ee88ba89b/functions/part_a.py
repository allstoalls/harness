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
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_6475____9f6853d299, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_6475____9f6853d299:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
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
                        value_222 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsCopyDataProperties_3922_2284866b09(state, value_189, value_221)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_21091____64e8f131b1 = False
def fn_boot_1_script_src_mjs_t2p_call_21091____64e8f131b1(state, local_t2p_l635_82f0ee5a18_0, local_t2p_l636_6650c94c34_1, local_t2p_l637_47b830c661_2, local_t2p_l638_6444e06f1d_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_21091____64e8f131b1"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_21091____64e8f131b1, unit_8312887ac02f, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_21091____64e8f131b1:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_21091____64e8f131b1 = True
    with state._heap.frame(state, (local_t2p_l635_82f0ee5a18_0, local_t2p_l636_6650c94c34_1, local_t2p_l637_47b830c661_2, local_t2p_l638_6444e06f1d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l638_6444e06f1d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l635_82f0ee5a18_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l636_6650c94c34_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l637_47b830c661_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l638_6444e06f1d_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l638_6444e06f1d_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_fn_21091____1181ca260e(state, value_6, value_8, value_10, value_12, value_17, value_22)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_27fd4e4cee = False
def fn_boot_1_script_src_mjs_t2p_async_22277_22_27fd4e4cee(state, local_t2p_l808_fcfd6368a8_0) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_22277_22_27fd4e4cee"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_27fd4e4cee, unit_4546ae49b926, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_27fd4e4cee:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_22277_22_27fd4e4cee = True
    with state._heap.frame(state, (local_t2p_l808_fcfd6368a8_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l808_fcfd6368a8_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("tasks_22287")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l808_fcfd6368a8_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, value_4, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l808_fcfd6368a8_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_22277_22_288e0a63f3(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_22277_22_288e0a63f3, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_22277_22_288e0a63f3), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_22396____66f7162d7b = False
def fn_boot_1_script_src_mjs_t2p_call_22396____66f7162d7b(state, local_t2p_l820_155c17c366_0, local_t2p_l821_1fd1a58e33_1, local_t2p_l822_2e65f76d5d_2, local_t2p_l823_f61a35aebc_3):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_22396____66f7162d7b"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_22396____66f7162d7b, unit_c5fed1039dd5, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_22396____66f7162d7b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_call_22396____66f7162d7b = True
    with state._heap.frame(state, (local_t2p_l820_155c17c366_0, local_t2p_l821_1fd1a58e33_1, local_t2p_l822_2e65f76d5d_2, local_t2p_l823_f61a35aebc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l823_f61a35aebc_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l820_155c17c366_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l821_1fd1a58e33_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l822_2e65f76d5d_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l823_f61a35aebc_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l823_f61a35aebc_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_f68633390839.fn_boot_1_script_src_mjs_t2p_fn_22396____fb513c6c55(state, value_6, value_8, value_10, value_12, value_17, value_22)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_39685____93fa88e86f = False
def fn_boot_1_script_src_mjs_t2p_call_39685____93fa88e86f(state, local_t2p_l883_04753322ef_0, local_t2p_l884_c044311f5f_1, local_t2p_l885_4a798794b6_2, local_t2p_l886_1e2d09f06c_3, local_t2p_l887_cde8f3ad78_4, local_t2p_l888_2e85d73c00_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_39685____93fa88e86f"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_39685____93fa88e86f, unit_4546ae49b926, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_39685____93fa88e86f:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_39685____93fa88e86f = True
    with state._heap.frame(state, (local_t2p_l883_04753322ef_0, local_t2p_l884_c044311f5f_1, local_t2p_l885_4a798794b6_2, local_t2p_l886_1e2d09f06c_3, local_t2p_l887_cde8f3ad78_4, local_t2p_l888_2e85d73c00_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l883_04753322ef_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l884_c044311f5f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l888_2e85d73c00_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l885_4a798794b6_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l886_1e2d09f06c_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l887_cde8f3ad78_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l888_2e85d73c00_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l888_2e85d73c00_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l888_2e85d73c00_5.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(2.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_fn_39685____fd35f61942(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23, value_28, value_33)
                _stmt_stack[-1].append(value_34)
                _roots.operands[0].append(value_34)
                return value_34
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_40316____13d05801d9 = False
def fn_boot_1_script_src_mjs_t2p_call_40316____13d05801d9(state, local_t2p_l898_3a443874b5_0, local_t2p_l899_4fde799f57_1, local_t2p_l900_89fe1ccc52_2, local_t2p_l901_5009d65922_3, local_t2p_l902_a41dcfb6d4_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_40316____13d05801d9"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_40316____13d05801d9, unit_2f7e39581062, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_40316____13d05801d9:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_40316____13d05801d9 = True
    with state._heap.frame(state, (local_t2p_l898_3a443874b5_0, local_t2p_l899_4fde799f57_1, local_t2p_l900_89fe1ccc52_2, local_t2p_l901_5009d65922_3, local_t2p_l902_a41dcfb6d4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l898_3a443874b5_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l902_a41dcfb6d4_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l899_4fde799f57_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l900_89fe1ccc52_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l902_a41dcfb6d4_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_fn_40316____c4addd46cc(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_14211____de2d487a0c = False
def fn_boot_1_script_src_mjs_t2p_call_14211____de2d487a0c(state, local_t2p_l2235_c0d4f60c97_0, local_t2p_l2236_4678a28fb0_1, local_t2p_l2237_6750f387a5_2, local_t2p_l2238_9b79c57cb6_3, local_t2p_l2239_37526dad64_4, local_t2p_l2240_ef94eb23d6_5, local_t2p_l2241_fc2f39dc5b_6, local_t2p_l2242_5801068fa5_7, local_t2p_l2243_4c84cda429_8, local_t2p_l2244_fba5a58686_9, local_t2p_l2245_ae922251fc_10, local_t2p_l2246_14a87b5388_11, local_t2p_l2247_5465214602_12, local_t2p_l2248_74cce6a289_13):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_14211____de2d487a0c"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_14211____de2d487a0c, unit_757fa30fdc3a
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_14211____de2d487a0c:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        _linked_fn_boot_1_script_src_mjs_t2p_call_14211____de2d487a0c = True
    with state._heap.frame(state, (local_t2p_l2235_c0d4f60c97_0, local_t2p_l2236_4678a28fb0_1, local_t2p_l2237_6750f387a5_2, local_t2p_l2238_9b79c57cb6_3, local_t2p_l2239_37526dad64_4, local_t2p_l2240_ef94eb23d6_5, local_t2p_l2241_fc2f39dc5b_6, local_t2p_l2242_5801068fa5_7, local_t2p_l2243_4c84cda429_8, local_t2p_l2244_fba5a58686_9, local_t2p_l2245_ae922251fc_10, local_t2p_l2246_14a87b5388_11, local_t2p_l2247_5465214602_12, local_t2p_l2248_74cce6a289_13,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l2235_c0d4f60c97_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2236_4678a28fb0_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2237_6750f387a5_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2238_9b79c57cb6_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l2239_37526dad64_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l2240_ef94eb23d6_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l2241_fc2f39dc5b_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l2242_5801068fa5_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l2243_4c84cda429_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l2244_fba5a58686_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l2245_ae922251fc_10.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l2246_14a87b5388_11.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l2247_5465214602_12.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_method_14211___14e5ed8353(state, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40)
                _stmt_stack[-1].append(value_41)
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_14847____484cde7f7f = False
def fn_boot_1_script_src_mjs_t2p_fn_14847____484cde7f7f(state, local_t2p_l2249_a7ee77522f_0, local_t2p_l2250_bc78649bad_1, local_t2p_l2251_949fac3eb5_2, local_t2p_l2252_a76c7c5586_3, local_t2p_l2253_3096a5c0b8_4, local_t2p_l2254_daef655804_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_14847____484cde7f7f"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_14847____484cde7f7f, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_14847____484cde7f7f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_fn_14847____484cde7f7f = True
    with state._heap.frame(state, (local_t2p_l2249_a7ee77522f_0, local_t2p_l2250_bc78649bad_1, local_t2p_l2251_949fac3eb5_2, local_t2p_l2252_a76c7c5586_3, local_t2p_l2253_3096a5c0b8_4, local_t2p_l2254_daef655804_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l2250_bc78649bad_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2255_f5ea7e0899_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2255_f5ea7e0899_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2255_f5ea7e0899_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "release"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l2256_ff1c995bc5_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l2256_ff1c995bc5_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l2255_f5ea7e0899_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l2256_ff1c995bc5_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l2257_6d9a03741a_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l2257_6d9a03741a_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l2257_6d9a03741a_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l2255_f5ea7e0899_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l2256_ff1c995bc5_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = local_t2p_l2251_949fac3eb5_2.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _roots.keep(_Vector([value_33], 1))
                            local_t2p_l2258_4d645b49bd_34 = _roots.bind(_Cell(value_34))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l2258_4d645b49bd_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
            except (_Return, _Thrown) as _stmt_error:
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
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_41)
                return value_41
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_14cd3182aa = False
def fn_boot_1_script_src_mjs_t2p_async_15275_15_14cd3182aa(state, local_t2p_l2488_bd340704ae_0, local_t2p_l2489_cb340ed380_1, local_t2p_l2490_26289bbcad_2, local_t2p_l2491_5427362200_3, local_t2p_l2492_b9faeb7ac9_4, local_t2p_l2493_7c5d8d9b30_5) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_15275_15_14cd3182aa"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_14cd3182aa, unit_35b2ee1751ba, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a1c2deaa9dde, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_14cd3182aa:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_15275_15_14cd3182aa = True
    with state._heap.frame(state, (local_t2p_l2488_bd340704ae_0, local_t2p_l2489_cb340ed380_1, local_t2p_l2490_26289bbcad_2, local_t2p_l2491_5427362200_3, local_t2p_l2492_b9faeb7ac9_4, local_t2p_l2493_7c5d8d9b30_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_7 = local_t2p_l2493_7c5d8d9b30_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("Promise")
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(True)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l2494_0722de456a_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l2494_0722de456a_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l2494_0722de456a_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "all"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l2495_13b9f85965_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l2495_13b9f85965_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l2494_0722de456a_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l2495_13b9f85965_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l2496_cc2474c345_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l2496_cc2474c345_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l2496_cc2474c345_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l2494_0722de456a_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l2495_13b9f85965_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_32 = local_t2p_l2491_5427362200_3.get()
                                            _stmt_stack[-1].append(value_32)
                                            value_33 = _Cell(value_32)
                                            _stmt_stack[-1].append(value_33)
                                            value_34 = _Cell("plugins")
                                            _stmt_stack[-1].append(value_34)
                                            value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_33, value_34)
                                            _stmt_stack[-1].append(value_35)
                                            local_t2p_l2497_7055b39e26_35 = value_35
                                            _roots.scopes[-1].append(local_t2p_l2497_7055b39e26_35)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_37 = local_t2p_l2497_7055b39e26_35
                                            value_38 = _Cell(value_37)
                                            _stmt_stack[-1].append(value_38)
                                            value_39 = "filter"
                                            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                                            _stmt_stack[-1].append(value_40)
                                            value_41 = _Cell(value_40)
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_38, value_41)
                                            _stmt_stack[-1].append(value_42)
                                            local_t2p_l2498_a9388efdb3_42 = value_42
                                            _roots.scopes[-1].append(local_t2p_l2498_a9388efdb3_42)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_44 = local_t2p_l2497_7055b39e26_35
                                            value_45 = _Cell(value_44)
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = local_t2p_l2498_a9388efdb3_42
                                            value_47 = _Cell(value_46)
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_45, value_47)
                                            _stmt_stack[-1].append(value_48)
                                            local_t2p_l2499_5ceae92f47_48 = value_48
                                            _roots.scopes[-1].append(local_t2p_l2499_5ceae92f47_48)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_50 = local_t2p_l2499_5ceae92f47_48
                                        value_51 = _Cell(value_50)
                                        _stmt_stack[-1].append(value_51)
                                        value_52 = local_t2p_l2497_7055b39e26_35
                                        value_53 = _Cell(value_52)
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = local_t2p_l2498_a9388efdb3_42
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        def value_56():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_57 = _Cell("")
                                                    _stmt_stack[-1].append(value_57)
                                                    value_58 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_58)
                                                    value_59 = _Cell("row=>ISOLATED_REALM_PROVIDER_ROWS.includes(row.id)")
                                                    _stmt_stack[-1].append(value_59)
                                                    value_60 = _Cell(False)
                                                    _stmt_stack[-1].append(value_60)
                                                    value_61 = _Cell(True)
                                                    _stmt_stack[-1].append(value_61)
                                                    value_62 = local_t2p_l2492_b9faeb7ac9_4.get()
                                                    _stmt_stack[-1].append(value_62)
                                                    value_63 = _Cell(value_62)
                                                    _stmt_stack[-1].append(value_63)
                                                    value_64 = local_t2p_l2489_cb340ed380_1.get()
                                                    _stmt_stack[-1].append(value_64)
                                                    value_65 = _Cell(value_64)
                                                    _stmt_stack[-1].append(value_65)
                                                    def value_66(capture0, capture1):
                                                        def invoke(argument2, argument3, argument4, argument5):
                                                            return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_call_15484____c77c553593(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                        def clone():
                                                            value_67 = capture0.get()
                                                            value_68 = _Cell(value_67)
                                                            value_69 = capture1.get()
                                                            value_70 = _Cell(value_69)
                                                            return value_66(value_68, value_70)
                                                        return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_call_15484____c77c553593, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_call_15484____c77c553593), (state, capture0, capture1,))
                                                    value_71 = _roots.keep(value_66(value_63, value_65))
                                                    value_72 = _Cell(value_71)
                                                    _stmt_stack[-1].append(value_72)
                                                    value_73 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_57, value_58, value_59, value_60, value_61, value_72)
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = _Cell(value_73)
                                                    _stmt_stack[-1].append(value_74)
                                                    value_75 = _roots.keep(_Vector([value_74], 1))
                                                    local_t2p_l2500_fc8fcd43c5_75 = _roots.bind(_Cell(value_75))
                                                value_77 = _roots.keep(local_t2p_l2500_fc8fcd43c5_75)
                                                value_78 = value_77
                                            return value_78
                                        value_79 = _roots.keep(value_56())
                                        value_80 = _Cell(value_79)
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_51, value_53, value_55, value_80)
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = value_81
                                    local_t2p_l2501_fd99b11bf2_82 = value_82
                                    _roots.scopes[-1].append(local_t2p_l2501_fd99b11bf2_82)
                                _stmt_stack.append([])
                                try:
                                    value_84 = local_t2p_l2501_fd99b11bf2_82
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = "map"
                                    value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_85, value_88)
                                    _stmt_stack[-1].append(value_89)
                                    local_t2p_l2502_fdcfea9e7c_89 = value_89
                                    _roots.scopes[-1].append(local_t2p_l2502_fdcfea9e7c_89)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_91 = local_t2p_l2501_fd99b11bf2_82
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = local_t2p_l2502_fdcfea9e7c_89
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_92, value_94)
                                    _stmt_stack[-1].append(value_95)
                                    local_t2p_l2503_c261f21df5_95 = value_95
                                    _roots.scopes[-1].append(local_t2p_l2503_c261f21df5_95)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_97 = local_t2p_l2503_c261f21df5_95
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = local_t2p_l2501_fd99b11bf2_82
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = local_t2p_l2502_fdcfea9e7c_89
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_103 = local_t2p_l2493_7c5d8d9b30_5.get()
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = _Cell(value_103)
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = _Cell("create_15291")
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_104, value_105)
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = _Cell(value_106)
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = _roots.keep(_Vector([value_107], 1))
                                        local_t2p_l2504_d6031db121_108 = _roots.bind(_Cell(value_108))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_110 = _roots.keep(local_t2p_l2504_d6031db121_108)
                                    value_111 = value_110
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_98, value_100, value_102, value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = value_113
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _roots.keep(_Vector([value_115], 1))
                            local_t2p_l2505_1c3aa28386_116 = _roots.bind(_Cell(value_116))
                        value_118 = _roots.keep(local_t2p_l2505_1c3aa28386_116)
                        value_119 = value_118
                    value_120 = _Cell(value_119)
                    _stmt_stack[-1].append(value_120)
                    value_121 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_120)
                    _stmt_stack[-1].append(value_121)
                    value_122 = value_121
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_8, value_123)
            _stmt_stack.append([])
            try:
                value_125 = local_t2p_l2493_7c5d8d9b30_5.get()
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = local_t2p_l2488_bd340704ae_0.get()
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = local_t2p_l2489_cb340ed380_1.get()
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = local_t2p_l2490_26289bbcad_2.get()
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = local_t2p_l2491_5427362200_3.get()
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = local_t2p_l2492_b9faeb7ac9_4.get()
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                def value_137(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_15275_15_20cb23d216(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_138 = capture0.get()
                        value_139 = _storage._copy_e18b50ad06c684(value_138, True)
                        value_140 = _Cell(value_139)
                        value_141 = capture1.get()
                        value_142 = _Cell(value_141)
                        value_143 = capture2.get()
                        value_144 = _storage._copy_e18b50ad06c684(value_143, True)
                        value_145 = _Cell(value_144)
                        value_146 = capture3.get()
                        value_147 = _storage._copy_e18b50ad06c684(value_146, True)
                        value_148 = _Cell(value_147)
                        value_149 = capture4.get()
                        value_150 = _Cell(value_149)
                        return value_137(value_140, value_142, value_145, value_148, value_150)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_15275_15_20cb23d216, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_15275_15_20cb23d216), (state, capture0, capture1, capture2, capture3, capture4,))
                value_151 = _roots.keep(value_137(value_128, value_130, value_132, value_134, value_136))
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_126, value_152)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_16083____106ff9b347 = False
def fn_boot_1_script_src_mjs_t2p_call_16083____106ff9b347(state, local_t2p_l2696_da3bdc5dc8_0, local_t2p_l2697_70b55e7beb_1, local_t2p_l2698_3ee82b5c41_2, local_t2p_l2699_dcd247604c_3, local_t2p_l2700_963f2ce52c_4, local_t2p_l2701_0416e5801a_5, local_t2p_l2702_74a5f46753_6):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_16083____106ff9b347"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_16083____106ff9b347, unit_37e901b13eb8
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_16083____106ff9b347:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        _linked_fn_boot_1_script_src_mjs_t2p_call_16083____106ff9b347 = True
    with state._heap.frame(state, (local_t2p_l2696_da3bdc5dc8_0, local_t2p_l2697_70b55e7beb_1, local_t2p_l2698_3ee82b5c41_2, local_t2p_l2699_dcd247604c_3, local_t2p_l2700_963f2ce52c_4, local_t2p_l2701_0416e5801a_5, local_t2p_l2702_74a5f46753_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2696_da3bdc5dc8_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2697_70b55e7beb_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2698_3ee82b5c41_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2702_74a5f46753_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2699_dcd247604c_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2700_963f2ce52c_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_fn_16083____a4b9612c56(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_1a032fa205 = False
def fn_boot_1_script_src_mjs_t2p_async_16394_16_1a032fa205(state, local_t2p_l2893_68e7608564_0, local_t2p_l2894_69d91519a4_1, local_t2p_l2895_343d458a8a_2, local_t2p_l2896_f91db88369_3, local_t2p_l2897_7dd120dcba_4) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_16394_16_1a032fa205"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_1a032fa205, unit_232313f05355, unit_37e901b13eb8, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_1a032fa205:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_1a032fa205 = True
    with state._heap.frame(state, (local_t2p_l2893_68e7608564_0, local_t2p_l2894_69d91519a4_1, local_t2p_l2895_343d458a8a_2, local_t2p_l2896_f91db88369_3, local_t2p_l2897_7dd120dcba_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2897_7dd120dcba_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2897_7dd120dcba_4.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("revisions")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2898_8ce9f2b924_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2898_8ce9f2b924_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l2898_8ce9f2b924_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "get"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l2899_da4f491e27_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l2899_da4f491e27_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l2898_8ce9f2b924_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l2899_da4f491e27_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l2900_6ede755032_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l2900_6ede755032_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l2900_6ede755032_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l2898_8ce9f2b924_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l2899_da4f491e27_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = local_t2p_l2894_69d91519a4_1.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_35], 1)
                            local_t2p_l2901_d47f5c823d_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l2901_d47f5c823d_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_29, value_31, value_33, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l2895_343d458a8a_2.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_43, value_45)
                value_47 = value_46
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l2897_7dd120dcba_4.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l2893_68e7608564_0.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l2894_69d91519a4_1.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l2895_343d458a8a_2.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l2896_f91db88369_3.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                def value_61(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_16394_16_f1784f425b(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_62 = capture0.get()
                        value_63 = _storage._copy_e18b50ad06c684(value_62, True)
                        value_64 = _Cell(value_63)
                        value_65 = capture1.get()
                        value_66 = _storage._copy_e18b50ad06c684(value_65, True)
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _storage._copy_e18b50ad06c684(value_68, True)
                        value_70 = _Cell(value_69)
                        value_71 = capture3.get()
                        value_72 = _Cell(value_71)
                        return value_61(value_64, value_67, value_70, value_72)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_16394_16_f1784f425b, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_16394_16_f1784f425b), (state, capture0, capture1, capture2, capture3,))
                value_73 = _roots.keep(value_61(value_54, value_56, value_58, value_60))
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_52, value_74)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_257b116a28 = False
def fn_boot_1_script_src_mjs_t2p_async_16394_16_257b116a28(state, local_t2p_l2912_b36d9dfdb2_0, local_t2p_l2913_c9cf728e16_1, local_t2p_l2914_77a2e458a7_2, local_t2p_l2915_36d60b393e_3, local_t2p_l2916_b1498708fd_4) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_16394_16_257b116a28"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_257b116a28, unit_2a1fc5025fbf, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_257b116a28:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_257b116a28 = True
    with state._heap.frame(state, (local_t2p_l2912_b36d9dfdb2_0, local_t2p_l2913_c9cf728e16_1, local_t2p_l2914_77a2e458a7_2, local_t2p_l2915_36d60b393e_3, local_t2p_l2916_b1498708fd_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2916_b1498708fd_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2916_b1498708fd_4.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l2917_e0050da074_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l2917_e0050da074_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l2917_e0050da074_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "reconcile"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l2918_61dee35bd0_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l2918_61dee35bd0_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l2917_e0050da074_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l2918_61dee35bd0_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l2919_b29aa9998b_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l2919_b29aa9998b_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l2919_b29aa9998b_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l2917_e0050da074_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l2918_61dee35bd0_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l2916_b1498708fd_4.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell("generation")
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _roots.keep(_Vector([value_37], 1))
                            local_t2p_l2920_82316b4fda_38 = _roots.bind(_Cell(value_38))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l2920_82316b4fda_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l2916_b1498708fd_4.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l2912_b36d9dfdb2_0.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l2913_c9cf728e16_1.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l2914_77a2e458a7_2.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l2915_36d60b393e_3.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                def value_57(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_16394_16_e44bd1fa15(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_58 = capture0.get()
                        value_59 = _storage._copy_e18b50ad06c684(value_58, True)
                        value_60 = _Cell(value_59)
                        value_61 = capture1.get()
                        value_62 = _storage._copy_e18b50ad06c684(value_61, True)
                        value_63 = _Cell(value_62)
                        value_64 = capture2.get()
                        value_65 = _storage._copy_e18b50ad06c684(value_64, True)
                        value_66 = _Cell(value_65)
                        value_67 = capture3.get()
                        value_68 = _Cell(value_67)
                        return value_57(value_60, value_63, value_66, value_68)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_16394_16_e44bd1fa15, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_16394_16_e44bd1fa15), (state, capture0, capture1, capture2, capture3,))
                value_69 = _roots.keep(value_57(value_50, value_52, value_54, value_56))
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_48, value_70)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_d2c4720be7 = False
def fn_boot_1_script_src_mjs_t2p_async_16394_16_d2c4720be7(state, local_t2p_l2940_0287974719_0, local_t2p_l2941_324546b1cc_1, local_t2p_l2942_6945542912_2, local_t2p_l2943_946d118f9d_3, local_t2p_l2944_180957de17_4) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_16394_16_d2c4720be7"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_d2c4720be7, unit_232313f05355, unit_2f7e39581062, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_d2c4720be7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_16394_16_d2c4720be7 = True
    with state._heap.frame(state, (local_t2p_l2940_0287974719_0, local_t2p_l2941_324546b1cc_1, local_t2p_l2942_6945542912_2, local_t2p_l2943_946d118f9d_3, local_t2p_l2944_180957de17_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2944_180957de17_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2944_180957de17_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("entry_16509")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = 0.0
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_13,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_15)
                    value_16 = value_15
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_12, value_17)
                value_19 = value_18
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_19,))
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l2944_180957de17_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l2940_0287974719_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l2941_324546b1cc_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l2942_6945542912_2.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l2943_946d118f9d_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                def value_33(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_16394_16_bf42a76fda(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_34 = capture0.get()
                        value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                        value_36 = _Cell(value_35)
                        value_37 = capture1.get()
                        value_38 = _storage._copy_e18b50ad06c684(value_37, True)
                        value_39 = _Cell(value_38)
                        value_40 = capture2.get()
                        value_41 = _storage._copy_e18b50ad06c684(value_40, True)
                        value_42 = _Cell(value_41)
                        value_43 = capture3.get()
                        value_44 = _Cell(value_43)
                        return value_33(value_36, value_39, value_42, value_44)
                    return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_16394_16_bf42a76fda, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_16394_16_bf42a76fda), (state, capture0, capture1, capture2, capture3,))
                value_45 = _roots.keep(value_33(value_26, value_28, value_30, value_32))
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_24, value_46)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_16210____90ff150f79 = False
def fn_boot_1_script_src_mjs_t2p_call_16210____90ff150f79(state, local_t2p_l3045_dfdbda24a1_0, local_t2p_l3046_e810442859_1, local_t2p_l3047_403430198e_2, local_t2p_l3048_68c336cbfb_3, local_t2p_l3049_dcdd7e0113_4, local_t2p_l3050_86be4d9a3c_5, local_t2p_l3051_03092fd97d_6, local_t2p_l3052_cdbf3e323d_7, local_t2p_l3053_64d5eaa8b0_8, local_t2p_l3054_2469e94537_9, local_t2p_l3055_d150929899_10, local_t2p_l3056_654241a421_11, local_t2p_l3057_1f04b71e77_12, local_t2p_l3058_393c50e273_13):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_16210____90ff150f79"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_16210____90ff150f79, unit_c5fed1039dd5, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_16210____90ff150f79:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_call_16210____90ff150f79 = True
    with state._heap.frame(state, (local_t2p_l3045_dfdbda24a1_0, local_t2p_l3046_e810442859_1, local_t2p_l3047_403430198e_2, local_t2p_l3048_68c336cbfb_3, local_t2p_l3049_dcdd7e0113_4, local_t2p_l3050_86be4d9a3c_5, local_t2p_l3051_03092fd97d_6, local_t2p_l3052_cdbf3e323d_7, local_t2p_l3053_64d5eaa8b0_8, local_t2p_l3054_2469e94537_9, local_t2p_l3055_d150929899_10, local_t2p_l3056_654241a421_11, local_t2p_l3057_1f04b71e77_12, local_t2p_l3058_393c50e273_13,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l3045_dfdbda24a1_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3046_e810442859_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3047_403430198e_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3048_68c336cbfb_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3049_dcdd7e0113_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l3050_86be4d9a3c_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3051_03092fd97d_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l3052_cdbf3e323d_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l3053_64d5eaa8b0_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l3054_2469e94537_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l3055_d150929899_10.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l3056_654241a421_11.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l3057_1f04b71e77_12.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l3058_393c50e273_13.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(0.0)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l3058_393c50e273_13.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(1.0)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_f68633390839.fn_boot_1_script_src_mjs_t2p_method_16210___edb9ca8453(state, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_45, value_50)
                _stmt_stack[-1].append(value_51)
                _roots.operands[0].append(value_51)
                return value_51
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_16969____741bc69fda = False
def fn_boot_1_script_src_mjs_t2p_call_16969____741bc69fda(state, local_t2p_l3115_b7f9135b16_0, local_t2p_l3116_c5b73a65bf_1, local_t2p_l3117_5fc5e3bfd6_2, local_t2p_l3118_3b84a237d3_3, local_t2p_l3119_29b6ccba9a_4, local_t2p_l3120_f328fcec97_5, local_t2p_l3121_ba47a88579_6, local_t2p_l3122_b8f189c34b_7, local_t2p_l3123_8779e9e419_8, local_t2p_l3124_e78ff10980_9, local_t2p_l3125_a94cffe735_10, local_t2p_l3126_7f01332f94_11, local_t2p_l3127_07d2b2bf3b_12, local_t2p_l3128_288a314170_13):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_16969____741bc69fda"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_16969____741bc69fda, unit_4546ae49b926, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_16969____741bc69fda:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_call_16969____741bc69fda = True
    with state._heap.frame(state, (local_t2p_l3115_b7f9135b16_0, local_t2p_l3116_c5b73a65bf_1, local_t2p_l3117_5fc5e3bfd6_2, local_t2p_l3118_3b84a237d3_3, local_t2p_l3119_29b6ccba9a_4, local_t2p_l3120_f328fcec97_5, local_t2p_l3121_ba47a88579_6, local_t2p_l3122_b8f189c34b_7, local_t2p_l3123_8779e9e419_8, local_t2p_l3124_e78ff10980_9, local_t2p_l3125_a94cffe735_10, local_t2p_l3126_7f01332f94_11, local_t2p_l3127_07d2b2bf3b_12, local_t2p_l3128_288a314170_13,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l3115_b7f9135b16_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3116_c5b73a65bf_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3117_5fc5e3bfd6_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3118_3b84a237d3_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3119_29b6ccba9a_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l3120_f328fcec97_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3121_ba47a88579_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l3122_b8f189c34b_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l3123_8779e9e419_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l3124_e78ff10980_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l3125_a94cffe735_10.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l3126_7f01332f94_11.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l3127_07d2b2bf3b_12.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l3128_288a314170_13.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(0.0)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_method_16969___92a19b10ed(state, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_45)
                _stmt_stack[-1].append(value_46)
                _roots.operands[0].append(value_46)
                return value_46
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_call_17334____307db136d3 = False
def fn_boot_1_script_src_mjs_t2p_call_17334____307db136d3(state, local_t2p_l3289_9e43a8427a_0, local_t2p_l3290_a0e75e4445_1, local_t2p_l3291_be3d168630_2, local_t2p_l3292_0ac763669d_3, local_t2p_l3293_21507ef8c5_4, local_t2p_l3294_5eb8c8f3f4_5, local_t2p_l3295_3bf6f7cfa3_6, local_t2p_l3296_79c1228758_7, local_t2p_l3297_4ae10a3053_8, local_t2p_l3298_24bdbc7fc2_9, local_t2p_l3299_adbb96c145_10, local_t2p_l3300_7db9375bac_11, local_t2p_l3301_3ebd075ef5_12, local_t2p_l3302_0fb35d07b8_13):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_17334____307db136d3"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_17334____307db136d3, unit_c5fed1039dd5, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_17334____307db136d3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_call_17334____307db136d3 = True
    with state._heap.frame(state, (local_t2p_l3289_9e43a8427a_0, local_t2p_l3290_a0e75e4445_1, local_t2p_l3291_be3d168630_2, local_t2p_l3292_0ac763669d_3, local_t2p_l3293_21507ef8c5_4, local_t2p_l3294_5eb8c8f3f4_5, local_t2p_l3295_3bf6f7cfa3_6, local_t2p_l3296_79c1228758_7, local_t2p_l3297_4ae10a3053_8, local_t2p_l3298_24bdbc7fc2_9, local_t2p_l3299_adbb96c145_10, local_t2p_l3300_7db9375bac_11, local_t2p_l3301_3ebd075ef5_12, local_t2p_l3302_0fb35d07b8_13,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l3289_9e43a8427a_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3290_a0e75e4445_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3291_be3d168630_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3292_0ac763669d_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3293_21507ef8c5_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l3294_5eb8c8f3f4_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l3295_3bf6f7cfa3_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l3296_79c1228758_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l3297_4ae10a3053_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l3298_24bdbc7fc2_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l3299_adbb96c145_10.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l3300_7db9375bac_11.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l3301_3ebd075ef5_12.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l3302_0fb35d07b8_13.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(0.0)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l3302_0fb35d07b8_13.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(1.0)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_method_17334___cf15b22050(state, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_45, value_50)
                _stmt_stack[-1].append(value_51)
                _roots.operands[0].append(value_51)
                return value_51
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_dc696de357 = False
def fn_boot_1_script_src_mjs_t2p_async_17669_17_dc696de357(state, local_t2p_l3332_52e6bf1c59_0, local_t2p_l3333_71fb1aca8e_1, local_t2p_l3334_6023e9d619_2, local_t2p_l3335_fc2ee58157_3, local_t2p_l3336_39d487ea1c_4, local_t2p_l3337_33c6651242_5, local_t2p_l3338_42aff3d467_6, local_t2p_l3339_92be4676c5_7, local_t2p_l3340_d54da8f489_8, local_t2p_l3341_d35751435c_9, local_t2p_l3342_12ec423b7e_10, local_t2p_l3343_17f29730df_11, local_t2p_l3344_46a6be13f7_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17669_17_dc696de357"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_dc696de357, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_dc696de357:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_dc696de357 = True
    with state._heap.frame(state, (local_t2p_l3332_52e6bf1c59_0, local_t2p_l3333_71fb1aca8e_1, local_t2p_l3334_6023e9d619_2, local_t2p_l3335_fc2ee58157_3, local_t2p_l3336_39d487ea1c_4, local_t2p_l3337_33c6651242_5, local_t2p_l3338_42aff3d467_6, local_t2p_l3339_92be4676c5_7, local_t2p_l3340_d54da8f489_8, local_t2p_l3341_d35751435c_9, local_t2p_l3342_12ec423b7e_10, local_t2p_l3343_17f29730df_11, local_t2p_l3344_46a6be13f7_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3344_46a6be13f7_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_15, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_b51b9bd7b7 = False
def fn_boot_1_script_src_mjs_t2p_async_17669_17_b51b9bd7b7(state, local_t2p_l3518_28d777ea8c_0, local_t2p_l3519_dbdc835dd2_1, local_t2p_l3520_c02420ab6d_2, local_t2p_l3521_fb1c2e12e7_3, local_t2p_l3522_5f6410ea34_4, local_t2p_l3523_aace615779_5, local_t2p_l3524_05413d4bbe_6, local_t2p_l3525_593b4fd010_7, local_t2p_l3526_27624fa03f_8, local_t2p_l3527_7d4eef1602_9, local_t2p_l3528_9cb06596b3_10, local_t2p_l3529_5a998bea3f_11, local_t2p_l3530_97c4372161_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17669_17_b51b9bd7b7"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_b51b9bd7b7, unit_a1c2deaa9dde, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_b51b9bd7b7:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_17669_17_b51b9bd7b7 = True
    with state._heap.frame(state, (local_t2p_l3518_28d777ea8c_0, local_t2p_l3519_dbdc835dd2_1, local_t2p_l3520_c02420ab6d_2, local_t2p_l3521_fb1c2e12e7_3, local_t2p_l3522_5f6410ea34_4, local_t2p_l3523_aace615779_5, local_t2p_l3524_05413d4bbe_6, local_t2p_l3525_593b4fd010_7, local_t2p_l3526_27624fa03f_8, local_t2p_l3527_7d4eef1602_9, local_t2p_l3528_9cb06596b3_10, local_t2p_l3529_5a998bea3f_11, local_t2p_l3530_97c4372161_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3530_97c4372161_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("options_17693")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("options")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_15, value_16, value_17, value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l3530_97c4372161_12.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("entryId_17717")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("entryId")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_21, value_22, value_23, value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l3530_97c4372161_12.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l3518_28d777ea8c_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l3519_dbdc835dd2_1.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l3520_c02420ab6d_2.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l3521_fb1c2e12e7_3.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l3522_5f6410ea34_4.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l3523_aace615779_5.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l3524_05413d4bbe_6.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l3525_593b4fd010_7.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l3526_27624fa03f_8.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l3527_7d4eef1602_9.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l3528_9cb06596b3_10.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l3529_5a998bea3f_11.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                def value_52(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_17669_17_e7b6f5c387(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_53 = capture0.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture1.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture2.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture3.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture4.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture5.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture6.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture7.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture8.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture9.get()
                        value_72 = _Cell(value_71)
                        value_73 = capture10.get()
                        value_74 = _Cell(value_73)
                        value_75 = capture11.get()
                        value_76 = _Cell(value_75)
                        return value_52(value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_17669_17_e7b6f5c387, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_17669_17_e7b6f5c387), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_77 = _roots.keep(value_52(value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47, value_49, value_51))
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_78)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_a3eb91358b = False
def fn_boot_1_script_src_mjs_t2p_async_17843_18_a3eb91358b(state, local_t2p_l3817_5b2c6e5578_0, local_t2p_l3818_13fe1df2a7_1, local_t2p_l3819_ca2b5f0600_2, local_t2p_l3820_81a148516e_3, local_t2p_l3821_146beb81b8_4, local_t2p_l3822_cb7d409f9c_5, local_t2p_l3823_6887b9461c_6, local_t2p_l3824_a277c311b8_7, local_t2p_l3825_5ebcbcdda4_8, local_t2p_l3826_5c914413ce_9, local_t2p_l3827_ad535620fe_10, local_t2p_l3828_e5aa75ccfc_11, local_t2p_l3829_357f39158a_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17843_18_a3eb91358b"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_a3eb91358b, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_a3eb91358b:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_17843_18_a3eb91358b = True
    with state._heap.frame(state, (local_t2p_l3817_5b2c6e5578_0, local_t2p_l3818_13fe1df2a7_1, local_t2p_l3819_ca2b5f0600_2, local_t2p_l3820_81a148516e_3, local_t2p_l3821_146beb81b8_4, local_t2p_l3822_cb7d409f9c_5, local_t2p_l3823_6887b9461c_6, local_t2p_l3824_a277c311b8_7, local_t2p_l3825_5ebcbcdda4_8, local_t2p_l3826_5c914413ce_9, local_t2p_l3827_ad535620fe_10, local_t2p_l3828_e5aa75ccfc_11, local_t2p_l3829_357f39158a_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l3829_357f39158a_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_15, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17843_17_1d8c0485a3 = False
def fn_boot_1_script_src_mjs_t2p_async_17843_17_1d8c0485a3(state, local_t2p_l4024_f129c921a3_0, local_t2p_l4025_1d416618bb_1, local_t2p_l4026_e2bfe6575d_2, local_t2p_l4027_06e90fddc7_3, local_t2p_l4028_2bf7fb68eb_4, local_t2p_l4029_c1ef29d10a_5, local_t2p_l4030_06ea4d9bad_6, local_t2p_l4031_c2581fdbaf_7, local_t2p_l4032_d1822dac58_8, local_t2p_l4033_de467397e7_9, local_t2p_l4034_243144205d_10, local_t2p_l4035_c0d797d6c3_11, local_t2p_l4036_88f0d5de92_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17843_17_1d8c0485a3"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17843_17_1d8c0485a3, unit_a1c2deaa9dde, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17843_17_1d8c0485a3:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_17843_17_1d8c0485a3 = True
    with state._heap.frame(state, (local_t2p_l4024_f129c921a3_0, local_t2p_l4025_1d416618bb_1, local_t2p_l4026_e2bfe6575d_2, local_t2p_l4027_06e90fddc7_3, local_t2p_l4028_2bf7fb68eb_4, local_t2p_l4029_c1ef29d10a_5, local_t2p_l4030_06ea4d9bad_6, local_t2p_l4031_c2581fdbaf_7, local_t2p_l4032_d1822dac58_8, local_t2p_l4033_de467397e7_9, local_t2p_l4034_243144205d_10, local_t2p_l4035_c0d797d6c3_11, local_t2p_l4036_88f0d5de92_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l4036_88f0d5de92_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("generation_17864")
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4036_88f0d5de92_12.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_15, value_16, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l4036_88f0d5de92_12.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4024_f129c921a3_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l4025_1d416618bb_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l4026_e2bfe6575d_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l4027_06e90fddc7_3.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l4028_2bf7fb68eb_4.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l4029_c1ef29d10a_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l4030_06ea4d9bad_6.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l4031_c2581fdbaf_7.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l4032_d1822dac58_8.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l4033_de467397e7_9.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l4034_243144205d_10.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l4035_c0d797d6c3_11.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_17843_17_56ace90f3a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture1.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture2.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture3.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture4.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture5.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture6.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture7.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture8.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture9.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture10.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture11.get()
                        value_72 = _Cell(value_71)
                        return value_48(value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_17843_17_56ace90f3a, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_17843_17_56ace90f3a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_73 = _roots.keep(value_48(value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47))
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_74)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_17843_17_78ccf8a704 = False
def fn_boot_1_script_src_mjs_t2p_async_17843_17_78ccf8a704(state, local_t2p_l4102_783f73f994_0, local_t2p_l4103_34a4e98ec9_1, local_t2p_l4104_e76c5591b1_2, local_t2p_l4105_1cdad312a3_3, local_t2p_l4106_b6111ee578_4, local_t2p_l4107_f3efcf7733_5, local_t2p_l4108_5a8e364a50_6, local_t2p_l4109_22995f6435_7, local_t2p_l4110_f551861b4f_8, local_t2p_l4111_7483a19298_9, local_t2p_l4112_7305eacbac_10, local_t2p_l4113_f7281a916c_11, local_t2p_l4114_4c8fe9d139_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_17843_17_78ccf8a704"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_17843_17_78ccf8a704, unit_8312887ac02f, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_17843_17_78ccf8a704:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_17843_17_78ccf8a704 = True
    with state._heap.frame(state, (local_t2p_l4102_783f73f994_0, local_t2p_l4103_34a4e98ec9_1, local_t2p_l4104_e76c5591b1_2, local_t2p_l4105_1cdad312a3_3, local_t2p_l4106_b6111ee578_4, local_t2p_l4107_f3efcf7733_5, local_t2p_l4108_5a8e364a50_6, local_t2p_l4109_22995f6435_7, local_t2p_l4110_f551861b4f_8, local_t2p_l4111_7483a19298_9, local_t2p_l4112_7305eacbac_10, local_t2p_l4113_f7281a916c_11, local_t2p_l4114_4c8fe9d139_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l4114_4c8fe9d139_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("entry_17851")
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4114_4c8fe9d139_12.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_15, value_16, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l4114_4c8fe9d139_12.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4102_783f73f994_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l4103_34a4e98ec9_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l4104_e76c5591b1_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l4105_1cdad312a3_3.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l4106_b6111ee578_4.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l4107_f3efcf7733_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l4108_5a8e364a50_6.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l4109_22995f6435_7.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l4110_f551861b4f_8.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l4111_7483a19298_9.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l4112_7305eacbac_10.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l4113_f7281a916c_11.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_17843_17_62b689a2cc(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture1.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture2.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture3.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture4.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture5.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture6.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture7.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture8.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture9.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture10.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture11.get()
                        value_72 = _Cell(value_71)
                        return value_48(value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72)
                    return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_17843_17_62b689a2cc, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_17843_17_62b689a2cc), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_73 = _roots.keep(value_48(value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47))
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_74)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_dfdfe47356 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_dfdfe47356(state, local_t2p_l4534_8d6302beda_0, local_t2p_l4535_51b220a02d_1, local_t2p_l4536_4307c96c5c_2, local_t2p_l4537_0c399c9e35_3, local_t2p_l4538_60415644c0_4, local_t2p_l4539_0c4fd4752c_5, local_t2p_l4540_e4469d3fb5_6, local_t2p_l4541_818c96ec63_7, local_t2p_l4542_c6e8b4e3a4_8, local_t2p_l4543_46b994ae61_9, local_t2p_l4544_dbb400120f_10, local_t2p_l4545_71001a932d_11, local_t2p_l4546_84a7710207_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_dfdfe47356"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_dfdfe47356, unit_757fa30fdc3a, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_dfdfe47356:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_dfdfe47356 = True
    with state._heap.frame(state, (local_t2p_l4534_8d6302beda_0, local_t2p_l4535_51b220a02d_1, local_t2p_l4536_4307c96c5c_2, local_t2p_l4537_0c399c9e35_3, local_t2p_l4538_60415644c0_4, local_t2p_l4539_0c4fd4752c_5, local_t2p_l4540_e4469d3fb5_6, local_t2p_l4541_818c96ec63_7, local_t2p_l4542_c6e8b4e3a4_8, local_t2p_l4543_46b994ae61_9, local_t2p_l4544_dbb400120f_10, local_t2p_l4545_71001a932d_11, local_t2p_l4546_84a7710207_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l4546_84a7710207_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4534_8d6302beda_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l4535_51b220a02d_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l4536_4307c96c5c_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l4537_0c399c9e35_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4538_60415644c0_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l4539_0c4fd4752c_5.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l4540_e4469d3fb5_6.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l4541_818c96ec63_7.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l4542_c6e8b4e3a4_8.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l4543_46b994ae61_9.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l4544_dbb400120f_10.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l4545_71001a932d_11.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                def value_40(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_18357_19_712d6e49b2(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_41 = capture0.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture1.get()
                        value_44 = _Cell(value_43)
                        value_45 = capture2.get()
                        value_46 = _Cell(value_45)
                        value_47 = capture3.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture4.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture5.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture6.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture7.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture8.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture9.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture10.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture11.get()
                        value_64 = _Cell(value_63)
                        return value_40(value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64)
                    return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_18357_19_712d6e49b2, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_18357_19_712d6e49b2), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_65 = _roots.keep(value_40(value_17, value_19, value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39))
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_66)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_e46c3cdeae = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_e46c3cdeae(state, local_t2p_l4599_259fbcd8ac_0, local_t2p_l4600_a1d067b384_1, local_t2p_l4601_6bf95b8773_2, local_t2p_l4602_29f46db191_3, local_t2p_l4603_0d4f88d3e9_4, local_t2p_l4604_eeb05fc779_5, local_t2p_l4605_4c25f472ba_6, local_t2p_l4606_f98f60951d_7, local_t2p_l4607_92fd681b0f_8, local_t2p_l4608_a934ad9554_9, local_t2p_l4609_b3f8ebca38_10, local_t2p_l4610_3d3381b811_11, local_t2p_l4611_036d9dce60_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_e46c3cdeae"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_e46c3cdeae, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_e46c3cdeae:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_e46c3cdeae = True
    with state._heap.frame(state, (local_t2p_l4599_259fbcd8ac_0, local_t2p_l4600_a1d067b384_1, local_t2p_l4601_6bf95b8773_2, local_t2p_l4602_29f46db191_3, local_t2p_l4603_0d4f88d3e9_4, local_t2p_l4604_eeb05fc779_5, local_t2p_l4605_4c25f472ba_6, local_t2p_l4606_f98f60951d_7, local_t2p_l4607_92fd681b0f_8, local_t2p_l4608_a934ad9554_9, local_t2p_l4609_b3f8ebca38_10, local_t2p_l4610_3d3381b811_11, local_t2p_l4611_036d9dce60_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l4611_036d9dce60_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("@t2:async:19651:19661:arrayPattern")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(2.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsDestructureFinish_39875_9482055e31(state, value_18, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l4611_036d9dce60_12.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l4599_259fbcd8ac_0.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l4600_a1d067b384_1.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l4601_6bf95b8773_2.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l4602_29f46db191_3.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l4603_0d4f88d3e9_4.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l4604_eeb05fc779_5.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l4605_4c25f472ba_6.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l4606_f98f60951d_7.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l4607_92fd681b0f_8.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l4608_a934ad9554_9.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l4609_b3f8ebca38_10.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l4610_3d3381b811_11.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return fn_boot_1_script_src_mjs_t2p_async_18357_19_dfdfe47356(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _Cell(value_48)
                        value_50 = capture1.get()
                        value_51 = _Cell(value_50)
                        value_52 = capture2.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture3.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture4.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture5.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture6.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture7.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture8.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture9.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture10.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture11.get()
                        value_71 = _Cell(value_70)
                        return value_47(value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71)
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_18357_19_dfdfe47356, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_18357_19_dfdfe47356), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_72 = _roots.keep(value_47(value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46))
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(1.0)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncLeave_14039____2c311d4235(state, value_22, value_73, value_74)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_0ef40ea69f = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_0ef40ea69f(state, local_t2p_l4894_ef1340cc76_0, local_t2p_l4895_49a31a919b_1, local_t2p_l4896_41467340ac_2, local_t2p_l4897_ff44e36c1f_3, local_t2p_l4898_f74b52ea0f_4, local_t2p_l4899_7bdbeac09d_5, local_t2p_l4900_ab49ce3fc1_6, local_t2p_l4901_addf4de9f4_7, local_t2p_l4902_4e03d7b109_8, local_t2p_l4903_551a96ada0_9, local_t2p_l4904_17f51e43d1_10, local_t2p_l4905_f1efc9a321_11, local_t2p_l4906_8fe89ddadc_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_0ef40ea69f"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_0ef40ea69f, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_0ef40ea69f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_0ef40ea69f = True
    with state._heap.frame(state, (local_t2p_l4894_ef1340cc76_0, local_t2p_l4895_49a31a919b_1, local_t2p_l4896_41467340ac_2, local_t2p_l4897_ff44e36c1f_3, local_t2p_l4898_f74b52ea0f_4, local_t2p_l4899_7bdbeac09d_5, local_t2p_l4900_ab49ce3fc1_6, local_t2p_l4901_addf4de9f4_7, local_t2p_l4902_4e03d7b109_8, local_t2p_l4903_551a96ada0_9, local_t2p_l4904_17f51e43d1_10, local_t2p_l4905_f1efc9a321_11, local_t2p_l4906_8fe89ddadc_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l4906_8fe89ddadc_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4906_8fe89ddadc_12.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l4894_ef1340cc76_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l4895_49a31a919b_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l4896_41467340ac_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l4897_ff44e36c1f_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l4898_f74b52ea0f_4.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l4899_7bdbeac09d_5.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l4900_ab49ce3fc1_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l4901_addf4de9f4_7.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l4902_4e03d7b109_8.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l4903_551a96ada0_9.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l4904_17f51e43d1_10.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l4905_f1efc9a321_11.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                def value_44(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_18357_19_a36e79bc94(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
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
                        value_67 = capture11.get()
                        value_68 = _Cell(value_67)
                        return value_44(value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68)
                    return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_18357_19_a36e79bc94, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_18357_19_a36e79bc94), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_69 = _roots.keep(value_44(value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43))
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_15, value_19, value_70)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_7513eaebd2 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_7513eaebd2(state, local_t2p_l5011_2b5bc73e3e_0, local_t2p_l5012_227c044196_1, local_t2p_l5013_7840464934_2, local_t2p_l5014_604d5779ed_3, local_t2p_l5015_6a75d70318_4, local_t2p_l5016_3a297eb75b_5, local_t2p_l5017_923756c6e0_6, local_t2p_l5018_1419546973_7, local_t2p_l5019_387df45591_8, local_t2p_l5020_62e908d2eb_9, local_t2p_l5021_f36dc9c2ca_10, local_t2p_l5022_4a32c243d8_11, local_t2p_l5023_e2c822e797_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_7513eaebd2"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_7513eaebd2, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_7513eaebd2:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_7513eaebd2 = True
    with state._heap.frame(state, (local_t2p_l5011_2b5bc73e3e_0, local_t2p_l5012_227c044196_1, local_t2p_l5013_7840464934_2, local_t2p_l5014_604d5779ed_3, local_t2p_l5015_6a75d70318_4, local_t2p_l5016_3a297eb75b_5, local_t2p_l5017_923756c6e0_6, local_t2p_l5018_1419546973_7, local_t2p_l5019_387df45591_8, local_t2p_l5020_62e908d2eb_9, local_t2p_l5021_f36dc9c2ca_10, local_t2p_l5022_4a32c243d8_11, local_t2p_l5023_e2c822e797_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5023_e2c822e797_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5023_e2c822e797_12.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l5011_2b5bc73e3e_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l5012_227c044196_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l5013_7840464934_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l5014_604d5779ed_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l5015_6a75d70318_4.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l5016_3a297eb75b_5.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l5017_923756c6e0_6.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l5018_1419546973_7.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l5019_387df45591_8.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l5020_62e908d2eb_9.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l5021_f36dc9c2ca_10.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l5022_4a32c243d8_11.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                def value_44(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_19_16b1feb414(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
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
                        value_67 = capture11.get()
                        value_68 = _Cell(value_67)
                        return value_44(value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_19_16b1feb414, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_19_16b1feb414), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_69 = _roots.keep(value_44(value_21, value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43))
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_15, value_19, value_70)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_d9ee89676a = False
def fn_boot_1_script_src_mjs_t2p_async_18357_19_d9ee89676a(state, local_t2p_l5209_6c0e5e99fb_0, local_t2p_l5210_6c56b39c76_1, local_t2p_l5211_d1f7bd4334_2, local_t2p_l5212_eaa8851bbc_3, local_t2p_l5213_125fa14925_4, local_t2p_l5214_d89732fee3_5, local_t2p_l5215_a204c4e095_6, local_t2p_l5216_b4ab44c1c1_7, local_t2p_l5217_796286b8bf_8, local_t2p_l5218_5e18980c17_9, local_t2p_l5219_5969ed0862_10, local_t2p_l5220_125982f0a9_11, local_t2p_l5221_5c98e9fd62_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_19_d9ee89676a"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_d9ee89676a, unit_a28d0c353178, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_d9ee89676a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_19_d9ee89676a = True
    with state._heap.frame(state, (local_t2p_l5209_6c0e5e99fb_0, local_t2p_l5210_6c56b39c76_1, local_t2p_l5211_d1f7bd4334_2, local_t2p_l5212_eaa8851bbc_3, local_t2p_l5213_125fa14925_4, local_t2p_l5214_d89732fee3_5, local_t2p_l5215_a204c4e095_6, local_t2p_l5216_b4ab44c1c1_7, local_t2p_l5217_796286b8bf_8, local_t2p_l5218_5e18980c17_9, local_t2p_l5219_5969ed0862_10, local_t2p_l5220_125982f0a9_11, local_t2p_l5221_5c98e9fd62_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5221_5c98e9fd62_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("entry_19024")
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l5221_5c98e9fd62_12.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_15, value_16, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l5221_5c98e9fd62_12.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l5209_6c0e5e99fb_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l5210_6c56b39c76_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l5211_d1f7bd4334_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l5212_eaa8851bbc_3.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l5213_125fa14925_4.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l5214_d89732fee3_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l5215_a204c4e095_6.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l5216_b4ab44c1c1_7.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l5217_796286b8bf_8.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l5218_5e18980c17_9.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l5219_5969ed0862_10.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l5220_125982f0a9_11.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_18357_19_31dc3ea208(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture1.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture2.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture3.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture4.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture5.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture6.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture7.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture8.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture9.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture10.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture11.get()
                        value_72 = _Cell(value_71)
                        return value_48(value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72)
                    return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_18357_19_31dc3ea208, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_18357_19_31dc3ea208), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_73 = _roots.keep(value_48(value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47))
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_74)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_7fdc281ca5 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_18_7fdc281ca5(state, local_t2p_l5386_5b32a9e919_0, local_t2p_l5387_a49ad027fc_1, local_t2p_l5388_60de08638a_2, local_t2p_l5389_ddedd06b0d_3, local_t2p_l5390_d278c46623_4, local_t2p_l5391_79fe76cb5c_5, local_t2p_l5392_2205f78db0_6, local_t2p_l5393_f2612dc4ca_7, local_t2p_l5394_ed45a0499f_8, local_t2p_l5395_08a1fa7216_9, local_t2p_l5396_bd98f7e079_10, local_t2p_l5397_63087eb68a_11, local_t2p_l5398_f9e606f104_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_18_7fdc281ca5"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_7fdc281ca5, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_7fdc281ca5:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_7fdc281ca5 = True
    with state._heap.frame(state, (local_t2p_l5386_5b32a9e919_0, local_t2p_l5387_a49ad027fc_1, local_t2p_l5388_60de08638a_2, local_t2p_l5389_ddedd06b0d_3, local_t2p_l5390_d278c46623_4, local_t2p_l5391_79fe76cb5c_5, local_t2p_l5392_2205f78db0_6, local_t2p_l5393_f2612dc4ca_7, local_t2p_l5394_ed45a0499f_8, local_t2p_l5395_08a1fa7216_9, local_t2p_l5396_bd98f7e079_10, local_t2p_l5397_63087eb68a_11, local_t2p_l5398_f9e606f104_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5398_f9e606f104_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("row_18954")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("row")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_15, value_16, value_17, value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l5398_f9e606f104_12.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l5386_5b32a9e919_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l5387_a49ad027fc_1.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l5388_60de08638a_2.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l5389_ddedd06b0d_3.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l5390_d278c46623_4.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l5391_79fe76cb5c_5.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l5392_2205f78db0_6.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l5393_f2612dc4ca_7.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l5394_ed45a0499f_8.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l5395_08a1fa7216_9.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l5396_bd98f7e079_10.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l5397_63087eb68a_11.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                def value_46(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_18_e32734b719(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_47 = capture0.get()
                        value_48 = _Cell(value_47)
                        value_49 = capture1.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture2.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture3.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture4.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture5.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture6.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture7.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture8.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture9.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture10.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture11.get()
                        value_70 = _Cell(value_69)
                        return value_46(value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70)
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_18_e32734b719, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_async_18357_18_e32734b719), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_71 = _roots.keep(value_46(value_23, value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45))
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_21, value_72)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_9624f5e7ba = False
def fn_boot_1_script_src_mjs_t2p_async_18357_18_9624f5e7ba(state, local_t2p_l5426_8d5e196352_0, local_t2p_l5427_005c8ae944_1, local_t2p_l5428_837711f2ef_2, local_t2p_l5429_4dff7f8c22_3, local_t2p_l5430_c7a7ca57e3_4, local_t2p_l5431_3624ff84ed_5, local_t2p_l5432_8223d45a5a_6, local_t2p_l5433_06f4af59c2_7, local_t2p_l5434_631fb1ef12_8, local_t2p_l5435_1666ed90bf_9, local_t2p_l5436_5ee9245b04_10, local_t2p_l5437_33e45a3b34_11, local_t2p_l5438_4e9e4f61eb_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_18_9624f5e7ba"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_9624f5e7ba, unit_8312887ac02f, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_9624f5e7ba:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_9624f5e7ba = True
    with state._heap.frame(state, (local_t2p_l5426_8d5e196352_0, local_t2p_l5427_005c8ae944_1, local_t2p_l5428_837711f2ef_2, local_t2p_l5429_4dff7f8c22_3, local_t2p_l5430_c7a7ca57e3_4, local_t2p_l5431_3624ff84ed_5, local_t2p_l5432_8223d45a5a_6, local_t2p_l5433_06f4af59c2_7, local_t2p_l5434_631fb1ef12_8, local_t2p_l5435_1666ed90bf_9, local_t2p_l5436_5ee9245b04_10, local_t2p_l5437_33e45a3b34_11, local_t2p_l5438_4e9e4f61eb_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5438_4e9e4f61eb_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5438_4e9e4f61eb_12.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("fiber_18779")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("inertia")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_15, value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l5438_4e9e4f61eb_12.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l5426_8d5e196352_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l5427_005c8ae944_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l5428_837711f2ef_2.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l5429_4dff7f8c22_3.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l5430_c7a7ca57e3_4.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l5431_3624ff84ed_5.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l5432_8223d45a5a_6.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l5433_06f4af59c2_7.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l5434_631fb1ef12_8.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l5435_1666ed90bf_9.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l5436_5ee9245b04_10.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l5437_33e45a3b34_11.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18357_18_0862a9a6d1(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture1.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture2.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture3.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture4.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture5.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture6.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture7.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture8.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture9.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture10.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture11.get()
                        value_75 = _Cell(value_74)
                        return value_51(value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75)
                    return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18357_18_0862a9a6d1, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18357_18_0862a9a6d1), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_76 = _roots.keep(value_51(value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50))
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_77)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_679dd40185 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_18_679dd40185(state, local_t2p_l5533_6373c4c49f_0, local_t2p_l5534_e693b8547c_1, local_t2p_l5535_07b0f9babc_2, local_t2p_l5536_fa15af016f_3, local_t2p_l5537_de0d8ff84b_4, local_t2p_l5538_9447dba6c7_5, local_t2p_l5539_638df6e3af_6, local_t2p_l5540_59b4d90a49_7, local_t2p_l5541_f5f1829c96_8, local_t2p_l5542_b41fa969a4_9, local_t2p_l5543_704b93c567_10, local_t2p_l5544_9e03a0bf25_11, local_t2p_l5545_b606b9f927_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_18_679dd40185"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_679dd40185, unit_a1c2deaa9dde, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_679dd40185:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_679dd40185 = True
    with state._heap.frame(state, (local_t2p_l5533_6373c4c49f_0, local_t2p_l5534_e693b8547c_1, local_t2p_l5535_07b0f9babc_2, local_t2p_l5536_fa15af016f_3, local_t2p_l5537_de0d8ff84b_4, local_t2p_l5538_9447dba6c7_5, local_t2p_l5539_638df6e3af_6, local_t2p_l5540_59b4d90a49_7, local_t2p_l5541_f5f1829c96_8, local_t2p_l5542_b41fa969a4_9, local_t2p_l5543_704b93c567_10, local_t2p_l5544_9e03a0bf25_11, local_t2p_l5545_b606b9f927_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5545_b606b9f927_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5545_b606b9f927_12.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("entry_18723")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("fiber")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_15, value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l5545_b606b9f927_12.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l5533_6373c4c49f_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l5534_e693b8547c_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l5535_07b0f9babc_2.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l5536_fa15af016f_3.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l5537_de0d8ff84b_4.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l5538_9447dba6c7_5.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l5539_638df6e3af_6.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l5540_59b4d90a49_7.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l5541_f5f1829c96_8.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l5542_b41fa969a4_9.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l5543_704b93c567_10.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l5544_9e03a0bf25_11.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                def value_51(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18357_18_7ea7fcc625(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_52 = capture0.get()
                        value_53 = _Cell(value_52)
                        value_54 = capture1.get()
                        value_55 = _Cell(value_54)
                        value_56 = capture2.get()
                        value_57 = _Cell(value_56)
                        value_58 = capture3.get()
                        value_59 = _Cell(value_58)
                        value_60 = capture4.get()
                        value_61 = _Cell(value_60)
                        value_62 = capture5.get()
                        value_63 = _Cell(value_62)
                        value_64 = capture6.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture7.get()
                        value_67 = _Cell(value_66)
                        value_68 = capture8.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture9.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture10.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture11.get()
                        value_75 = _Cell(value_74)
                        return value_51(value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73, value_75)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18357_18_7ea7fcc625, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18357_18_7ea7fcc625), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_76 = _roots.keep(value_51(value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50))
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_26, value_77)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_f71730c84f = False
def fn_boot_1_script_src_mjs_t2p_async_18357_18_f71730c84f(state, local_t2p_l5559_20862c0365_0, local_t2p_l5560_71c1c8b707_1, local_t2p_l5561_1b3cf8aa69_2, local_t2p_l5562_dc1dc8c75a_3, local_t2p_l5563_8bfd7b2961_4, local_t2p_l5564_e465025f9b_5, local_t2p_l5565_e035041482_6, local_t2p_l5566_ede7b839e1_7, local_t2p_l5567_c776d644f0_8, local_t2p_l5568_ab9beed79d_9, local_t2p_l5569_3a6cd518e0_10, local_t2p_l5570_ad957108f7_11, local_t2p_l5571_5f7cb37e49_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_18_f71730c84f"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_f71730c84f, unit_8312887ac02f, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_f71730c84f:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_0 as unit_8312887ac02f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_f71730c84f = True
    with state._heap.frame(state, (local_t2p_l5559_20862c0365_0, local_t2p_l5560_71c1c8b707_1, local_t2p_l5561_1b3cf8aa69_2, local_t2p_l5562_dc1dc8c75a_3, local_t2p_l5563_8bfd7b2961_4, local_t2p_l5564_e465025f9b_5, local_t2p_l5565_e035041482_6, local_t2p_l5566_ede7b839e1_7, local_t2p_l5567_c776d644f0_8, local_t2p_l5568_ab9beed79d_9, local_t2p_l5569_3a6cd518e0_10, local_t2p_l5570_ad957108f7_11, local_t2p_l5571_5f7cb37e49_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5571_5f7cb37e49_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_17)
                if value_18:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l5571_5f7cb37e49_12.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l5559_20862c0365_0.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l5560_71c1c8b707_1.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l5561_1b3cf8aa69_2.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l5562_dc1dc8c75a_3.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l5563_8bfd7b2961_4.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l5564_e465025f9b_5.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l5565_e035041482_6.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l5566_ede7b839e1_7.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l5567_c776d644f0_8.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l5568_ab9beed79d_9.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l5569_3a6cd518e0_10.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l5570_ad957108f7_11.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        def value_45(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                            def invoke(argument12):
                                return unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18357_18_bf804bb8ff(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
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
                                value_68 = capture11.get()
                                value_69 = _Cell(value_68)
                                return value_45(value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69)
                            return _Function(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18357_18_bf804bb8ff, invoke, clone, state._function_code(unit_8312887ac02f.fn_boot_1_script_src_mjs_t2p_async_18357_18_bf804bb8ff), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                        value_70 = _roots.keep(value_45(value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40, value_42, value_44))
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_20, value_71)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_73 = local_t2p_l5571_5f7cb37e49_12.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = local_t2p_l5559_20862c0365_0.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l5560_71c1c8b707_1.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l5561_1b3cf8aa69_2.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l5562_dc1dc8c75a_3.get()
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = local_t2p_l5563_8bfd7b2961_4.get()
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l5564_e465025f9b_5.get()
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l5565_e035041482_6.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l5566_ede7b839e1_7.get()
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l5567_c776d644f0_8.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = local_t2p_l5568_ab9beed79d_9.get()
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = local_t2p_l5569_3a6cd518e0_10.get()
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = local_t2p_l5570_ad957108f7_11.get()
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        def value_99(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                            def invoke(argument12):
                                return fn_boot_1_script_src_mjs_t2p_async_18357_18_679dd40185(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                            def clone():
                                value_100 = capture0.get()
                                value_101 = _Cell(value_100)
                                value_102 = capture1.get()
                                value_103 = _Cell(value_102)
                                value_104 = capture2.get()
                                value_105 = _Cell(value_104)
                                value_106 = capture3.get()
                                value_107 = _Cell(value_106)
                                value_108 = capture4.get()
                                value_109 = _Cell(value_108)
                                value_110 = capture5.get()
                                value_111 = _Cell(value_110)
                                value_112 = capture6.get()
                                value_113 = _Cell(value_112)
                                value_114 = capture7.get()
                                value_115 = _Cell(value_114)
                                value_116 = capture8.get()
                                value_117 = _Cell(value_116)
                                value_118 = capture9.get()
                                value_119 = _Cell(value_118)
                                value_120 = capture10.get()
                                value_121 = _Cell(value_120)
                                value_122 = capture11.get()
                                value_123 = _Cell(value_122)
                                return value_99(value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123)
                            return _Function(fn_boot_1_script_src_mjs_t2p_async_18357_18_679dd40185, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_18357_18_679dd40185), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                        value_124 = _roots.keep(value_99(value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98))
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_74, value_125)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_96685a5bd2 = False
def fn_boot_1_script_src_mjs_t2p_async_18357_18_96685a5bd2(state, local_t2p_l5820_02d32e081a_0, local_t2p_l5821_bd232b2ed3_1, local_t2p_l5822_aadebae360_2, local_t2p_l5823_b658080f79_3, local_t2p_l5824_36b44df07d_4, local_t2p_l5825_46fb9f0040_5, local_t2p_l5826_6f1f34fad7_6, local_t2p_l5827_4b78e9688a_7, local_t2p_l5828_f2a03b68b7_8, local_t2p_l5829_e3c910705c_9, local_t2p_l5830_ee36f742b8_10, local_t2p_l5831_f3e7e7b334_11, local_t2p_l5832_782c15dc97_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_18_96685a5bd2"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_96685a5bd2, unit_a1c2deaa9dde, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_96685a5bd2:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_1 as unit_a1c2deaa9dde
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_96685a5bd2 = True
    with state._heap.frame(state, (local_t2p_l5820_02d32e081a_0, local_t2p_l5821_bd232b2ed3_1, local_t2p_l5822_aadebae360_2, local_t2p_l5823_b658080f79_3, local_t2p_l5824_36b44df07d_4, local_t2p_l5825_46fb9f0040_5, local_t2p_l5826_6f1f34fad7_6, local_t2p_l5827_4b78e9688a_7, local_t2p_l5828_f2a03b68b7_8, local_t2p_l5829_e3c910705c_9, local_t2p_l5830_ee36f742b8_10, local_t2p_l5831_f3e7e7b334_11, local_t2p_l5832_782c15dc97_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5832_782c15dc97_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("failures_18594")
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l5832_782c15dc97_12.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_15, value_16, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l5832_782c15dc97_12.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l5820_02d32e081a_0.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l5821_bd232b2ed3_1.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l5822_aadebae360_2.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l5823_b658080f79_3.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l5824_36b44df07d_4.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l5825_46fb9f0040_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l5826_6f1f34fad7_6.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l5827_4b78e9688a_7.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l5828_f2a03b68b7_8.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l5829_e3c910705c_9.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l5830_ee36f742b8_10.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l5831_f3e7e7b334_11.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                def value_48(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11):
                    def invoke(argument12):
                        return unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18357_18_8e8fad1b9f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, _Cell(argument12))
                    def clone():
                        value_49 = capture0.get()
                        value_50 = _Cell(value_49)
                        value_51 = capture1.get()
                        value_52 = _Cell(value_51)
                        value_53 = capture2.get()
                        value_54 = _Cell(value_53)
                        value_55 = capture3.get()
                        value_56 = _Cell(value_55)
                        value_57 = capture4.get()
                        value_58 = _Cell(value_57)
                        value_59 = capture5.get()
                        value_60 = _Cell(value_59)
                        value_61 = capture6.get()
                        value_62 = _Cell(value_61)
                        value_63 = capture7.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture8.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture9.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture10.get()
                        value_70 = _Cell(value_69)
                        value_71 = capture11.get()
                        value_72 = _Cell(value_71)
                        return value_48(value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72)
                    return _Function(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18357_18_8e8fad1b9f, invoke, clone, state._function_code(unit_a1c2deaa9dde.fn_boot_1_script_src_mjs_t2p_async_18357_18_8e8fad1b9f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11,))
                value_73 = _roots.keep(value_48(value_25, value_27, value_29, value_31, value_33, value_35, value_37, value_39, value_41, value_43, value_45, value_47))
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_74)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_122bd9925f = False
def fn_boot_1_script_src_mjs_t2p_async_18357_18_122bd9925f(state, local_t2p_l5892_3056281db6_0, local_t2p_l5893_f80ed0bb0b_1, local_t2p_l5894_38fc37a2e6_2, local_t2p_l5895_ff2b9860dd_3, local_t2p_l5896_eb1c1e77bd_4, local_t2p_l5897_3bfe9d5c78_5, local_t2p_l5898_2ccffa6fc6_6, local_t2p_l5899_0412408fc4_7, local_t2p_l5900_d6143dad24_8, local_t2p_l5901_32269b25e1_9, local_t2p_l5902_797153a108_10, local_t2p_l5903_510894c5d4_11, local_t2p_l5904_089dcb574a_12) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_18357_18_122bd9925f"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_122bd9925f, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_122bd9925f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_18357_18_122bd9925f = True
    with state._heap.frame(state, (local_t2p_l5892_3056281db6_0, local_t2p_l5893_f80ed0bb0b_1, local_t2p_l5894_38fc37a2e6_2, local_t2p_l5895_ff2b9860dd_3, local_t2p_l5896_eb1c1e77bd_4, local_t2p_l5897_3bfe9d5c78_5, local_t2p_l5898_2ccffa6fc6_6, local_t2p_l5899_0412408fc4_7, local_t2p_l5900_d6143dad24_8, local_t2p_l5901_32269b25e1_9, local_t2p_l5902_797153a108_10, local_t2p_l5903_510894c5d4_11, local_t2p_l5904_089dcb574a_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l5904_089dcb574a_12.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5904_089dcb574a_12.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_15, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_construct_2054_f2941bc496 = False
def fn_boot_1_script_src_mjs_t2p_construct_2054_f2941bc496(state, local_t2p_l6321_0a36f6874d_0, local_t2p_l6322_7d9e8fd715_1, local_t2p_l6323_25c0f415bd_2, local_t2p_l6324_7a713fdc86_3, local_t2p_l6325_4b63c7fc54_4):
    "Generated function: fn_boot_1_script_src_mjs_t2p_construct_2054_f2941bc496"
    global _linked_fn_boot_1_script_src_mjs_t2p_construct_2054_f2941bc496, unit_c5fed1039dd5, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_construct_2054_f2941bc496:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_construct_2054_f2941bc496 = True
    with state._heap.frame(state, (local_t2p_l6321_0a36f6874d_0, local_t2p_l6322_7d9e8fd715_1, local_t2p_l6323_25c0f415bd_2, local_t2p_l6324_7a713fdc86_3, local_t2p_l6325_4b63c7fc54_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6321_0a36f6874d_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6322_7d9e8fd715_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6323_25c0f415bd_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6324_7a713fdc86_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l6325_4b63c7fc54_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_ctor_20543____155ae99d63(state, value_7, value_9, value_11, value_16, value_18)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_25025____1db262946e = False
def fn_boot_1_script_src_mjs_t2p_call_25025____1db262946e(state, local_t2p_l6341_d605abdca1_0, local_t2p_l6342_cb7b3a66cc_1, local_t2p_l6343_23a57b03e8_2, local_t2p_l6344_da172ccfe4_3, local_t2p_l6345_1fb5c5f12a_4, local_t2p_l6346_cb5b2a0dd3_5, local_t2p_l6347_4f66be51b9_6):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_25025____1db262946e"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_25025____1db262946e, unit_58ae29564c0d
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_25025____1db262946e:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        _linked_fn_boot_1_script_src_mjs_t2p_call_25025____1db262946e = True
    with state._heap.frame(state, (local_t2p_l6341_d605abdca1_0, local_t2p_l6342_cb7b3a66cc_1, local_t2p_l6343_23a57b03e8_2, local_t2p_l6344_da172ccfe4_3, local_t2p_l6345_1fb5c5f12a_4, local_t2p_l6346_cb5b2a0dd3_5, local_t2p_l6347_4f66be51b9_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l6341_d605abdca1_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6342_cb7b3a66cc_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6343_23a57b03e8_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l6347_4f66be51b9_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6344_da172ccfe4_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l6345_1fb5c5f12a_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_fn_25025____a7d0c8a1be(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_152442381a = False
def fn_boot_1_script_src_mjs_t2p_genmethod_2507_152442381a(state, local_t2p_l6484_77e93202fc_0, local_t2p_l6485_30737ed228_1, local_t2p_l6486_7bebc4b6b4_2, local_t2p_l6487_cf02ae708c_3, local_t2p_l6488_453b925a86_4, local_t2p_l6489_aed169b01d_5, local_t2p_l6490_8b7e95dee0_6, local_t2p_l6491_9ebcab9aac_7, local_t2p_l6492_d2ed868afe_8, local_t2p_l6493_2eae37dbf2_9, local_t2p_l6494_f75bec2064_10, local_t2p_l6495_b297d3fd85_11, local_t2p_l6496_9dad4dc7c3_12, local_t2p_l6497_fbc2cbeba4_13, local_t2p_l6498_5288e50974_14, local_t2p_l6499_a1772f2ae1_15, local_t2p_l6500_4da4dcbf62_16, local_t2p_l6501_d4d836b942_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_genmethod_2507_152442381a"
    global _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_152442381a, unit_75a536f41d06, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_152442381a:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_4 as unit_75a536f41d06
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_genmethod_2507_152442381a = True
    with state._heap.frame(state, (local_t2p_l6484_77e93202fc_0, local_t2p_l6485_30737ed228_1, local_t2p_l6486_7bebc4b6b4_2, local_t2p_l6487_cf02ae708c_3, local_t2p_l6488_453b925a86_4, local_t2p_l6489_aed169b01d_5, local_t2p_l6490_8b7e95dee0_6, local_t2p_l6491_9ebcab9aac_7, local_t2p_l6492_d2ed868afe_8, local_t2p_l6493_2eae37dbf2_9, local_t2p_l6494_f75bec2064_10, local_t2p_l6495_b297d3fd85_11, local_t2p_l6496_9dad4dc7c3_12, local_t2p_l6497_fbc2cbeba4_13, local_t2p_l6498_5288e50974_14, local_t2p_l6499_a1772f2ae1_15, local_t2p_l6500_4da4dcbf62_16, local_t2p_l6501_d4d836b942_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6501_d4d836b942_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("records_25096")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l6501_d4d836b942_17.get()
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
                value_27 = local_t2p_l6501_d4d836b942_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l6484_77e93202fc_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l6485_30737ed228_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l6486_7bebc4b6b4_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l6487_cf02ae708c_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l6488_453b925a86_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l6489_aed169b01d_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l6490_8b7e95dee0_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l6491_9ebcab9aac_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l6492_d2ed868afe_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l6493_2eae37dbf2_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l6494_f75bec2064_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l6495_b297d3fd85_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l6496_9dad4dc7c3_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l6497_fbc2cbeba4_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l6498_5288e50974_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l6499_a1772f2ae1_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l6500_4da4dcbf62_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_genmethod_2507_254121ebe7(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_genmethod_2507_254121ebe7, invoke, clone, state._function_code(unit_75a536f41d06.fn_boot_1_script_src_mjs_t2p_genmethod_2507_254121ebe7), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_2cf26c68e3 = False
def fn_boot_1_script_src_mjs_t2p_async_25247_25_2cf26c68e3(state, local_t2p_l6926_0bcec5f1d3_0, local_t2p_l6927_d55b06c766_1, local_t2p_l6928_002e5f64a5_2, local_t2p_l6929_916985469d_3, local_t2p_l6930_94eb40f00e_4, local_t2p_l6931_0e41ee909d_5, local_t2p_l6932_f92e1c0101_6, local_t2p_l6933_342398d4c0_7, local_t2p_l6934_8b77bc8877_8, local_t2p_l6935_88d952c5c5_9, local_t2p_l6936_46ca3a9036_10, local_t2p_l6937_b4be1474aa_11, local_t2p_l6938_3da2d68dc3_12, local_t2p_l6939_926f7b1324_13, local_t2p_l6940_73a2f333eb_14, local_t2p_l6941_0bd144af07_15, local_t2p_l6942_a77d90166b_16, local_t2p_l6943_cc4eaef3e8_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_25247_25_2cf26c68e3"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_2cf26c68e3, unit_2f7e39581062, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_2cf26c68e3:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_2cf26c68e3 = True
    with state._heap.frame(state, (local_t2p_l6926_0bcec5f1d3_0, local_t2p_l6927_d55b06c766_1, local_t2p_l6928_002e5f64a5_2, local_t2p_l6929_916985469d_3, local_t2p_l6930_94eb40f00e_4, local_t2p_l6931_0e41ee909d_5, local_t2p_l6932_f92e1c0101_6, local_t2p_l6933_342398d4c0_7, local_t2p_l6934_8b77bc8877_8, local_t2p_l6935_88d952c5c5_9, local_t2p_l6936_46ca3a9036_10, local_t2p_l6937_b4be1474aa_11, local_t2p_l6938_3da2d68dc3_12, local_t2p_l6939_926f7b1324_13, local_t2p_l6940_73a2f333eb_14, local_t2p_l6941_0bd144af07_15, local_t2p_l6942_a77d90166b_16, local_t2p_l6943_cc4eaef3e8_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l6943_cc4eaef3e8_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("main_25263")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l6943_cc4eaef3e8_17.get()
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
                value_27 = local_t2p_l6943_cc4eaef3e8_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l6926_0bcec5f1d3_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l6927_d55b06c766_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l6928_002e5f64a5_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l6929_916985469d_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l6930_94eb40f00e_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l6931_0e41ee909d_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l6932_f92e1c0101_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l6933_342398d4c0_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l6934_8b77bc8877_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l6935_88d952c5c5_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l6936_46ca3a9036_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l6937_b4be1474aa_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l6938_3da2d68dc3_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l6939_926f7b1324_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l6940_73a2f333eb_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l6941_0bd144af07_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l6942_a77d90166b_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_25247_25_43ae3a781b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_25247_25_43ae3a781b, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_25247_25_43ae3a781b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_fb6f0b2a2b = False
def fn_boot_1_script_src_mjs_t2p_async_25247_25_fb6f0b2a2b(state, local_t2p_l7069_2d002f56e8_0, local_t2p_l7070_7bb1714a7d_1, local_t2p_l7071_ae2b0fa777_2, local_t2p_l7072_d52099284f_3, local_t2p_l7073_77cb380c5c_4, local_t2p_l7074_eb2fb2357b_5, local_t2p_l7075_4616c1c0b8_6, local_t2p_l7076_7f6ef483be_7, local_t2p_l7077_6168e19b1e_8, local_t2p_l7078_d22b6cb36c_9, local_t2p_l7079_0310016eca_10, local_t2p_l7080_35b2fcf8d0_11, local_t2p_l7081_fa7462367e_12, local_t2p_l7082_cc112da105_13, local_t2p_l7083_921497341c_14, local_t2p_l7084_b83fef5009_15, local_t2p_l7085_c134061273_16, local_t2p_l7086_f72483b8b5_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_25247_25_fb6f0b2a2b"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_fb6f0b2a2b, unit_37e901b13eb8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_fb6f0b2a2b:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_25247_25_fb6f0b2a2b = True
    with state._heap.frame(state, (local_t2p_l7069_2d002f56e8_0, local_t2p_l7070_7bb1714a7d_1, local_t2p_l7071_ae2b0fa777_2, local_t2p_l7072_d52099284f_3, local_t2p_l7073_77cb380c5c_4, local_t2p_l7074_eb2fb2357b_5, local_t2p_l7075_4616c1c0b8_6, local_t2p_l7076_7f6ef483be_7, local_t2p_l7077_6168e19b1e_8, local_t2p_l7078_d22b6cb36c_9, local_t2p_l7079_0310016eca_10, local_t2p_l7080_35b2fcf8d0_11, local_t2p_l7081_fa7462367e_12, local_t2p_l7082_cc112da105_13, local_t2p_l7083_921497341c_14, local_t2p_l7084_b83fef5009_15, local_t2p_l7085_c134061273_16, local_t2p_l7086_f72483b8b5_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l7086_f72483b8b5_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("main_25263")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("main")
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
                value_25 = local_t2p_l7086_f72483b8b5_17.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("packages_25268")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("packages")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_26, value_27, value_28, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l7086_f72483b8b5_17.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l7069_2d002f56e8_0.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l7070_7bb1714a7d_1.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l7071_ae2b0fa777_2.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l7072_d52099284f_3.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l7073_77cb380c5c_4.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l7074_eb2fb2357b_5.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l7075_4616c1c0b8_6.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l7076_7f6ef483be_7.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l7077_6168e19b1e_8.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l7078_d22b6cb36c_9.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l7079_0310016eca_10.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l7080_35b2fcf8d0_11.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l7081_fa7462367e_12.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l7082_cc112da105_13.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l7083_921497341c_14.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l7084_b83fef5009_15.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l7085_c134061273_16.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                def value_67(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_25247_25_f83b1b27c2(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_68 = capture0.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture1.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture2.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture3.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture4.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture5.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture6.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture7.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture8.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture9.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture10.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture11.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture12.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture13.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture14.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture15.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture16.get()
                        value_101 = _Cell(value_100)
                        return value_67(value_69, value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_25247_25_f83b1b27c2, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_25247_25_f83b1b27c2), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_102 = _roots.keep(value_67(value_34, value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66))
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_32, value_103)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_fn_27351____dfb56589bf = False
def fn_boot_1_script_src_mjs_t2p_fn_27351____dfb56589bf(state, local_t2p_l7312_970844076a_0, local_t2p_l7313_b8cc8e6036_1, local_t2p_l7314_b87d432871_2, local_t2p_l7315_ad8ff65107_3, local_t2p_l7316_64e89bc838_4, local_t2p_l7317_2cfd6e263d_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_fn_27351____dfb56589bf"
    global _linked_fn_boot_1_script_src_mjs_t2p_fn_27351____dfb56589bf, unit_232313f05355, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_fn_27351____dfb56589bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_fn_27351____dfb56589bf = True
    with state._heap.frame(state, (local_t2p_l7312_970844076a_0, local_t2p_l7313_b8cc8e6036_1, local_t2p_l7314_b87d432871_2, local_t2p_l7315_ad8ff65107_3, local_t2p_l7316_64e89bc838_4, local_t2p_l7317_2cfd6e263d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l7317_2cfd6e263d_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("id")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7313_b8cc8e6036_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_11, value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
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

_linked_fn_boot_1_script_src_mjs_t2p_call_28196____c5438540b3 = False
def fn_boot_1_script_src_mjs_t2p_call_28196____c5438540b3(state, local_t2p_l7408_6e0e2ceb1a_0, local_t2p_l7409_d63063a93f_1, local_t2p_l7410_ba7263a87d_2, local_t2p_l7411_2298fea973_3, local_t2p_l7412_ddaf004fae_4, local_t2p_l7413_1e875cf539_5, local_t2p_l7414_7590c5a8cb_6):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_28196____c5438540b3"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_28196____c5438540b3, unit_2f7e39581062
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_28196____c5438540b3:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        _linked_fn_boot_1_script_src_mjs_t2p_call_28196____c5438540b3 = True
    with state._heap.frame(state, (local_t2p_l7408_6e0e2ceb1a_0, local_t2p_l7409_d63063a93f_1, local_t2p_l7410_ba7263a87d_2, local_t2p_l7411_2298fea973_3, local_t2p_l7412_ddaf004fae_4, local_t2p_l7413_1e875cf539_5, local_t2p_l7414_7590c5a8cb_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l7408_6e0e2ceb1a_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7409_d63063a93f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7410_ba7263a87d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7414_7590c5a8cb_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7411_2298fea973_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l7412_ddaf004fae_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_fn_28196____875fa465d5(state, value_9, value_11, value_13, value_15, value_17, value_19)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28504_28_e0d243b2c5 = False
def fn_boot_1_script_src_mjs_t2p_async_28504_28_e0d243b2c5(state, local_t2p_l7776_49e386cdbb_0, local_t2p_l7777_6724bd2e7d_1, local_t2p_l7778_70f1d51c59_2, local_t2p_l7779_016b97af76_3, local_t2p_l7780_ea4d00b953_4, local_t2p_l7781_07c489332a_5, local_t2p_l7782_e62430c08d_6, local_t2p_l7783_4fdcbf1310_7, local_t2p_l7784_46d72c7400_8, local_t2p_l7785_9199fbdfd5_9, local_t2p_l7786_6e2e33abf2_10, local_t2p_l7787_08cba06262_11, local_t2p_l7788_0cca4227a8_12, local_t2p_l7789_06a610845f_13, local_t2p_l7790_25656b16f5_14, local_t2p_l7791_1df1d92810_15, local_t2p_l7792_e525df38a4_16, local_t2p_l7793_18b3b611ac_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28504_28_e0d243b2c5"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28504_28_e0d243b2c5, unit_2a1fc5025fbf, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28504_28_e0d243b2c5:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_28504_28_e0d243b2c5 = True
    with state._heap.frame(state, (local_t2p_l7776_49e386cdbb_0, local_t2p_l7777_6724bd2e7d_1, local_t2p_l7778_70f1d51c59_2, local_t2p_l7779_016b97af76_3, local_t2p_l7780_ea4d00b953_4, local_t2p_l7781_07c489332a_5, local_t2p_l7782_e62430c08d_6, local_t2p_l7783_4fdcbf1310_7, local_t2p_l7784_46d72c7400_8, local_t2p_l7785_9199fbdfd5_9, local_t2p_l7786_6e2e33abf2_10, local_t2p_l7787_08cba06262_11, local_t2p_l7788_0cca4227a8_12, local_t2p_l7789_06a610845f_13, local_t2p_l7790_25656b16f5_14, local_t2p_l7791_1df1d92810_15, local_t2p_l7792_e525df38a4_16, local_t2p_l7793_18b3b611ac_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l7793_18b3b611ac_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("deps_28551")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l7793_18b3b611ac_17.get()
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
                value_27 = local_t2p_l7793_18b3b611ac_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l7776_49e386cdbb_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l7777_6724bd2e7d_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l7778_70f1d51c59_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l7779_016b97af76_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l7780_ea4d00b953_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l7781_07c489332a_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l7782_e62430c08d_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l7783_4fdcbf1310_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l7784_46d72c7400_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l7785_9199fbdfd5_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l7786_6e2e33abf2_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l7787_08cba06262_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l7788_0cca4227a8_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l7789_06a610845f_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l7790_25656b16f5_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l7791_1df1d92810_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l7792_e525df38a4_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_28504_28_6e540d92ad(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_28504_28_6e540d92ad, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_28504_28_6e540d92ad), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28846_30_442e0fbaec = False
def fn_boot_1_script_src_mjs_t2p_async_28846_30_442e0fbaec(state, local_t2p_l7950_8049cf60d5_0, local_t2p_l7951_e51704fb56_1, local_t2p_l7952_cacfc82b09_2, local_t2p_l7953_4564c29450_3, local_t2p_l7954_fe5a82550a_4, local_t2p_l7955_8aedf30841_5, local_t2p_l7956_577e4246f6_6, local_t2p_l7957_bfd9246e2c_7, local_t2p_l7958_3080726ecd_8, local_t2p_l7959_ec2f6063ae_9, local_t2p_l7960_0512393665_10, local_t2p_l7961_a24b000935_11, local_t2p_l7962_f1a8e34287_12, local_t2p_l7963_0ae29a4b4b_13, local_t2p_l7964_f905f4f808_14, local_t2p_l7965_8b1a52d4dc_15, local_t2p_l7966_297c01ee3b_16, local_t2p_l7967_9374922dd9_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28846_30_442e0fbaec"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28846_30_442e0fbaec, unit_2f7e39581062, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28846_30_442e0fbaec:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_3 as unit_2f7e39581062
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_28846_30_442e0fbaec = True
    with state._heap.frame(state, (local_t2p_l7950_8049cf60d5_0, local_t2p_l7951_e51704fb56_1, local_t2p_l7952_cacfc82b09_2, local_t2p_l7953_4564c29450_3, local_t2p_l7954_fe5a82550a_4, local_t2p_l7955_8aedf30841_5, local_t2p_l7956_577e4246f6_6, local_t2p_l7957_bfd9246e2c_7, local_t2p_l7958_3080726ecd_8, local_t2p_l7959_ec2f6063ae_9, local_t2p_l7960_0512393665_10, local_t2p_l7961_a24b000935_11, local_t2p_l7962_f1a8e34287_12, local_t2p_l7963_0ae29a4b4b_13, local_t2p_l7964_f905f4f808_14, local_t2p_l7965_8b1a52d4dc_15, local_t2p_l7966_297c01ee3b_16, local_t2p_l7967_9374922dd9_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l7967_9374922dd9_17.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("reloadTargets")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l7968_4d52f512f2_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l7968_4d52f512f2_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l7968_4d52f512f2_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = "delete"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_27, value_30)
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l7969_c221ac033f_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l7969_c221ac033f_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l7968_4d52f512f2_24
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l7969_c221ac033f_31
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_34, value_36)
                        _stmt_stack[-1].append(value_37)
                        local_t2p_l7970_929031bd6a_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l7970_929031bd6a_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = local_t2p_l7970_929031bd6a_37
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l7968_4d52f512f2_24
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l7969_c221ac033f_31
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_45 = local_t2p_l7967_9374922dd9_17.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell("id_28870")
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_46, value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _roots.keep(_Vector([value_49], 1))
                            local_t2p_l7971_ec3bdb1dc9_50 = _roots.bind(_Cell(value_50))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_52 = _roots.keep(local_t2p_l7971_ec3bdb1dc9_50)
                        value_53 = value_52
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_40, value_42, value_44, value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = value_55
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l7967_9374922dd9_17.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l7950_8049cf60d5_0.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l7951_e51704fb56_1.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l7952_cacfc82b09_2.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l7953_4564c29450_3.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l7954_fe5a82550a_4.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l7955_8aedf30841_5.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l7956_577e4246f6_6.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l7957_bfd9246e2c_7.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l7958_3080726ecd_8.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l7959_ec2f6063ae_9.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l7960_0512393665_10.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l7961_a24b000935_11.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l7962_f1a8e34287_12.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l7963_0ae29a4b4b_13.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l7964_f905f4f808_14.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l7965_8b1a52d4dc_15.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l7966_297c01ee3b_16.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                def value_93(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_28846_28_24edb6697e(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_94 = capture0.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture1.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture2.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture3.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture4.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture5.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture6.get()
                        value_107 = _Cell(value_106)
                        value_108 = capture7.get()
                        value_109 = _Cell(value_108)
                        value_110 = capture8.get()
                        value_111 = _Cell(value_110)
                        value_112 = capture9.get()
                        value_113 = _Cell(value_112)
                        value_114 = capture10.get()
                        value_115 = _Cell(value_114)
                        value_116 = capture11.get()
                        value_117 = _Cell(value_116)
                        value_118 = capture12.get()
                        value_119 = _Cell(value_118)
                        value_120 = capture13.get()
                        value_121 = _Cell(value_120)
                        value_122 = capture14.get()
                        value_123 = _Cell(value_122)
                        value_124 = capture15.get()
                        value_125 = _Cell(value_124)
                        value_126 = capture16.get()
                        value_127 = _Cell(value_126)
                        return value_93(value_95, value_97, value_99, value_101, value_103, value_105, value_107, value_109, value_111, value_113, value_115, value_117, value_119, value_121, value_123, value_125, value_127)
                    return _Function(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_28846_28_24edb6697e, invoke, clone, state._function_code(unit_2f7e39581062.fn_boot_1_script_src_mjs_t2p_async_28846_28_24edb6697e), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_128 = _roots.keep(value_93(value_60, value_62, value_64, value_66, value_68, value_70, value_72, value_74, value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92))
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_58, value_129)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_a2511ea275 = False
def fn_boot_1_script_src_mjs_t2p_async_28846_29_a2511ea275(state, local_t2p_l8224_a4d59a729f_0, local_t2p_l8225_7da633bb74_1, local_t2p_l8226_0d2bd2c82c_2, local_t2p_l8227_fe6fb0eaec_3, local_t2p_l8228_4c9bf988ac_4, local_t2p_l8229_b4ec925d88_5, local_t2p_l8230_d895b2dd0f_6, local_t2p_l8231_ae37117f1c_7, local_t2p_l8232_4097c1f7a1_8, local_t2p_l8233_1e3b503cdd_9, local_t2p_l8234_df655cf503_10, local_t2p_l8235_d5ba41557c_11, local_t2p_l8236_c875fe204b_12, local_t2p_l8237_f5933bda89_13, local_t2p_l8238_39977167b5_14, local_t2p_l8239_f1d10d13de_15, local_t2p_l8240_abd4555eb9_16, local_t2p_l8241_6d55c73cdc_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28846_29_a2511ea275"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_a2511ea275, unit_2a1fc5025fbf, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_a2511ea275:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_a2511ea275 = True
    with state._heap.frame(state, (local_t2p_l8224_a4d59a729f_0, local_t2p_l8225_7da633bb74_1, local_t2p_l8226_0d2bd2c82c_2, local_t2p_l8227_fe6fb0eaec_3, local_t2p_l8228_4c9bf988ac_4, local_t2p_l8229_b4ec925d88_5, local_t2p_l8230_d895b2dd0f_6, local_t2p_l8231_ae37117f1c_7, local_t2p_l8232_4097c1f7a1_8, local_t2p_l8233_1e3b503cdd_9, local_t2p_l8234_df655cf503_10, local_t2p_l8235_d5ba41557c_11, local_t2p_l8236_c875fe204b_12, local_t2p_l8237_f5933bda89_13, local_t2p_l8238_39977167b5_14, local_t2p_l8239_f1d10d13de_15, local_t2p_l8240_abd4555eb9_16, local_t2p_l8241_6d55c73cdc_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        try:
                            value_19 = "not-registered"
                            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                            local_t2p_l8242_8bbb69ed67_20 = value_20
                            _roots.scopes[-1].append(local_t2p_l8242_8bbb69ed67_20)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_22 = local_t2p_l8241_6d55c73cdc_17.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = _Cell("outcome_29574")
                            _stmt_stack[-1].append(value_24)
                            value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_23, value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l8242_8bbb69ed67_20
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_26, value_28)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_30 = local_t2p_l8242_8bbb69ed67_20
                        value_31 = value_30
                    value_32 = _roots.keep(value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l8241_6d55c73cdc_17.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l8224_a4d59a729f_0.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l8225_7da633bb74_1.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l8226_0d2bd2c82c_2.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l8227_fe6fb0eaec_3.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l8228_4c9bf988ac_4.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l8229_b4ec925d88_5.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l8230_d895b2dd0f_6.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l8231_ae37117f1c_7.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l8232_4097c1f7a1_8.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l8233_1e3b503cdd_9.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l8234_df655cf503_10.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l8235_d5ba41557c_11.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l8236_c875fe204b_12.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l8237_f5933bda89_13.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l8238_39977167b5_14.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l8239_f1d10d13de_15.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l8240_abd4555eb9_16.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                def value_69(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_28846_29_7ed44d477d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_70 = capture0.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture1.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture2.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture3.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture4.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture5.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture6.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture7.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture8.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture9.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture10.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture11.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture12.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture13.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture14.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture15.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture16.get()
                        value_103 = _Cell(value_102)
                        return value_69(value_71, value_73, value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_28846_29_7ed44d477d, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_28846_29_7ed44d477d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_104 = _roots.keep(value_69(value_36, value_38, value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68))
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_34, value_105)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_ebb2ac0f23 = False
def fn_boot_1_script_src_mjs_t2p_async_28846_29_ebb2ac0f23(state, local_t2p_l8549_8c91d664a1_0, local_t2p_l8550_fe1d1046a9_1, local_t2p_l8551_0522cdc1a6_2, local_t2p_l8552_0076a31652_3, local_t2p_l8553_78b7cd115b_4, local_t2p_l8554_dd6d9089eb_5, local_t2p_l8555_9d5322d3ae_6, local_t2p_l8556_adf33a457f_7, local_t2p_l8557_af953ecad7_8, local_t2p_l8558_f8c64aa524_9, local_t2p_l8559_78b26d2e27_10, local_t2p_l8560_9c0e0261b8_11, local_t2p_l8561_2c643cedb0_12, local_t2p_l8562_3f5d0bc098_13, local_t2p_l8563_6b0636e79c_14, local_t2p_l8564_768d94ad2c_15, local_t2p_l8565_02a009a932_16, local_t2p_l8566_1c1d94160a_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_28846_29_ebb2ac0f23"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_ebb2ac0f23, unit_37e901b13eb8, unit_978244ecfe9e, unit_a28d0c353178, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_ebb2ac0f23:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_async_28846_29_ebb2ac0f23 = True
    with state._heap.frame(state, (local_t2p_l8549_8c91d664a1_0, local_t2p_l8550_fe1d1046a9_1, local_t2p_l8551_0522cdc1a6_2, local_t2p_l8552_0076a31652_3, local_t2p_l8553_78b7cd115b_4, local_t2p_l8554_dd6d9089eb_5, local_t2p_l8555_9d5322d3ae_6, local_t2p_l8556_adf33a457f_7, local_t2p_l8557_af953ecad7_8, local_t2p_l8558_f8c64aa524_9, local_t2p_l8559_78b26d2e27_10, local_t2p_l8560_9c0e0261b8_11, local_t2p_l8561_2c643cedb0_12, local_t2p_l8562_3f5d0bc098_13, local_t2p_l8563_6b0636e79c_14, local_t2p_l8564_768d94ad2c_15, local_t2p_l8565_02a009a932_16, local_t2p_l8566_1c1d94160a_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l8566_1c1d94160a_17.get()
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
                        value_24 = local_t2p_l8566_1c1d94160a_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l8549_8c91d664a1_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l8550_fe1d1046a9_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l8551_0522cdc1a6_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l8552_0076a31652_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l8553_78b7cd115b_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l8554_dd6d9089eb_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l8555_9d5322d3ae_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l8556_adf33a457f_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l8557_af953ecad7_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l8558_f8c64aa524_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l8559_78b26d2e27_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l8560_9c0e0261b8_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l8561_2c643cedb0_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l8562_3f5d0bc098_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l8563_6b0636e79c_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l8564_768d94ad2c_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l8565_02a009a932_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_28846_29_9e2f2bb888(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                            return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_28846_29_9e2f2bb888, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_28846_29_9e2f2bb888), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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
                        value_98 = local_t2p_l8566_1c1d94160a_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l8549_8c91d664a1_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l8550_fe1d1046a9_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l8551_0522cdc1a6_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l8552_0076a31652_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l8553_78b7cd115b_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l8554_dd6d9089eb_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l8555_9d5322d3ae_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l8556_adf33a457f_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l8557_af953ecad7_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l8558_f8c64aa524_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l8559_78b26d2e27_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l8560_9c0e0261b8_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l8561_2c643cedb0_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l8562_3f5d0bc098_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l8563_6b0636e79c_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l8564_768d94ad2c_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l8565_02a009a932_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_28846_29_a86ece6712(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                            return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_28846_29_a86ece6712, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_28846_29_a86ece6712), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_37c0108eec = False
def fn_boot_1_script_src_mjs_t2p_async_29268_29_37c0108eec(state, local_t2p_l8650_7821e915fb_0, local_t2p_l8651_fd53707ff4_1, local_t2p_l8652_1dfcf40b99_2, local_t2p_l8653_bd47333bbb_3, local_t2p_l8654_4c9f9c3daa_4, local_t2p_l8655_903e4facf3_5, local_t2p_l8656_fe50193ee3_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_29268_29_37c0108eec"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_37c0108eec, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_37c0108eec:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_37c0108eec = True
    with state._heap.frame(state, (local_t2p_l8650_7821e915fb_0, local_t2p_l8651_fd53707ff4_1, local_t2p_l8652_1dfcf40b99_2, local_t2p_l8653_bd47333bbb_3, local_t2p_l8654_4c9f9c3daa_4, local_t2p_l8655_903e4facf3_5, local_t2p_l8656_fe50193ee3_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8656_fe50193ee3_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l8656_fe50193ee3_6.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_9, value_13)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_c275cf10dc = False
def fn_boot_1_script_src_mjs_t2p_async_29268_29_c275cf10dc(state, local_t2p_l8804_53f21061d2_0, local_t2p_l8805_851105a60a_1, local_t2p_l8806_4100db5c43_2, local_t2p_l8807_ed7bde560c_3, local_t2p_l8808_ae61562688_4, local_t2p_l8809_78daeacd9c_5, local_t2p_l8810_51ad1517bd_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_29268_29_c275cf10dc"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_c275cf10dc, unit_37e901b13eb8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_c275cf10dc:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_29268_29_c275cf10dc = True
    with state._heap.frame(state, (local_t2p_l8804_53f21061d2_0, local_t2p_l8805_851105a60a_1, local_t2p_l8806_4100db5c43_2, local_t2p_l8807_ed7bde560c_3, local_t2p_l8808_ae61562688_4, local_t2p_l8809_78daeacd9c_5, local_t2p_l8810_51ad1517bd_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l8810_51ad1517bd_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l8804_53f21061d2_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l8805_851105a60a_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l8806_4100db5c43_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l8807_ed7bde560c_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l8808_ae61562688_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l8809_78daeacd9c_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                def value_22(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_29268_29_4655f35d5f(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_23 = capture0.get()
                        value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                        value_25 = _Cell(value_24)
                        value_26 = capture1.get()
                        value_27 = _Cell(value_26)
                        value_28 = capture2.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture3.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture4.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture5.get()
                        value_35 = _Cell(value_34)
                        return value_22(value_25, value_27, value_29, value_31, value_33, value_35)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_29268_29_4655f35d5f, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_29268_29_4655f35d5f), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_36 = _roots.keep(value_22(value_11, value_13, value_15, value_17, value_19, value_21))
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_37)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_edf7db96fb = False
def fn_boot_1_script_src_mjs_t2p_async_30394_30_edf7db96fb(state, local_t2p_l10388_222aa1981c_0, local_t2p_l10389_100a23a11c_1, local_t2p_l10390_d06e644cbd_2, local_t2p_l10391_cbc2080e0f_3, local_t2p_l10392_d00dc78fa0_4, local_t2p_l10393_0dd399d2e8_5, local_t2p_l10394_22d4c59665_6, local_t2p_l10395_37521400d4_7, local_t2p_l10396_4651d2a6c7_8, local_t2p_l10397_4b145237dc_9, local_t2p_l10398_ce2af3e115_10, local_t2p_l10399_15bfe9e827_11, local_t2p_l10400_f74c212705_12, local_t2p_l10401_cc43266b27_13, local_t2p_l10402_b8098d392a_14, local_t2p_l10403_dd2f040a5b_15, local_t2p_l10404_c0483294ba_16, local_t2p_l10405_c358231cd5_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_30394_30_edf7db96fb"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_edf7db96fb, unit_a28d0c353178, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_edf7db96fb:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_async_30394_30_edf7db96fb = True
    with state._heap.frame(state, (local_t2p_l10388_222aa1981c_0, local_t2p_l10389_100a23a11c_1, local_t2p_l10390_d06e644cbd_2, local_t2p_l10391_cbc2080e0f_3, local_t2p_l10392_d00dc78fa0_4, local_t2p_l10393_0dd399d2e8_5, local_t2p_l10394_22d4c59665_6, local_t2p_l10395_37521400d4_7, local_t2p_l10396_4651d2a6c7_8, local_t2p_l10397_4b145237dc_9, local_t2p_l10398_ce2af3e115_10, local_t2p_l10399_15bfe9e827_11, local_t2p_l10400_f74c212705_12, local_t2p_l10401_cc43266b27_13, local_t2p_l10402_b8098d392a_14, local_t2p_l10403_dd2f040a5b_15, local_t2p_l10404_c0483294ba_16, local_t2p_l10405_c358231cd5_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10405_c358231cd5_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l10405_c358231cd5_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("@t2:async:30409:30412:parameterInput")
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
                value_27 = local_t2p_l10405_c358231cd5_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l10388_222aa1981c_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l10389_100a23a11c_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l10390_d06e644cbd_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l10391_cbc2080e0f_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l10392_d00dc78fa0_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l10393_0dd399d2e8_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l10394_22d4c59665_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l10395_37521400d4_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l10396_4651d2a6c7_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l10397_4b145237dc_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l10398_ce2af3e115_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l10399_15bfe9e827_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l10400_f74c212705_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l10401_cc43266b27_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l10402_b8098d392a_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l10403_dd2f040a5b_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l10404_c0483294ba_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_30394_30_de0658152f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_30394_30_de0658152f, invoke, clone, state._function_code(unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_async_30394_30_de0658152f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_method_3_de5ab1e231 = False
def fn_boot_1_script_src_mjs_t2p_async_method_3_de5ab1e231(state, local_t2p_l10406_02e259d711_0, local_t2p_l10407_6fd7b3f2a8_1, local_t2p_l10408_ed0d9dc26c_2, local_t2p_l10409_4ba10ebdfd_3, local_t2p_l10410_6ee3a07730_4, local_t2p_l10411_4c44d386e7_5, local_t2p_l10412_5f43685bd9_6, local_t2p_l10413_e02c12ac4a_7, local_t2p_l10414_31c774f799_8, local_t2p_l10415_077874bbf4_9, local_t2p_l10416_5f695f13c1_10, local_t2p_l10417_14b2db633b_11, local_t2p_l10418_ec4ad75681_12, local_t2p_l10419_5a3491dcdd_13, local_t2p_l10420_e6ff0cb48c_14, local_t2p_l10421_701c3cd68c_15, local_t2p_l10422_6df1682e16_16, local_t2p_l10423_f90c00af34_17, local_t2p_l10424_3e78e14657_18):
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_method_3_de5ab1e231"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_method_3_de5ab1e231, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_method_3_de5ab1e231:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_async_method_3_de5ab1e231 = True
    with state._heap.frame(state, (local_t2p_l10406_02e259d711_0, local_t2p_l10407_6fd7b3f2a8_1, local_t2p_l10408_ed0d9dc26c_2, local_t2p_l10409_4ba10ebdfd_3, local_t2p_l10410_6ee3a07730_4, local_t2p_l10411_4c44d386e7_5, local_t2p_l10412_5f43685bd9_6, local_t2p_l10413_e02c12ac4a_7, local_t2p_l10414_31c774f799_8, local_t2p_l10415_077874bbf4_9, local_t2p_l10416_5f695f13c1_10, local_t2p_l10417_14b2db633b_11, local_t2p_l10418_ec4ad75681_12, local_t2p_l10419_5a3491dcdd_13, local_t2p_l10420_e6ff0cb48c_14, local_t2p_l10421_701c3cd68c_15, local_t2p_l10422_6df1682e16_16, local_t2p_l10423_f90c00af34_17, local_t2p_l10424_3e78e14657_18,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l10423_f90c00af34_17.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l10424_3e78e14657_18.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l10425_848d5c9601_24 = value_24
                _roots.scopes[-1].append(local_t2p_l10425_848d5c9601_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                            value_28 = local_t2p_l10425_848d5c9601_24
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("@t2:async:30409:30412:parameterInput")
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l10424_3e78e14657_18.get()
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
                            value_37 = local_t2p_l10425_848d5c9601_24
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("@t2:async:30413:30420:parameterInput")
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l10424_3e78e14657_18.get()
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
                            value_46 = local_t2p_l10425_848d5c9601_24
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell("@t2:async:30421:30436:parameterInput")
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l10424_3e78e14657_18.get()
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
                            value_55 = local_t2p_l10425_848d5c9601_24
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell("row_30409")
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell("row")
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
                            value_61 = local_t2p_l10425_848d5c9601_24
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell("open_30413")
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell("open")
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
                            value_67 = local_t2p_l10425_848d5c9601_24
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell("visited_30421")
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell("visited")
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
                            value_73 = local_t2p_l10425_848d5c9601_24
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = local_t2p_l10406_02e259d711_0.get()
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = local_t2p_l10407_6fd7b3f2a8_1.get()
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = local_t2p_l10408_ed0d9dc26c_2.get()
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = local_t2p_l10409_4ba10ebdfd_3.get()
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = local_t2p_l10410_6ee3a07730_4.get()
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l10411_4c44d386e7_5.get()
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l10412_5f43685bd9_6.get()
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l10413_e02c12ac4a_7.get()
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l10414_31c774f799_8.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = local_t2p_l10415_077874bbf4_9.get()
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l10416_5f695f13c1_10.get()
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = local_t2p_l10417_14b2db633b_11.get()
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = local_t2p_l10418_ec4ad75681_12.get()
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = local_t2p_l10419_5a3491dcdd_13.get()
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l10420_e6ff0cb48c_14.get()
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l10421_701c3cd68c_15.get()
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l10422_6df1682e16_16.get()
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            def value_109(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                                def invoke(argument17):
                                    return fn_boot_1_script_src_mjs_t2p_async_30394_30_edf7db96fb(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                                return _Function(fn_boot_1_script_src_mjs_t2p_async_30394_30_edf7db96fb, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_30394_30_edf7db96fb), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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
                                local_t2p_l10426_509dc4bf1b_146 = _roots.bind(_Cell(value_27.value))
                                _stmt_stack.append([])
                                try:
                                    value_148 = local_t2p_l10425_848d5c9601_24
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = local_t2p_l10426_509dc4bf1b_146.get()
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
                                    value_153 = local_t2p_l10425_848d5c9601_24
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

_linked_fn_boot_1_script_src_mjs_t2p_async_31229_31_07a0b14121 = False
def fn_boot_1_script_src_mjs_t2p_async_31229_31_07a0b14121(state, local_t2p_l10427_8bea8a8736_0, local_t2p_l10428_93b826fedc_1, local_t2p_l10429_d9875622af_2, local_t2p_l10430_29e97db412_3, local_t2p_l10431_d7da1daef8_4, local_t2p_l10432_d85bbf9dbf_5, local_t2p_l10433_dd24081c9d_6, local_t2p_l10434_446a428019_7, local_t2p_l10435_8b146248e8_8, local_t2p_l10436_0fd0454e95_9, local_t2p_l10437_5bddddbb0f_10, local_t2p_l10438_9801f83fdf_11, local_t2p_l10439_de79d802e3_12, local_t2p_l10440_f0a247f8f1_13, local_t2p_l10441_59aad3ba4e_14, local_t2p_l10442_fb253ba99b_15, local_t2p_l10443_9580d2c07c_16, local_t2p_l10444_2aa8107aae_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_31229_31_07a0b14121"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_31229_31_07a0b14121, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_31229_31_07a0b14121:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_31229_31_07a0b14121 = True
    with state._heap.frame(state, (local_t2p_l10427_8bea8a8736_0, local_t2p_l10428_93b826fedc_1, local_t2p_l10429_d9875622af_2, local_t2p_l10430_29e97db412_3, local_t2p_l10431_d7da1daef8_4, local_t2p_l10432_d85bbf9dbf_5, local_t2p_l10433_dd24081c9d_6, local_t2p_l10434_446a428019_7, local_t2p_l10435_8b146248e8_8, local_t2p_l10436_0fd0454e95_9, local_t2p_l10437_5bddddbb0f_10, local_t2p_l10438_9801f83fdf_11, local_t2p_l10439_de79d802e3_12, local_t2p_l10440_f0a247f8f1_13, local_t2p_l10441_59aad3ba4e_14, local_t2p_l10442_fb253ba99b_15, local_t2p_l10443_9580d2c07c_16, local_t2p_l10444_2aa8107aae_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10444_2aa8107aae_17.get()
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

_linked_fn_boot_1_script_src_mjs_t2p_async_31229_31_664f686af5 = False
def fn_boot_1_script_src_mjs_t2p_async_31229_31_664f686af5(state, local_t2p_l10668_6acc2133ad_0, local_t2p_l10669_33dff0d179_1, local_t2p_l10670_ad843b73e6_2, local_t2p_l10671_72b808990c_3, local_t2p_l10672_87babeadeb_4, local_t2p_l10673_2b27fce0a8_5, local_t2p_l10674_b8d4d73ebb_6, local_t2p_l10675_a1181ece88_7, local_t2p_l10676_b28bedf111_8, local_t2p_l10677_6cd7a90458_9, local_t2p_l10678_33c2916a6f_10, local_t2p_l10679_d114a26620_11, local_t2p_l10680_b04fa71a65_12, local_t2p_l10681_d864143878_13, local_t2p_l10682_4c7333bafc_14, local_t2p_l10683_725e4c97dc_15, local_t2p_l10684_745426607a_16, local_t2p_l10685_0ea0e08e12_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_31229_31_664f686af5"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_31229_31_664f686af5, unit_58ae29564c0d, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_31229_31_664f686af5:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_31229_31_664f686af5 = True
    with state._heap.frame(state, (local_t2p_l10668_6acc2133ad_0, local_t2p_l10669_33dff0d179_1, local_t2p_l10670_ad843b73e6_2, local_t2p_l10671_72b808990c_3, local_t2p_l10672_87babeadeb_4, local_t2p_l10673_2b27fce0a8_5, local_t2p_l10674_b8d4d73ebb_6, local_t2p_l10675_a1181ece88_7, local_t2p_l10676_b28bedf111_8, local_t2p_l10677_6cd7a90458_9, local_t2p_l10678_33c2916a6f_10, local_t2p_l10679_d114a26620_11, local_t2p_l10680_b04fa71a65_12, local_t2p_l10681_d864143878_13, local_t2p_l10682_4c7333bafc_14, local_t2p_l10683_725e4c97dc_15, local_t2p_l10684_745426607a_16, local_t2p_l10685_0ea0e08e12_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l10685_0ea0e08e12_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l10685_0ea0e08e12_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("@t2:async:31273:31280:parameterInput")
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
                value_27 = local_t2p_l10685_0ea0e08e12_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l10668_6acc2133ad_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l10669_33dff0d179_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l10670_ad843b73e6_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l10671_72b808990c_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l10672_87babeadeb_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l10673_2b27fce0a8_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l10674_b8d4d73ebb_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l10675_a1181ece88_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l10676_b28bedf111_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l10677_6cd7a90458_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l10678_33c2916a6f_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l10679_d114a26620_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l10680_b04fa71a65_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l10681_d864143878_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l10682_4c7333bafc_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l10683_725e4c97dc_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l10684_745426607a_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_31229_31_91ce8c8099(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_31229_31_91ce8c8099, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_31229_31_91ce8c8099), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_call_32029____c44a1ca858 = False
def fn_boot_1_script_src_mjs_t2p_call_32029____c44a1ca858(state, local_t2p_l10831_e8f7b14f69_0, local_t2p_l10832_b58fff1944_1, local_t2p_l10833_6cfb666f48_2, local_t2p_l10834_ffed60aac9_3, local_t2p_l10835_2b3570eda3_4, local_t2p_l10836_349da2ffbe_5, local_t2p_l10837_792074255f_6, local_t2p_l10838_b57b411389_7):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_32029____c44a1ca858"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_32029____c44a1ca858, unit_2a1fc5025fbf
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_32029____c44a1ca858:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        _linked_fn_boot_1_script_src_mjs_t2p_call_32029____c44a1ca858 = True
    with state._heap.frame(state, (local_t2p_l10831_e8f7b14f69_0, local_t2p_l10832_b58fff1944_1, local_t2p_l10833_6cfb666f48_2, local_t2p_l10834_ffed60aac9_3, local_t2p_l10835_2b3570eda3_4, local_t2p_l10836_349da2ffbe_5, local_t2p_l10837_792074255f_6, local_t2p_l10838_b57b411389_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l10831_e8f7b14f69_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l10832_b58fff1944_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l10833_6cfb666f48_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l10834_ffed60aac9_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l10838_b57b411389_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l10835_2b3570eda3_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l10836_349da2ffbe_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_fn_32029____d65bc737a5(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_32420____137781b9d0 = False
def fn_boot_1_script_src_mjs_t2p_call_32420____137781b9d0(state, local_t2p_l10969_f927b9b55b_0, local_t2p_l10970_1990701354_1, local_t2p_l10971_a19199d422_2, local_t2p_l10972_9ad71b7c8c_3, local_t2p_l10973_0295534820_4, local_t2p_l10974_1b2aace083_5, local_t2p_l10975_5a95fe33d1_6):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_32420____137781b9d0"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_32420____137781b9d0, unit_c5fed1039dd5, unit_dc70437d8a30
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_32420____137781b9d0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_e as unit_dc70437d8a30
        _linked_fn_boot_1_script_src_mjs_t2p_call_32420____137781b9d0 = True
    with state._heap.frame(state, (local_t2p_l10969_f927b9b55b_0, local_t2p_l10970_1990701354_1, local_t2p_l10971_a19199d422_2, local_t2p_l10972_9ad71b7c8c_3, local_t2p_l10973_0295534820_4, local_t2p_l10974_1b2aace083_5, local_t2p_l10975_5a95fe33d1_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l10969_f927b9b55b_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l10970_1990701354_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l10971_a19199d422_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l10975_5a95fe33d1_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l10972_9ad71b7c8c_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l10973_0295534820_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l10975_5a95fe33d1_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_dc70437d8a30.fn_boot_1_script_src_mjs_t2p_fn_32420____5c11159e85(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn_boot_1_script_src_mjs_t2p_call_33115____b4161dafdc = False
def fn_boot_1_script_src_mjs_t2p_call_33115____b4161dafdc(state, local_t2p_l11030_9fca7bb1ab_0, local_t2p_l11031_40f780b354_1, local_t2p_l11032_d72dbcd204_2, local_t2p_l11033_ded8274292_3, local_t2p_l11034_0421611666_4, local_t2p_l11035_88de7a28ec_5):
    "Generated function: fn_boot_1_script_src_mjs_t2p_call_33115____b4161dafdc"
    global _linked_fn_boot_1_script_src_mjs_t2p_call_33115____b4161dafdc, unit_c5fed1039dd5, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_call_33115____b4161dafdc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_call_33115____b4161dafdc = True
    with state._heap.frame(state, (local_t2p_l11030_9fca7bb1ab_0, local_t2p_l11031_40f780b354_1, local_t2p_l11032_d72dbcd204_2, local_t2p_l11033_ded8274292_3, local_t2p_l11034_0421611666_4, local_t2p_l11035_88de7a28ec_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l11030_9fca7bb1ab_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l11031_40f780b354_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l11035_88de7a28ec_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l11032_d72dbcd204_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l11033_ded8274292_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l11035_88de7a28ec_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_f68633390839.fn_boot_1_script_src_mjs_t2p_fn_33115____b71f814640(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_ea57b2238f = False
def fn_boot_1_script_src_mjs_t2p_async_33169_33_ea57b2238f(state, local_t2p_l11050_0208f6a64c_0, local_t2p_l11051_20fda4b4b6_1, local_t2p_l11052_84227bc009_2, local_t2p_l11053_c863253c3e_3, local_t2p_l11054_cbeb9b5e04_4, local_t2p_l11055_028d6148da_5, local_t2p_l11056_5d887167d1_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33169_33_ea57b2238f"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_ea57b2238f, unit_35b2ee1751ba, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_ea57b2238f:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_ea57b2238f = True
    with state._heap.frame(state, (local_t2p_l11050_0208f6a64c_0, local_t2p_l11051_20fda4b4b6_1, local_t2p_l11052_84227bc009_2, local_t2p_l11053_c863253c3e_3, local_t2p_l11054_cbeb9b5e04_4, local_t2p_l11055_028d6148da_5, local_t2p_l11056_5d887167d1_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l11056_5d887167d1_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l11056_5d887167d1_6.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("exports_33525")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_9, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l11056_5d887167d1_6.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l11050_0208f6a64c_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l11051_20fda4b4b6_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l11052_84227bc009_2.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l11053_c863253c3e_3.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l11054_cbeb9b5e04_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l11055_028d6148da_5.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                def value_30(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_33169_33_ea281d1eb0(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_31 = capture0.get()
                        value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                        value_33 = _Cell(value_32)
                        value_34 = capture1.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture2.get()
                        value_37 = _Cell(value_36)
                        value_38 = capture3.get()
                        value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                        value_40 = _Cell(value_39)
                        value_41 = capture4.get()
                        value_42 = _Cell(value_41)
                        value_43 = capture5.get()
                        value_44 = _Cell(value_43)
                        return value_30(value_33, value_35, value_37, value_40, value_42, value_44)
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_33169_33_ea281d1eb0, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_33169_33_ea281d1eb0), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_45 = _roots.keep(value_30(value_19, value_21, value_23, value_25, value_27, value_29))
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_46)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_bb4e93cc27 = False
def fn_boot_1_script_src_mjs_t2p_async_33169_33_bb4e93cc27(state, local_t2p_l11072_3d6a0ffabd_0, local_t2p_l11073_7d5abc73b6_1, local_t2p_l11074_c877d21469_2, local_t2p_l11075_b67901f9f4_3, local_t2p_l11076_66ad71453d_4, local_t2p_l11077_08be87e8da_5, local_t2p_l11078_fe0d90b79a_6) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33169_33_bb4e93cc27"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_bb4e93cc27, unit_37e901b13eb8, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_bb4e93cc27:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_f as unit_37e901b13eb8
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_33169_33_bb4e93cc27 = True
    with state._heap.frame(state, (local_t2p_l11072_3d6a0ffabd_0, local_t2p_l11073_7d5abc73b6_1, local_t2p_l11074_c877d21469_2, local_t2p_l11075_b67901f9f4_3, local_t2p_l11076_66ad71453d_4, local_t2p_l11077_08be87e8da_5, local_t2p_l11078_fe0d90b79a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l11078_fe0d90b79a_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l11078_fe0d90b79a_6.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l11072_3d6a0ffabd_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l11073_7d5abc73b6_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l11074_c877d21469_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l11075_b67901f9f4_3.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l11076_66ad71453d_4.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l11077_08be87e8da_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4, capture5):
                    def invoke(argument6):
                        return unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_33169_33_43a3420074(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6))
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _Cell(value_30)
                        value_32 = capture2.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture3.get()
                        value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                        value_36 = _Cell(value_35)
                        value_37 = capture4.get()
                        value_38 = _Cell(value_37)
                        value_39 = capture5.get()
                        value_40 = _Cell(value_39)
                        return value_26(value_29, value_31, value_33, value_36, value_38, value_40)
                    return _Function(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_33169_33_43a3420074, invoke, clone, state._function_code(unit_37e901b13eb8.fn_boot_1_script_src_mjs_t2p_async_33169_33_43a3420074), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                value_41 = _roots.keep(value_26(value_15, value_17, value_19, value_21, value_23, value_25))
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_9, value_13, value_42)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_de4fe3cec3 = False
def fn_boot_1_script_src_mjs_t2p_async_33636_33_de4fe3cec3(state, local_t2p_l11326_04aaf9d4d5_0, local_t2p_l11327_e8c94d0087_1, local_t2p_l11328_cd9c1ab8b8_2, local_t2p_l11329_20137b883d_3, local_t2p_l11330_79057dd0fe_4, local_t2p_l11331_c4ad04e863_5, local_t2p_l11332_231cf0f3aa_6, local_t2p_l11333_63ff2af8cc_7, local_t2p_l11334_ede97ffa45_8, local_t2p_l11335_4d9dda1b57_9, local_t2p_l11336_f0b9a0452d_10, local_t2p_l11337_fa600f240c_11, local_t2p_l11338_84ec8cebe6_12, local_t2p_l11339_7d14ce4309_13, local_t2p_l11340_c1ebb074c6_14, local_t2p_l11341_f41452e8f6_15, local_t2p_l11342_6fa477a007_16, local_t2p_l11343_059d7ddb0c_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33636_33_de4fe3cec3"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_de4fe3cec3, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_de4fe3cec3:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_de4fe3cec3 = True
    with state._heap.frame(state, (local_t2p_l11326_04aaf9d4d5_0, local_t2p_l11327_e8c94d0087_1, local_t2p_l11328_cd9c1ab8b8_2, local_t2p_l11329_20137b883d_3, local_t2p_l11330_79057dd0fe_4, local_t2p_l11331_c4ad04e863_5, local_t2p_l11332_231cf0f3aa_6, local_t2p_l11333_63ff2af8cc_7, local_t2p_l11334_ede97ffa45_8, local_t2p_l11335_4d9dda1b57_9, local_t2p_l11336_f0b9a0452d_10, local_t2p_l11337_fa600f240c_11, local_t2p_l11338_84ec8cebe6_12, local_t2p_l11339_7d14ce4309_13, local_t2p_l11340_c1ebb074c6_14, local_t2p_l11341_f41452e8f6_15, local_t2p_l11342_6fa477a007_16, local_t2p_l11343_059d7ddb0c_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11343_059d7ddb0c_17.get()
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_d0477c78b8 = False
def fn_boot_1_script_src_mjs_t2p_async_33636_33_d0477c78b8(state, local_t2p_l11823_0d91ea644b_0, local_t2p_l11824_43678e99ac_1, local_t2p_l11825_16d43dc705_2, local_t2p_l11826_69de6043b1_3, local_t2p_l11827_5af7c70e72_4, local_t2p_l11828_a7cd07409f_5, local_t2p_l11829_41fe2a97b8_6, local_t2p_l11830_c28a3470c7_7, local_t2p_l11831_ed913845dc_8, local_t2p_l11832_d134f4ff3a_9, local_t2p_l11833_4c5a570bd7_10, local_t2p_l11834_7624d3993c_11, local_t2p_l11835_2259c0cb25_12, local_t2p_l11836_82a8b62c62_13, local_t2p_l11837_fd74c3e8a6_14, local_t2p_l11838_a06cf1275e_15, local_t2p_l11839_28bb95638c_16, local_t2p_l11840_47cee122d0_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33636_33_d0477c78b8"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_d0477c78b8, unit_35b2ee1751ba, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_d0477c78b8:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_d0477c78b8 = True
    with state._heap.frame(state, (local_t2p_l11823_0d91ea644b_0, local_t2p_l11824_43678e99ac_1, local_t2p_l11825_16d43dc705_2, local_t2p_l11826_69de6043b1_3, local_t2p_l11827_5af7c70e72_4, local_t2p_l11828_a7cd07409f_5, local_t2p_l11829_41fe2a97b8_6, local_t2p_l11830_c28a3470c7_7, local_t2p_l11831_ed913845dc_8, local_t2p_l11832_d134f4ff3a_9, local_t2p_l11833_4c5a570bd7_10, local_t2p_l11834_7624d3993c_11, local_t2p_l11835_2259c0cb25_12, local_t2p_l11836_82a8b62c62_13, local_t2p_l11837_fd74c3e8a6_14, local_t2p_l11838_a06cf1275e_15, local_t2p_l11839_28bb95638c_16, local_t2p_l11840_47cee122d0_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11840_47cee122d0_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l11840_47cee122d0_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("existing_33715")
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
                value_30 = local_t2p_l11840_47cee122d0_17.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l11823_0d91ea644b_0.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l11824_43678e99ac_1.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l11825_16d43dc705_2.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l11826_69de6043b1_3.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l11827_5af7c70e72_4.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l11828_a7cd07409f_5.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l11829_41fe2a97b8_6.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l11830_c28a3470c7_7.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l11831_ed913845dc_8.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l11832_d134f4ff3a_9.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l11833_4c5a570bd7_10.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l11834_7624d3993c_11.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l11835_2259c0cb25_12.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l11836_82a8b62c62_13.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l11837_fd74c3e8a6_14.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l11838_a06cf1275e_15.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l11839_28bb95638c_16.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                def value_66(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_33636_33_31c810851a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_33636_33_31c810851a, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_33636_33_31c810851a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_a081bda6b5 = False
def fn_boot_1_script_src_mjs_t2p_async_33636_33_a081bda6b5(state, local_t2p_l11917_ed0717a085_0, local_t2p_l11918_4fa955f2ea_1, local_t2p_l11919_0da79ae2e4_2, local_t2p_l11920_4bf224d202_3, local_t2p_l11921_10174427df_4, local_t2p_l11922_4164f6fa6e_5, local_t2p_l11923_e029c953b3_6, local_t2p_l11924_be01e00bdf_7, local_t2p_l11925_84f575e9ae_8, local_t2p_l11926_c3bb119db6_9, local_t2p_l11927_d97b58a674_10, local_t2p_l11928_442f022170_11, local_t2p_l11929_d5b84faf25_12, local_t2p_l11930_1c2b9a4969_13, local_t2p_l11931_a1a0b0769e_14, local_t2p_l11932_bfb89b91fe_15, local_t2p_l11933_54ee6f5453_16, local_t2p_l11934_9c529769cd_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33636_33_a081bda6b5"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_a081bda6b5, unit_a28d0c353178, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_a081bda6b5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_a081bda6b5 = True
    with state._heap.frame(state, (local_t2p_l11917_ed0717a085_0, local_t2p_l11918_4fa955f2ea_1, local_t2p_l11919_0da79ae2e4_2, local_t2p_l11920_4bf224d202_3, local_t2p_l11921_10174427df_4, local_t2p_l11922_4164f6fa6e_5, local_t2p_l11923_e029c953b3_6, local_t2p_l11924_be01e00bdf_7, local_t2p_l11925_84f575e9ae_8, local_t2p_l11926_c3bb119db6_9, local_t2p_l11927_d97b58a674_10, local_t2p_l11928_442f022170_11, local_t2p_l11929_d5b84faf25_12, local_t2p_l11930_1c2b9a4969_13, local_t2p_l11931_a1a0b0769e_14, local_t2p_l11932_bfb89b91fe_15, local_t2p_l11933_54ee6f5453_16, local_t2p_l11934_9c529769cd_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l11934_9c529769cd_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("id_33680")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l11934_9c529769cd_17.get()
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
                value_27 = local_t2p_l11934_9c529769cd_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l11917_ed0717a085_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l11918_4fa955f2ea_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l11919_0da79ae2e4_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l11920_4bf224d202_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l11921_10174427df_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l11922_4164f6fa6e_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l11923_e029c953b3_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l11924_be01e00bdf_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l11925_84f575e9ae_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l11926_c3bb119db6_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l11927_d97b58a674_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l11928_442f022170_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l11929_d5b84faf25_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l11930_1c2b9a4969_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l11931_a1a0b0769e_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l11932_bfb89b91fe_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l11933_54ee6f5453_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_33636_33_e6ec77833a(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_33636_33_e6ec77833a, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_33636_33_e6ec77833a), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_d027425d37 = False
def fn_boot_1_script_src_mjs_t2p_async_33636_33_d027425d37(state, local_t2p_l12062_4732a7b3ff_0, local_t2p_l12063_d18b665a0a_1, local_t2p_l12064_58793878c5_2, local_t2p_l12065_8216728361_3, local_t2p_l12066_a8269a01b2_4, local_t2p_l12067_c4cfd50233_5, local_t2p_l12068_967f04668c_6, local_t2p_l12069_753ca3d9f2_7, local_t2p_l12070_adfced98d4_8, local_t2p_l12071_b754a89d42_9, local_t2p_l12072_18355d10cf_10, local_t2p_l12073_f4b200093e_11, local_t2p_l12074_255db018b3_12, local_t2p_l12075_f522f62f65_13, local_t2p_l12076_79125056ec_14, local_t2p_l12077_a5a8acc068_15, local_t2p_l12078_7bc6080b5c_16, local_t2p_l12079_9665034257_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_33636_33_d027425d37"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_d027425d37, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_d027425d37:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_33636_33_d027425d37 = True
    with state._heap.frame(state, (local_t2p_l12062_4732a7b3ff_0, local_t2p_l12063_d18b665a0a_1, local_t2p_l12064_58793878c5_2, local_t2p_l12065_8216728361_3, local_t2p_l12066_a8269a01b2_4, local_t2p_l12067_c4cfd50233_5, local_t2p_l12068_967f04668c_6, local_t2p_l12069_753ca3d9f2_7, local_t2p_l12070_adfced98d4_8, local_t2p_l12071_b754a89d42_9, local_t2p_l12072_18355d10cf_10, local_t2p_l12073_f4b200093e_11, local_t2p_l12074_255db018b3_12, local_t2p_l12075_f522f62f65_13, local_t2p_l12076_79125056ec_14, local_t2p_l12077_a5a8acc068_15, local_t2p_l12078_7bc6080b5c_16, local_t2p_l12079_9665034257_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12079_9665034257_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l12079_9665034257_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("@t2:async:33648:33655:parameterInput")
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
                value_27 = local_t2p_l12079_9665034257_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l12062_4732a7b3ff_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l12063_d18b665a0a_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l12064_58793878c5_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l12065_8216728361_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l12066_a8269a01b2_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l12067_c4cfd50233_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l12068_967f04668c_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l12069_753ca3d9f2_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l12070_adfced98d4_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l12071_b754a89d42_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l12072_18355d10cf_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l12073_f4b200093e_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l12074_255db018b3_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l12075_f522f62f65_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l12076_79125056ec_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l12077_a5a8acc068_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l12078_7bc6080b5c_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_33636_33_0ae3c73132(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_33636_33_0ae3c73132, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_33636_33_0ae3c73132), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_method_3_6e8c0f2116 = False
def fn_boot_1_script_src_mjs_t2p_async_method_3_6e8c0f2116(state, local_t2p_l12080_5c18f082a7_0, local_t2p_l12081_556e7bc4ac_1, local_t2p_l12082_0d8a8b1902_2, local_t2p_l12083_e8ff3cc9ef_3, local_t2p_l12084_ae0044f993_4, local_t2p_l12085_ccbb85bdf7_5, local_t2p_l12086_252429e072_6, local_t2p_l12087_c230c98132_7, local_t2p_l12088_28285f84dd_8, local_t2p_l12089_63b5f699b7_9, local_t2p_l12090_11c9138326_10, local_t2p_l12091_d1162f8e3a_11, local_t2p_l12092_37a853302f_12, local_t2p_l12093_c3421cfa0b_13, local_t2p_l12094_5b90b1b929_14, local_t2p_l12095_ce504094f3_15, local_t2p_l12096_da9b035a14_16, local_t2p_l12097_2c7038192e_17, local_t2p_l12098_d50b0d711d_18):
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_method_3_6e8c0f2116"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_method_3_6e8c0f2116, unit_a28d0c353178, unit_c5fed1039dd5
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_method_3_6e8c0f2116:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_boot_1_script_src_mjs_t2p_async_method_3_6e8c0f2116 = True
    with state._heap.frame(state, (local_t2p_l12080_5c18f082a7_0, local_t2p_l12081_556e7bc4ac_1, local_t2p_l12082_0d8a8b1902_2, local_t2p_l12083_e8ff3cc9ef_3, local_t2p_l12084_ae0044f993_4, local_t2p_l12085_ccbb85bdf7_5, local_t2p_l12086_252429e072_6, local_t2p_l12087_c230c98132_7, local_t2p_l12088_28285f84dd_8, local_t2p_l12089_63b5f699b7_9, local_t2p_l12090_11c9138326_10, local_t2p_l12091_d1162f8e3a_11, local_t2p_l12092_37a853302f_12, local_t2p_l12093_c3421cfa0b_13, local_t2p_l12094_5b90b1b929_14, local_t2p_l12095_ce504094f3_15, local_t2p_l12096_da9b035a14_16, local_t2p_l12097_2c7038192e_17, local_t2p_l12098_d50b0d711d_18,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l12097_2c7038192e_17.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l12098_d50b0d711d_18.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_21, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l12099_c77b70bf96_24 = value_24
                _roots.scopes[-1].append(local_t2p_l12099_c77b70bf96_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                            value_28 = local_t2p_l12099_c77b70bf96_24
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("@t2:async:33648:33655:parameterInput")
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l12098_d50b0d711d_18.get()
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
                            value_37 = local_t2p_l12099_c77b70bf96_24
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("@t2:async:33656:33664:parameterInput")
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l12098_d50b0d711d_18.get()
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
                            value_46 = local_t2p_l12099_c77b70bf96_24
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell("@t2:async:33665:33672:parameterInput")
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l12098_d50b0d711d_18.get()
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
                            value_55 = local_t2p_l12099_c77b70bf96_24
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell("ownerId_33648")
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
                            value_61 = local_t2p_l12099_c77b70bf96_24
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell("fileName_33656")
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell("fileName")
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
                            value_67 = local_t2p_l12099_c77b70bf96_24
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell("preload_33665")
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell("preload")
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
                            value_73 = local_t2p_l12099_c77b70bf96_24
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = local_t2p_l12080_5c18f082a7_0.get()
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = local_t2p_l12081_556e7bc4ac_1.get()
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = local_t2p_l12082_0d8a8b1902_2.get()
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = local_t2p_l12083_e8ff3cc9ef_3.get()
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = local_t2p_l12084_ae0044f993_4.get()
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l12085_ccbb85bdf7_5.get()
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l12086_252429e072_6.get()
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l12087_c230c98132_7.get()
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l12088_28285f84dd_8.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = local_t2p_l12089_63b5f699b7_9.get()
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l12090_11c9138326_10.get()
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = local_t2p_l12091_d1162f8e3a_11.get()
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = local_t2p_l12092_37a853302f_12.get()
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = local_t2p_l12093_c3421cfa0b_13.get()
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l12094_5b90b1b929_14.get()
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l12095_ce504094f3_15.get()
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l12096_da9b035a14_16.get()
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            def value_109(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                                def invoke(argument17):
                                    return fn_boot_1_script_src_mjs_t2p_async_33636_33_d027425d37(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                                return _Function(fn_boot_1_script_src_mjs_t2p_async_33636_33_d027425d37, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_33636_33_d027425d37), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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
                                local_t2p_l12100_836f150e5f_146 = _roots.bind(_Cell(value_27.value))
                                _stmt_stack.append([])
                                try:
                                    value_148 = local_t2p_l12099_c77b70bf96_24
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = local_t2p_l12100_836f150e5f_146.get()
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
                                    value_153 = local_t2p_l12099_c77b70bf96_24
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_0cc0dc0a1f = False
def fn_boot_1_script_src_mjs_t2p_async_34213_34_0cc0dc0a1f(state, local_t2p_l12314_9b2875e557_0, local_t2p_l12315_7da0e025cc_1, local_t2p_l12316_cae87df852_2, local_t2p_l12317_126e846aee_3, local_t2p_l12318_12d11c6d2e_4, local_t2p_l12319_750c2ff6f8_5, local_t2p_l12320_679615c15e_6, local_t2p_l12321_ce6a0b9e4b_7, local_t2p_l12322_1df5d4f6d7_8, local_t2p_l12323_55142d9c7c_9, local_t2p_l12324_5a205937f6_10, local_t2p_l12325_17c1d55642_11, local_t2p_l12326_b3c6c969c6_12, local_t2p_l12327_f3b52bed03_13, local_t2p_l12328_253dc3fb96_14, local_t2p_l12329_6cc710f8b1_15, local_t2p_l12330_1c92499e5c_16, local_t2p_l12331_8406576b8b_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34213_34_0cc0dc0a1f"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_0cc0dc0a1f, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_0cc0dc0a1f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_0cc0dc0a1f = True
    with state._heap.frame(state, (local_t2p_l12314_9b2875e557_0, local_t2p_l12315_7da0e025cc_1, local_t2p_l12316_cae87df852_2, local_t2p_l12317_126e846aee_3, local_t2p_l12318_12d11c6d2e_4, local_t2p_l12319_750c2ff6f8_5, local_t2p_l12320_679615c15e_6, local_t2p_l12321_ce6a0b9e4b_7, local_t2p_l12322_1df5d4f6d7_8, local_t2p_l12323_55142d9c7c_9, local_t2p_l12324_5a205937f6_10, local_t2p_l12325_17c1d55642_11, local_t2p_l12326_b3c6c969c6_12, local_t2p_l12327_f3b52bed03_13, local_t2p_l12328_253dc3fb96_14, local_t2p_l12329_6cc710f8b1_15, local_t2p_l12330_1c92499e5c_16, local_t2p_l12331_8406576b8b_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12331_8406576b8b_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l12331_8406576b8b_17.get()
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_6f9aba5282 = False
def fn_boot_1_script_src_mjs_t2p_async_34213_34_6f9aba5282(state, local_t2p_l12640_0f98d3f9e6_0, local_t2p_l12641_f1b8fbd683_1, local_t2p_l12642_5d2c407e71_2, local_t2p_l12643_8df44c30e8_3, local_t2p_l12644_59f99d8966_4, local_t2p_l12645_56c0eb60d9_5, local_t2p_l12646_6a3d18e665_6, local_t2p_l12647_1580ef30bd_7, local_t2p_l12648_698475b37d_8, local_t2p_l12649_73481683f9_9, local_t2p_l12650_8c887f364a_10, local_t2p_l12651_b18e305a91_11, local_t2p_l12652_61b75b343f_12, local_t2p_l12653_1e9ad696c3_13, local_t2p_l12654_65e08ad12a_14, local_t2p_l12655_cd53b4b949_15, local_t2p_l12656_6c61ed90c7_16, local_t2p_l12657_ca70295656_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34213_34_6f9aba5282"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_6f9aba5282, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_6f9aba5282:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_6f9aba5282 = True
    with state._heap.frame(state, (local_t2p_l12640_0f98d3f9e6_0, local_t2p_l12641_f1b8fbd683_1, local_t2p_l12642_5d2c407e71_2, local_t2p_l12643_8df44c30e8_3, local_t2p_l12644_59f99d8966_4, local_t2p_l12645_56c0eb60d9_5, local_t2p_l12646_6a3d18e665_6, local_t2p_l12647_1580ef30bd_7, local_t2p_l12648_698475b37d_8, local_t2p_l12649_73481683f9_9, local_t2p_l12650_8c887f364a_10, local_t2p_l12651_b18e305a91_11, local_t2p_l12652_61b75b343f_12, local_t2p_l12653_1e9ad696c3_13, local_t2p_l12654_65e08ad12a_14, local_t2p_l12655_cd53b4b949_15, local_t2p_l12656_6c61ed90c7_16, local_t2p_l12657_ca70295656_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12657_ca70295656_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l12657_ca70295656_17.get()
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_90734ba57c = False
def fn_boot_1_script_src_mjs_t2p_async_34213_34_90734ba57c(state, local_t2p_l12695_6f9ef38aaf_0, local_t2p_l12696_ef61355f0b_1, local_t2p_l12697_542ffa2613_2, local_t2p_l12698_6ce693ab42_3, local_t2p_l12699_1bdf550bde_4, local_t2p_l12700_a55d38f08c_5, local_t2p_l12701_0f5d13205b_6, local_t2p_l12702_fe25adef63_7, local_t2p_l12703_08cf5fa0ab_8, local_t2p_l12704_c8fd9be52e_9, local_t2p_l12705_5c761f2b10_10, local_t2p_l12706_b050e66ed2_11, local_t2p_l12707_f123097766_12, local_t2p_l12708_7eb7504341_13, local_t2p_l12709_6f6f4a23c3_14, local_t2p_l12710_c20df88def_15, local_t2p_l12711_3efa4d17de_16, local_t2p_l12712_0f2982e86d_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34213_34_90734ba57c"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_90734ba57c, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f68633390839
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_90734ba57c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_2 as unit_f68633390839
        _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_90734ba57c = True
    with state._heap.frame(state, (local_t2p_l12695_6f9ef38aaf_0, local_t2p_l12696_ef61355f0b_1, local_t2p_l12697_542ffa2613_2, local_t2p_l12698_6ce693ab42_3, local_t2p_l12699_1bdf550bde_4, local_t2p_l12700_a55d38f08c_5, local_t2p_l12701_0f5d13205b_6, local_t2p_l12702_fe25adef63_7, local_t2p_l12703_08cf5fa0ab_8, local_t2p_l12704_c8fd9be52e_9, local_t2p_l12705_5c761f2b10_10, local_t2p_l12706_b050e66ed2_11, local_t2p_l12707_f123097766_12, local_t2p_l12708_7eb7504341_13, local_t2p_l12709_6f6f4a23c3_14, local_t2p_l12710_c20df88def_15, local_t2p_l12711_3efa4d17de_16, local_t2p_l12712_0f2982e86d_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12712_0f2982e86d_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l12712_0f2982e86d_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("row_34418")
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
                value_36 = local_t2p_l12712_0f2982e86d_17.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l12695_6f9ef38aaf_0.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l12696_ef61355f0b_1.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l12697_542ffa2613_2.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l12698_6ce693ab42_3.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l12699_1bdf550bde_4.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l12700_a55d38f08c_5.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l12701_0f5d13205b_6.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l12702_fe25adef63_7.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l12703_08cf5fa0ab_8.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l12704_c8fd9be52e_9.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l12705_5c761f2b10_10.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l12706_b050e66ed2_11.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l12707_f123097766_12.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l12708_7eb7504341_13.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l12709_6f6f4a23c3_14.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l12710_c20df88def_15.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l12711_3efa4d17de_16.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                def value_72(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_34213_34_18f981873b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_34213_34_18f981873b, invoke, clone, state._function_code(unit_f68633390839.fn_boot_1_script_src_mjs_t2p_async_34213_34_18f981873b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_bce99d3552 = False
def fn_boot_1_script_src_mjs_t2p_async_34213_34_bce99d3552(state, local_t2p_l12847_90f92c0b79_0, local_t2p_l12848_b17b5b48fc_1, local_t2p_l12849_dd21de629b_2, local_t2p_l12850_0eb8355618_3, local_t2p_l12851_3e05bf8cee_4, local_t2p_l12852_7b74a91ebf_5, local_t2p_l12853_1ba76dacee_6, local_t2p_l12854_08455b087e_7, local_t2p_l12855_0e6ea2c8bd_8, local_t2p_l12856_e3966e5724_9, local_t2p_l12857_8981585ed9_10, local_t2p_l12858_6c7823a55a_11, local_t2p_l12859_e7b0d23792_12, local_t2p_l12860_4df2a6410e_13, local_t2p_l12861_108ed474d3_14, local_t2p_l12862_2fc844bafe_15, local_t2p_l12863_8705bd5768_16, local_t2p_l12864_8827edf416_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34213_34_bce99d3552"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_bce99d3552, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_eded15fa1b8d, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_bce99d3552:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_bce99d3552 = True
    with state._heap.frame(state, (local_t2p_l12847_90f92c0b79_0, local_t2p_l12848_b17b5b48fc_1, local_t2p_l12849_dd21de629b_2, local_t2p_l12850_0eb8355618_3, local_t2p_l12851_3e05bf8cee_4, local_t2p_l12852_7b74a91ebf_5, local_t2p_l12853_1ba76dacee_6, local_t2p_l12854_08455b087e_7, local_t2p_l12855_0e6ea2c8bd_8, local_t2p_l12856_e3966e5724_9, local_t2p_l12857_8981585ed9_10, local_t2p_l12858_6c7823a55a_11, local_t2p_l12859_e7b0d23792_12, local_t2p_l12860_4df2a6410e_13, local_t2p_l12861_108ed474d3_14, local_t2p_l12862_2fc844bafe_15, local_t2p_l12863_8705bd5768_16, local_t2p_l12864_8827edf416_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12864_8827edf416_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l12864_8827edf416_17.get()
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
                        local_t2p_l12865_203241dce1_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l12865_203241dce1_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l12865_203241dce1_26
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = "has"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l12866_b38f61c307_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l12866_b38f61c307_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l12865_203241dce1_26
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l12866_b38f61c307_33
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l12867_aec6ed200f_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l12867_aec6ed200f_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = local_t2p_l12867_aec6ed200f_39
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l12865_203241dce1_26
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l12866_b38f61c307_33
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_47 = local_t2p_l12864_8827edf416_17.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("id_34322")
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_48, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _roots.keep(_Vector([value_51], 1))
                            local_t2p_l12868_ba9ae2bf8b_52 = _roots.bind(_Cell(value_52))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_54 = _roots.keep(local_t2p_l12868_ba9ae2bf8b_52)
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
                value_61 = local_t2p_l12864_8827edf416_17.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l12847_90f92c0b79_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l12848_b17b5b48fc_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l12849_dd21de629b_2.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l12850_0eb8355618_3.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l12851_3e05bf8cee_4.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l12852_7b74a91ebf_5.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l12853_1ba76dacee_6.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l12854_08455b087e_7.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l12855_0e6ea2c8bd_8.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l12856_e3966e5724_9.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l12857_8981585ed9_10.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l12858_6c7823a55a_11.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l12859_e7b0d23792_12.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l12860_4df2a6410e_13.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l12861_108ed474d3_14.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l12862_2fc844bafe_15.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l12863_8705bd5768_16.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                def value_97(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_34213_34_3f63cf2628(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_34213_34_3f63cf2628, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_34213_34_3f63cf2628), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_2eafae37b6 = False
def fn_boot_1_script_src_mjs_t2p_async_34213_34_2eafae37b6(state, local_t2p_l12869_411e74d849_0, local_t2p_l12870_31bb6b5dab_1, local_t2p_l12871_6627a23202_2, local_t2p_l12872_e5a7a4ead7_3, local_t2p_l12873_33648eb7ee_4, local_t2p_l12874_3ec55c68ba_5, local_t2p_l12875_642b9fc840_6, local_t2p_l12876_e310ca3a5b_7, local_t2p_l12877_919860afb4_8, local_t2p_l12878_ea0ec777c3_9, local_t2p_l12879_a2bbbc520b_10, local_t2p_l12880_7d755a7c6c_11, local_t2p_l12881_d61839e2c0_12, local_t2p_l12882_35c426012a_13, local_t2p_l12883_f8f4c44a9a_14, local_t2p_l12884_61ff0c6911_15, local_t2p_l12885_d134ec6505_16, local_t2p_l12886_a137a1eef0_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34213_34_2eafae37b6"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_2eafae37b6, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_2eafae37b6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_2eafae37b6 = True
    with state._heap.frame(state, (local_t2p_l12869_411e74d849_0, local_t2p_l12870_31bb6b5dab_1, local_t2p_l12871_6627a23202_2, local_t2p_l12872_e5a7a4ead7_3, local_t2p_l12873_33648eb7ee_4, local_t2p_l12874_3ec55c68ba_5, local_t2p_l12875_642b9fc840_6, local_t2p_l12876_e310ca3a5b_7, local_t2p_l12877_919860afb4_8, local_t2p_l12878_ea0ec777c3_9, local_t2p_l12879_a2bbbc520b_10, local_t2p_l12880_7d755a7c6c_11, local_t2p_l12881_d61839e2c0_12, local_t2p_l12882_35c426012a_13, local_t2p_l12883_f8f4c44a9a_14, local_t2p_l12884_61ff0c6911_15, local_t2p_l12885_d134ec6505_16, local_t2p_l12886_a137a1eef0_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12886_a137a1eef0_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("id_34322")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l12886_a137a1eef0_17.get()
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
                value_27 = local_t2p_l12886_a137a1eef0_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l12869_411e74d849_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l12870_31bb6b5dab_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l12871_6627a23202_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l12872_e5a7a4ead7_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l12873_33648eb7ee_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l12874_3ec55c68ba_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l12875_642b9fc840_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l12876_e310ca3a5b_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l12877_919860afb4_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l12878_ea0ec777c3_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l12879_a2bbbc520b_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l12880_7d755a7c6c_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l12881_d61839e2c0_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l12882_35c426012a_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l12883_f8f4c44a9a_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l12884_61ff0c6911_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l12885_d134ec6505_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return fn_boot_1_script_src_mjs_t2p_async_34213_34_bce99d3552(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_34213_34_bce99d3552, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_34213_34_bce99d3552), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_660ab8fd04 = False
def fn_boot_1_script_src_mjs_t2p_async_34213_34_660ab8fd04(state, local_t2p_l12946_9ceac47163_0, local_t2p_l12947_c9d9132841_1, local_t2p_l12948_febd05d7cb_2, local_t2p_l12949_3510a1db5e_3, local_t2p_l12950_42745fd968_4, local_t2p_l12951_245af085fa_5, local_t2p_l12952_d0ff7705c9_6, local_t2p_l12953_cd0388d8c8_7, local_t2p_l12954_892e2e1425_8, local_t2p_l12955_1e175d5bb4_9, local_t2p_l12956_72bff5a7a2_10, local_t2p_l12957_86417ff2ed_11, local_t2p_l12958_d246897342_12, local_t2p_l12959_0f98737b57_13, local_t2p_l12960_91d565e99b_14, local_t2p_l12961_1df596322a_15, local_t2p_l12962_90cadb72b4_16, local_t2p_l12963_477ef15648_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_34213_34_660ab8fd04"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_660ab8fd04, unit_35b2ee1751ba, unit_978244ecfe9e, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_660ab8fd04:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_c as unit_35b2ee1751ba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_34213_34_660ab8fd04 = True
    with state._heap.frame(state, (local_t2p_l12946_9ceac47163_0, local_t2p_l12947_c9d9132841_1, local_t2p_l12948_febd05d7cb_2, local_t2p_l12949_3510a1db5e_3, local_t2p_l12950_42745fd968_4, local_t2p_l12951_245af085fa_5, local_t2p_l12952_d0ff7705c9_6, local_t2p_l12953_cd0388d8c8_7, local_t2p_l12954_892e2e1425_8, local_t2p_l12955_1e175d5bb4_9, local_t2p_l12956_72bff5a7a2_10, local_t2p_l12957_86417ff2ed_11, local_t2p_l12958_d246897342_12, local_t2p_l12959_0f98737b57_13, local_t2p_l12960_91d565e99b_14, local_t2p_l12961_1df596322a_15, local_t2p_l12962_90cadb72b4_16, local_t2p_l12963_477ef15648_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l12963_477ef15648_17.get()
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
                        value_24 = local_t2p_l12963_477ef15648_17.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l12946_9ceac47163_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = local_t2p_l12947_c9d9132841_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l12948_febd05d7cb_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l12949_3510a1db5e_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l12950_42745fd968_4.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l12951_245af085fa_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l12952_d0ff7705c9_6.get()
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l12953_cd0388d8c8_7.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = local_t2p_l12954_892e2e1425_8.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l12955_1e175d5bb4_9.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l12956_72bff5a7a2_10.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l12957_86417ff2ed_11.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l12958_d246897342_12.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = local_t2p_l12959_0f98737b57_13.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l12960_91d565e99b_14.get()
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l12961_1df596322a_15.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l12962_90cadb72b4_16.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        def value_60(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_34213_34_51a7eb7dab(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                            return _Function(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_34213_34_51a7eb7dab, invoke, clone, state._function_code(unit_35b2ee1751ba.fn_boot_1_script_src_mjs_t2p_async_34213_34_51a7eb7dab), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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
                        value_98 = local_t2p_l12963_477ef15648_17.get()
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l12946_9ceac47163_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l12947_c9d9132841_1.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l12948_febd05d7cb_2.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = local_t2p_l12949_3510a1db5e_3.get()
                        _stmt_stack[-1].append(value_106)
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = local_t2p_l12950_42745fd968_4.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = local_t2p_l12951_245af085fa_5.get()
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = local_t2p_l12952_d0ff7705c9_6.get()
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l12953_cd0388d8c8_7.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = local_t2p_l12954_892e2e1425_8.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = local_t2p_l12955_1e175d5bb4_9.get()
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = local_t2p_l12956_72bff5a7a2_10.get()
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = local_t2p_l12957_86417ff2ed_11.get()
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l12958_d246897342_12.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = local_t2p_l12959_0f98737b57_13.get()
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = local_t2p_l12960_91d565e99b_14.get()
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = local_t2p_l12961_1df596322a_15.get()
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = local_t2p_l12962_90cadb72b4_16.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        def value_134(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                            def invoke(argument17):
                                return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_34213_34_92237c08af(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                            return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_34213_34_92237c08af, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_34213_34_92237c08af), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36415_36_3874129dd6 = False
def fn_boot_1_script_src_mjs_t2p_async_36415_36_3874129dd6(state, local_t2p_l13537_79705e40d1_0, local_t2p_l13538_b772a251b8_1, local_t2p_l13539_b453e2f7dd_2, local_t2p_l13540_ce062d8394_3, local_t2p_l13541_9e73fa5e24_4) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36415_36_3874129dd6"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36415_36_3874129dd6, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36415_36_3874129dd6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_36415_36_3874129dd6 = True
    with state._heap.frame(state, (local_t2p_l13537_79705e40d1_0, local_t2p_l13538_b772a251b8_1, local_t2p_l13539_b453e2f7dd_2, local_t2p_l13540_ce062d8394_3, local_t2p_l13541_9e73fa5e24_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l13541_9e73fa5e24_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l13541_9e73fa5e24_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_7, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_961885b317 = False
def fn_boot_1_script_src_mjs_t2p_async_35927_36_961885b317(state, local_t2p_l13655_f543ae3f17_0, local_t2p_l13656_62f290e846_1, local_t2p_l13657_7c7edf41a6_2, local_t2p_l13658_de3fc94576_3, local_t2p_l13659_7c91efe936_4, local_t2p_l13660_21c5ff1913_5, local_t2p_l13661_e2f866dd34_6, local_t2p_l13662_1d56a288d5_7, local_t2p_l13663_10696efdab_8, local_t2p_l13664_93160bd6b8_9, local_t2p_l13665_c61ae3c00f_10, local_t2p_l13666_8bee33cb73_11, local_t2p_l13667_87de3625ca_12, local_t2p_l13668_82c7a7ff7a_13, local_t2p_l13669_6c3a24c080_14, local_t2p_l13670_2a4c7f4d8d_15, local_t2p_l13671_1d655d690a_16, local_t2p_l13672_39e776d0c3_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35927_36_961885b317"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_961885b317, unit_757fa30fdc3a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_961885b317:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_5 as unit_757fa30fdc3a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_boot_1_script_src_mjs_t2p_async_35927_36_961885b317 = True
    with state._heap.frame(state, (local_t2p_l13655_f543ae3f17_0, local_t2p_l13656_62f290e846_1, local_t2p_l13657_7c7edf41a6_2, local_t2p_l13658_de3fc94576_3, local_t2p_l13659_7c91efe936_4, local_t2p_l13660_21c5ff1913_5, local_t2p_l13661_e2f866dd34_6, local_t2p_l13662_1d56a288d5_7, local_t2p_l13663_10696efdab_8, local_t2p_l13664_93160bd6b8_9, local_t2p_l13665_c61ae3c00f_10, local_t2p_l13666_8bee33cb73_11, local_t2p_l13667_87de3625ca_12, local_t2p_l13668_82c7a7ff7a_13, local_t2p_l13669_6c3a24c080_14, local_t2p_l13670_2a4c7f4d8d_15, local_t2p_l13671_1d655d690a_16, local_t2p_l13672_39e776d0c3_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13672_39e776d0c3_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l13672_39e776d0c3_17.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l13673_a1f80fd1c1_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l13673_a1f80fd1c1_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l13673_a1f80fd1c1_23
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = "materialize"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l13674_d0a5d8ca50_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l13674_d0a5d8ca50_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l13673_a1f80fd1c1_23
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l13674_d0a5d8ca50_30
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l13675_8e60f0c2b8_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l13675_8e60f0c2b8_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = local_t2p_l13675_8e60f0c2b8_36
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l13673_a1f80fd1c1_23
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l13674_d0a5d8ca50_30
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_44 = local_t2p_l13672_39e776d0c3_17.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell("id_35951")
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_45, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _roots.keep(_Vector([value_48], 1))
                            local_t2p_l13676_1d8c2604cc_49 = _roots.bind(_Cell(value_49))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_51 = _roots.keep(local_t2p_l13676_1d8c2604cc_49)
                        value_52 = value_51
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = value_54
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("exports")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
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
                value_61 = local_t2p_l13672_39e776d0c3_17.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l13655_f543ae3f17_0.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l13656_62f290e846_1.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l13657_7c7edf41a6_2.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l13658_de3fc94576_3.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l13659_7c91efe936_4.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = local_t2p_l13660_21c5ff1913_5.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = local_t2p_l13661_e2f866dd34_6.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l13662_1d56a288d5_7.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l13663_10696efdab_8.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = local_t2p_l13664_93160bd6b8_9.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l13665_c61ae3c00f_10.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = local_t2p_l13666_8bee33cb73_11.get()
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = local_t2p_l13667_87de3625ca_12.get()
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l13668_82c7a7ff7a_13.get()
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = local_t2p_l13669_6c3a24c080_14.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l13670_2a4c7f4d8d_15.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = local_t2p_l13671_1d655d690a_16.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                def value_97(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_35927_36_10ea52e347(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_35927_36_10ea52e347, invoke, clone, state._function_code(unit_757fa30fdc3a.fn_boot_1_script_src_mjs_t2p_async_35927_36_10ea52e347), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35927_35_b704a25d9c = False
def fn_boot_1_script_src_mjs_t2p_async_35927_35_b704a25d9c(state, local_t2p_l13968_9db4c94643_0, local_t2p_l13969_5b95584350_1, local_t2p_l13970_81cd8b0526_2, local_t2p_l13971_edb84c428f_3, local_t2p_l13972_3099698f30_4, local_t2p_l13973_4a778cf45c_5, local_t2p_l13974_625f49bb60_6, local_t2p_l13975_084850ddc3_7, local_t2p_l13976_33f0f77d73_8, local_t2p_l13977_65062333e8_9, local_t2p_l13978_3a59d1a4d8_10, local_t2p_l13979_75cbc59db3_11, local_t2p_l13980_50e500b43d_12, local_t2p_l13981_269a42cc08_13, local_t2p_l13982_2184822ea7_14, local_t2p_l13983_674a5999a3_15, local_t2p_l13984_d0071bea6f_16, local_t2p_l13985_fe5074ec57_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35927_35_b704a25d9c"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35927_35_b704a25d9c, unit_2a1fc5025fbf, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35927_35_b704a25d9c:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_7 as unit_2a1fc5025fbf
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_35927_35_b704a25d9c = True
    with state._heap.frame(state, (local_t2p_l13968_9db4c94643_0, local_t2p_l13969_5b95584350_1, local_t2p_l13970_81cd8b0526_2, local_t2p_l13971_edb84c428f_3, local_t2p_l13972_3099698f30_4, local_t2p_l13973_4a778cf45c_5, local_t2p_l13974_625f49bb60_6, local_t2p_l13975_084850ddc3_7, local_t2p_l13976_33f0f77d73_8, local_t2p_l13977_65062333e8_9, local_t2p_l13978_3a59d1a4d8_10, local_t2p_l13979_75cbc59db3_11, local_t2p_l13980_50e500b43d_12, local_t2p_l13981_269a42cc08_13, local_t2p_l13982_2184822ea7_14, local_t2p_l13983_674a5999a3_15, local_t2p_l13984_d0071bea6f_16, local_t2p_l13985_fe5074ec57_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l13985_fe5074ec57_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("id_35951")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("id")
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
                value_25 = local_t2p_l13985_fe5074ec57_17.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("existing_35992")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("existing")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_26, value_27, value_28, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l13985_fe5074ec57_17.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("row_36075")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("row")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(False)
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
                value_37 = local_t2p_l13985_fe5074ec57_17.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l13968_9db4c94643_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l13969_5b95584350_1.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l13970_81cd8b0526_2.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l13971_edb84c428f_3.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l13972_3099698f30_4.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l13973_4a778cf45c_5.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l13974_625f49bb60_6.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l13975_084850ddc3_7.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l13976_33f0f77d73_8.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l13977_65062333e8_9.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l13978_3a59d1a4d8_10.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l13979_75cbc59db3_11.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l13980_50e500b43d_12.get()
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = local_t2p_l13981_269a42cc08_13.get()
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = local_t2p_l13982_2184822ea7_14.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = local_t2p_l13983_674a5999a3_15.get()
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l13984_d0071bea6f_16.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                def value_73(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_35927_35_2028c3aa44(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_74 = capture0.get()
                        value_75 = _Cell(value_74)
                        value_76 = capture1.get()
                        value_77 = _Cell(value_76)
                        value_78 = capture2.get()
                        value_79 = _Cell(value_78)
                        value_80 = capture3.get()
                        value_81 = _Cell(value_80)
                        value_82 = capture4.get()
                        value_83 = _Cell(value_82)
                        value_84 = capture5.get()
                        value_85 = _Cell(value_84)
                        value_86 = capture6.get()
                        value_87 = _Cell(value_86)
                        value_88 = capture7.get()
                        value_89 = _Cell(value_88)
                        value_90 = capture8.get()
                        value_91 = _Cell(value_90)
                        value_92 = capture9.get()
                        value_93 = _Cell(value_92)
                        value_94 = capture10.get()
                        value_95 = _Cell(value_94)
                        value_96 = capture11.get()
                        value_97 = _Cell(value_96)
                        value_98 = capture12.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture13.get()
                        value_101 = _Cell(value_100)
                        value_102 = capture14.get()
                        value_103 = _Cell(value_102)
                        value_104 = capture15.get()
                        value_105 = _Cell(value_104)
                        value_106 = capture16.get()
                        value_107 = _Cell(value_106)
                        return value_73(value_75, value_77, value_79, value_81, value_83, value_85, value_87, value_89, value_91, value_93, value_95, value_97, value_99, value_101, value_103, value_105, value_107)
                    return _Function(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_35927_35_2028c3aa44, invoke, clone, state._function_code(unit_2a1fc5025fbf.fn_boot_1_script_src_mjs_t2p_async_35927_35_2028c3aa44), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_108 = _roots.keep(value_73(value_40, value_42, value_44, value_46, value_48, value_50, value_52, value_54, value_56, value_58, value_60, value_62, value_64, value_66, value_68, value_70, value_72))
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_38, value_109)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_35927_35_a3bd0898ae = False
def fn_boot_1_script_src_mjs_t2p_async_35927_35_a3bd0898ae(state, local_t2p_l14004_bcd9483298_0, local_t2p_l14005_a0fd6d17ca_1, local_t2p_l14006_9f47459ff9_2, local_t2p_l14007_31f66e02ca_3, local_t2p_l14008_a8dac235d9_4, local_t2p_l14009_e18dc96cee_5, local_t2p_l14010_89e04df36e_6, local_t2p_l14011_0c3dac7ef0_7, local_t2p_l14012_28912c5529_8, local_t2p_l14013_7b3748e71e_9, local_t2p_l14014_231177bc32_10, local_t2p_l14015_86d515e82f_11, local_t2p_l14016_97e8544723_12, local_t2p_l14017_31d6f28354_13, local_t2p_l14018_ae147fd113_14, local_t2p_l14019_189cab5d69_15, local_t2p_l14020_a47ee304ff_16, local_t2p_l14021_02f3746b7f_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_35927_35_a3bd0898ae"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_35927_35_a3bd0898ae, unit_a28d0c353178, unit_eded15fa1b8d
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_35927_35_a3bd0898ae:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_d as unit_eded15fa1b8d
        _linked_fn_boot_1_script_src_mjs_t2p_async_35927_35_a3bd0898ae = True
    with state._heap.frame(state, (local_t2p_l14004_bcd9483298_0, local_t2p_l14005_a0fd6d17ca_1, local_t2p_l14006_9f47459ff9_2, local_t2p_l14007_31f66e02ca_3, local_t2p_l14008_a8dac235d9_4, local_t2p_l14009_e18dc96cee_5, local_t2p_l14010_89e04df36e_6, local_t2p_l14011_0c3dac7ef0_7, local_t2p_l14012_28912c5529_8, local_t2p_l14013_7b3748e71e_9, local_t2p_l14014_231177bc32_10, local_t2p_l14015_86d515e82f_11, local_t2p_l14016_97e8544723_12, local_t2p_l14017_31d6f28354_13, local_t2p_l14018_ae147fd113_14, local_t2p_l14019_189cab5d69_15, local_t2p_l14020_a47ee304ff_16, local_t2p_l14021_02f3746b7f_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l14021_02f3746b7f_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l14021_02f3746b7f_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("@t2:async:35934:35943:parameterInput")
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
                value_27 = local_t2p_l14021_02f3746b7f_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l14004_bcd9483298_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l14005_a0fd6d17ca_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l14006_9f47459ff9_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l14007_31f66e02ca_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l14008_a8dac235d9_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l14009_e18dc96cee_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l14010_89e04df36e_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l14011_0c3dac7ef0_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l14012_28912c5529_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l14013_7b3748e71e_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l14014_231177bc32_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l14015_86d515e82f_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l14016_97e8544723_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l14017_31d6f28354_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l14018_ae147fd113_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l14019_189cab5d69_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l14020_a47ee304ff_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_35927_35_3efa99ad0f(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_35927_35_3efa99ad0f, invoke, clone, state._function_code(unit_eded15fa1b8d.fn_boot_1_script_src_mjs_t2p_async_35927_35_3efa99ad0f), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_400be2176c = False
def fn_boot_1_script_src_mjs_t2p_async_36500_36_400be2176c(state, local_t2p_l14406_53aa94e71e_0, local_t2p_l14407_754972a211_1, local_t2p_l14408_c03f63b158_2, local_t2p_l14409_3c2a6829af_3, local_t2p_l14410_9b20c6fe73_4, local_t2p_l14411_4509dcbeaa_5, local_t2p_l14412_b76349a04f_6, local_t2p_l14413_5b55c20f91_7, local_t2p_l14414_1793d9e465_8, local_t2p_l14415_32fb70c050_9, local_t2p_l14416_8f616e8441_10, local_t2p_l14417_f61a830b67_11, local_t2p_l14418_b0ac8aac12_12, local_t2p_l14419_083b9bb2dd_13, local_t2p_l14420_13c969e79a_14, local_t2p_l14421_e28f1b1c30_15, local_t2p_l14422_2555815710_16, local_t2p_l14423_19d760d0c5_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36500_36_400be2176c"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_400be2176c, unit_58ae29564c0d, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_400be2176c:
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_8 as unit_58ae29564c0d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_36500_36_400be2176c = True
    with state._heap.frame(state, (local_t2p_l14406_53aa94e71e_0, local_t2p_l14407_754972a211_1, local_t2p_l14408_c03f63b158_2, local_t2p_l14409_3c2a6829af_3, local_t2p_l14410_9b20c6fe73_4, local_t2p_l14411_4509dcbeaa_5, local_t2p_l14412_b76349a04f_6, local_t2p_l14413_5b55c20f91_7, local_t2p_l14414_1793d9e465_8, local_t2p_l14415_32fb70c050_9, local_t2p_l14416_8f616e8441_10, local_t2p_l14417_f61a830b67_11, local_t2p_l14418_b0ac8aac12_12, local_t2p_l14419_083b9bb2dd_13, local_t2p_l14420_13c969e79a_14, local_t2p_l14421_e28f1b1c30_15, local_t2p_l14422_2555815710_16, local_t2p_l14423_19d760d0c5_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l14423_19d760d0c5_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("id_36509")
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l14423_19d760d0c5_17.get()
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
                value_27 = local_t2p_l14423_19d760d0c5_17.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l14406_53aa94e71e_0.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l14407_754972a211_1.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l14408_c03f63b158_2.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l14409_3c2a6829af_3.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l14410_9b20c6fe73_4.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l14411_4509dcbeaa_5.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l14412_b76349a04f_6.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l14413_5b55c20f91_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l14414_1793d9e465_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l14415_32fb70c050_9.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l14416_8f616e8441_10.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l14417_f61a830b67_11.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l14418_b0ac8aac12_12.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l14419_083b9bb2dd_13.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l14420_13c969e79a_14.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l14421_e28f1b1c30_15.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l14422_2555815710_16.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_36500_36_87b00fc606(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_36500_36_87b00fc606, invoke, clone, state._function_code(unit_58ae29564c0d.fn_boot_1_script_src_mjs_t2p_async_36500_36_87b00fc606), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36930_36_a786368e6d = False
def fn_boot_1_script_src_mjs_t2p_async_36930_36_a786368e6d(state, local_t2p_l14790_7cc43c6add_0, local_t2p_l14791_00ceb3b84d_1, local_t2p_l14792_46e313f237_2, local_t2p_l14793_9c8f1a6285_3, local_t2p_l14794_1d543f050c_4, local_t2p_l14795_ba4aaeee5e_5, local_t2p_l14796_889e9c3cd7_6, local_t2p_l14797_83dd7637e3_7, local_t2p_l14798_dbc7a9374e_8, local_t2p_l14799_31ec93191f_9, local_t2p_l14800_e00dc6708a_10, local_t2p_l14801_53e981b44f_11, local_t2p_l14802_198bd4a4d6_12, local_t2p_l14803_986aa5ff05_13, local_t2p_l14804_6ee8a19c0b_14, local_t2p_l14805_5557b32585_15, local_t2p_l14806_15d408af50_16, local_t2p_l14807_4f7bffc7ea_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36930_36_a786368e6d"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36930_36_a786368e6d, unit_232313f05355, unit_4546ae49b926, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36930_36_a786368e6d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_6 as unit_4546ae49b926
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_boot_1_script_src_mjs_t2p_async_36930_36_a786368e6d = True
    with state._heap.frame(state, (local_t2p_l14790_7cc43c6add_0, local_t2p_l14791_00ceb3b84d_1, local_t2p_l14792_46e313f237_2, local_t2p_l14793_9c8f1a6285_3, local_t2p_l14794_1d543f050c_4, local_t2p_l14795_ba4aaeee5e_5, local_t2p_l14796_889e9c3cd7_6, local_t2p_l14797_83dd7637e3_7, local_t2p_l14798_dbc7a9374e_8, local_t2p_l14799_31ec93191f_9, local_t2p_l14800_e00dc6708a_10, local_t2p_l14801_53e981b44f_11, local_t2p_l14802_198bd4a4d6_12, local_t2p_l14803_986aa5ff05_13, local_t2p_l14804_6ee8a19c0b_14, local_t2p_l14805_5557b32585_15, local_t2p_l14806_15d408af50_16, local_t2p_l14807_4f7bffc7ea_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l14807_4f7bffc7ea_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l14807_4f7bffc7ea_17.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("operation_36954")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                with _roots.heap.scope_context:
                    try:
                        value_28 = _Vector([], 0)
                        local_t2p_l14808_8b9af89be3_28 = _roots.bind(_Cell(value_28))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l14808_8b9af89be3_28)
                    value_31 = value_30
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("operation")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(True)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_25, value_27, value_32, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_20, value_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l14807_4f7bffc7ea_17.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l14790_7cc43c6add_0.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = local_t2p_l14791_00ceb3b84d_1.get()
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = local_t2p_l14792_46e313f237_2.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = local_t2p_l14793_9c8f1a6285_3.get()
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = local_t2p_l14794_1d543f050c_4.get()
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = local_t2p_l14795_ba4aaeee5e_5.get()
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l14796_889e9c3cd7_6.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l14797_83dd7637e3_7.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l14798_dbc7a9374e_8.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l14799_31ec93191f_9.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l14800_e00dc6708a_10.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l14801_53e981b44f_11.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l14802_198bd4a4d6_12.get()
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l14803_986aa5ff05_13.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l14804_6ee8a19c0b_14.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l14805_5557b32585_15.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = local_t2p_l14806_15d408af50_16.get()
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                def value_74(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_36930_36_c061794335(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
                    def clone():
                        value_75 = capture0.get()
                        value_76 = _Cell(value_75)
                        value_77 = capture1.get()
                        value_78 = _Cell(value_77)
                        value_79 = capture2.get()
                        value_80 = _Cell(value_79)
                        value_81 = capture3.get()
                        value_82 = _Cell(value_81)
                        value_83 = capture4.get()
                        value_84 = _Cell(value_83)
                        value_85 = capture5.get()
                        value_86 = _Cell(value_85)
                        value_87 = capture6.get()
                        value_88 = _Cell(value_87)
                        value_89 = capture7.get()
                        value_90 = _Cell(value_89)
                        value_91 = capture8.get()
                        value_92 = _Cell(value_91)
                        value_93 = capture9.get()
                        value_94 = _Cell(value_93)
                        value_95 = capture10.get()
                        value_96 = _Cell(value_95)
                        value_97 = capture11.get()
                        value_98 = _Cell(value_97)
                        value_99 = capture12.get()
                        value_100 = _Cell(value_99)
                        value_101 = capture13.get()
                        value_102 = _Cell(value_101)
                        value_103 = capture14.get()
                        value_104 = _Cell(value_103)
                        value_105 = capture15.get()
                        value_106 = _Cell(value_105)
                        value_107 = capture16.get()
                        value_108 = _Cell(value_107)
                        return value_74(value_76, value_78, value_80, value_82, value_84, value_86, value_88, value_90, value_92, value_94, value_96, value_98, value_100, value_102, value_104, value_106, value_108)
                    return _Function(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_36930_36_c061794335, invoke, clone, state._function_code(unit_4546ae49b926.fn_boot_1_script_src_mjs_t2p_async_36930_36_c061794335), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
                value_109 = _roots.keep(value_74(value_41, value_43, value_45, value_47, value_49, value_51, value_53, value_55, value_57, value_59, value_61, value_63, value_65, value_67, value_69, value_71, value_73))
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_39, value_110)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_boot_1_script_src_mjs_t2p_async_36930_36_b5b4b957dc = False
def fn_boot_1_script_src_mjs_t2p_async_36930_36_b5b4b957dc(state, local_t2p_l14809_83049c141b_0, local_t2p_l14810_fd18388bde_1, local_t2p_l14811_279180dedd_2, local_t2p_l14812_87bd25563a_3, local_t2p_l14813_6d3739107c_4, local_t2p_l14814_24b282f214_5, local_t2p_l14815_f8f1d84b82_6, local_t2p_l14816_5eba1a1583_7, local_t2p_l14817_5957511a07_8, local_t2p_l14818_e61abeab15_9, local_t2p_l14819_b3b52568a6_10, local_t2p_l14820_1148e2256b_11, local_t2p_l14821_42c433e787_12, local_t2p_l14822_1cb51910b2_13, local_t2p_l14823_f7dc034405_14, local_t2p_l14824_4954a3ffe4_15, local_t2p_l14825_8c7e718c03_16, local_t2p_l14826_4bbd8e008c_17) -> None:
    "Generated function: fn_boot_1_script_src_mjs_t2p_async_36930_36_b5b4b957dc"
    global _linked_fn_boot_1_script_src_mjs_t2p_async_36930_36_b5b4b957dc, unit_a28d0c353178
    if not _linked_fn_boot_1_script_src_mjs_t2p_async_36930_36_b5b4b957dc:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_boot_1_script_src_mjs_t2p_async_36930_36_b5b4b957dc = True
    with state._heap.frame(state, (local_t2p_l14809_83049c141b_0, local_t2p_l14810_fd18388bde_1, local_t2p_l14811_279180dedd_2, local_t2p_l14812_87bd25563a_3, local_t2p_l14813_6d3739107c_4, local_t2p_l14814_24b282f214_5, local_t2p_l14815_f8f1d84b82_6, local_t2p_l14816_5eba1a1583_7, local_t2p_l14817_5957511a07_8, local_t2p_l14818_e61abeab15_9, local_t2p_l14819_b3b52568a6_10, local_t2p_l14820_1148e2256b_11, local_t2p_l14821_42c433e787_12, local_t2p_l14822_1cb51910b2_13, local_t2p_l14823_f7dc034405_14, local_t2p_l14824_4954a3ffe4_15, local_t2p_l14825_8c7e718c03_16, local_t2p_l14826_4bbd8e008c_17,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l14826_4bbd8e008c_17.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("result_36975")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("result")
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
                value_25 = local_t2p_l14826_4bbd8e008c_17.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l14809_83049c141b_0.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l14810_fd18388bde_1.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l14811_279180dedd_2.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l14812_87bd25563a_3.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l14813_6d3739107c_4.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l14814_24b282f214_5.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l14815_f8f1d84b82_6.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l14816_5eba1a1583_7.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = local_t2p_l14817_5957511a07_8.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l14818_e61abeab15_9.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = local_t2p_l14819_b3b52568a6_10.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l14820_1148e2256b_11.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l14821_42c433e787_12.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l14822_1cb51910b2_13.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l14823_f7dc034405_14.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = local_t2p_l14824_4954a3ffe4_15.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l14825_8c7e718c03_16.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                def value_61(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16):
                    def invoke(argument17):
                        return fn_boot_1_script_src_mjs_t2p_async_36930_36_a786368e6d(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16, _Cell(argument17))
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
                    return _Function(fn_boot_1_script_src_mjs_t2p_async_36930_36_a786368e6d, invoke, clone, state._function_code(fn_boot_1_script_src_mjs_t2p_async_36930_36_a786368e6d), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, capture8, capture9, capture10, capture11, capture12, capture13, capture14, capture15, capture16,))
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

_linked_fn_boot_1_script_src_mjs_t2p_method_37766___134956e703 = False
def fn_boot_1_script_src_mjs_t2p_method_37766___134956e703(state, local_t2p_l15154_1854101ff3_0, local_t2p_l15155_6abfbc90fb_1, local_t2p_l15156_0cecb63993_2, local_t2p_l15157_07e2952de0_3, local_t2p_l15158_90bf9f06f1_4, local_t2p_l15159_891c0f2fd2_5, local_t2p_l15160_83b3c354fe_6, local_t2p_l15161_033aedd7a7_7, local_t2p_l15162_40ab18fe7d_8, local_t2p_l15163_e5a7247a8d_9, local_t2p_l15164_50527741b8_10, local_t2p_l15165_510be89f78_11, local_t2p_l15166_c07e0cdaf0_12, local_t2p_l15167_80e77a1a67_13, local_t2p_l15168_0eb448da89_14, local_t2p_l15169_f340632602_15, local_t2p_l15170_bc4dda2350_16, local_t2p_l15171_cf82a30ae7_17, local_t2p_l15172_d5e69c3c85_18):
    "Generated function: fn_boot_1_script_src_mjs_t2p_method_37766___134956e703"
    global _linked_fn_boot_1_script_src_mjs_t2p_method_37766___134956e703, unit_232313f05355, unit_4d89f1d7a209, unit_72981a21d3ff, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_boot_1_script_src_mjs_t2p_method_37766___134956e703:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.boot_1_script_src_3ee88ba89b.functions import part_b as unit_72981a21d3ff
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
        _linked_fn_boot_1_script_src_mjs_t2p_method_37766___134956e703 = True
    with state._heap.frame(state, (local_t2p_l15154_1854101ff3_0, local_t2p_l15155_6abfbc90fb_1, local_t2p_l15156_0cecb63993_2, local_t2p_l15157_07e2952de0_3, local_t2p_l15158_90bf9f06f1_4, local_t2p_l15159_891c0f2fd2_5, local_t2p_l15160_83b3c354fe_6, local_t2p_l15161_033aedd7a7_7, local_t2p_l15162_40ab18fe7d_8, local_t2p_l15163_e5a7247a8d_9, local_t2p_l15164_50527741b8_10, local_t2p_l15165_510be89f78_11, local_t2p_l15166_c07e0cdaf0_12, local_t2p_l15167_80e77a1a67_13, local_t2p_l15168_0eb448da89_14, local_t2p_l15169_f340632602_15, local_t2p_l15170_bc4dda2350_16, local_t2p_l15171_cf82a30ae7_17, local_t2p_l15172_d5e69c3c85_18,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_20 = _Cell("retained")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l15173_ab8a0bd2ee_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("visit")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l15174_1527154553_26 = _roots.bind(_Cell(value_26))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l15173_ab8a0bd2ee_22.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("Set")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l15171_cf82a30ae7_17.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell("bootstrapIds")
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_35, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _roots.keep(_Vector([value_38], 1))
                        local_t2p_l15175_eea1fae662_39 = _roots.bind(_Cell(value_39))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = _roots.keep(local_t2p_l15175_eea1fae662_39)
                    value_42 = value_41
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_33, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l15174_1527154553_26.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("visit")
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(1.0)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("specifier=>{const id=this.resolveModuleId(specifier);if(retained.has(id))return;retained.add(id);const provider=this.provided.get(id)?.manifest.id;if(provider!==void 0)visit(provider);const row=this.graphRows.get(id);const observed=[this.loadCache.get(id),...this.replaced.get(id)??[]].flatMap(record=>[...record?.edges??[]]);for(const request of[...row?.external??[],...row?.inject??[],...observed])visit(request)}")
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(False)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(True)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l15154_1854101ff3_0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l15171_cf82a30ae7_17.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l15173_ab8a0bd2ee_22.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l15174_1527154553_26.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                def value_62(capture0, capture1, capture2, capture3):
                    def invoke(argument4, argument5, argument6, argument7):
                        return unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_call_37833____dec1ba7c74(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                    def clone():
                        value_63 = capture0.get()
                        value_64 = _Cell(value_63)
                        value_65 = capture1.get()
                        value_66 = _storage._copy_e18b50ad06c684(value_65, True)
                        value_67 = _Cell(value_66)
                        value_68 = capture2.get()
                        value_69 = _Cell(value_68)
                        value_70 = capture3.get()
                        value_71 = _Cell(value_70)
                        return value_62(value_64, value_67, value_69, value_71)
                    return _Function(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_call_37833____dec1ba7c74, invoke, clone, state._function_code(unit_72981a21d3ff.fn_boot_1_script_src_mjs_t2p_call_37833____dec1ba7c74), (state, capture0, capture1, capture2, capture3,))
                value_72 = _roots.keep(value_62(value_55, value_57, value_59, value_61))
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_49, value_50, value_51, value_52, value_53, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_48, value_75)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_77 = local_t2p_l15171_cf82a30ae7_17.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell("staticIds")
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_78, value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfStart_282171____ad3381fc82(state, value_81)
                        _stmt_stack[-1].append(value_82)
                        local_t2p_l15176_a7ba61d596_82 = _roots.bind(_Cell(value_82))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l15176_a7ba61d596_82.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(0.0)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_85, value_86)
                        local_t2p_l15177_234c035ecb_87 = value_87
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_89 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_91 = local_t2p_l15177_234c035ecb_87
                                            value_92 = value_91 >= 0.0
                                            value_93 = value_92
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_93:
                                            break
                                        try:
                                            def value_94():
                                                nonlocal local_t2p_l15177_234c035ecb_87
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_95 = local_t2p_l15176_a7ba61d596_82.get()
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = _Cell(value_95)
                                                        _stmt_stack[-1].append(value_96)
                                                        value_97 = local_t2p_l15177_234c035ecb_87
                                                        value_98 = _Cell(value_97)
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_287012____0c06e1dc07(state, value_96, value_98)
                                                        _stmt_stack[-1].append(value_99)
                                                        local_t2p_l15178_54c5489415_99 = value_99
                                                        _roots.scopes[-1].append(local_t2p_l15178_54c5489415_99)
                                                    with _roots.heap.statement_context:
                                                        value_101 = local_t2p_l15174_1527154553_26.get()
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = _Cell(value_101)
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102)
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = _Cell(value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = _Cell(value_105)
                                                        _stmt_stack[-1].append(value_106)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_107 = local_t2p_l15178_54c5489415_99
                                                                value_108 = _Cell(value_107)
                                                                value_109 = _Vector([value_108], 1)
                                                                local_t2p_l15179_72e7f6f843_109 = _roots.bind(_Cell(value_109))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_111 = _roots.keep(local_t2p_l15179_72e7f6f843_109)
                                                            value_112 = value_111
                                                        value_113 = _Cell(value_112)
                                                        _stmt_stack[-1].append(value_113)
                                                        value_114 = _Cell("visit")
                                                        _stmt_stack[-1].append(value_114)
                                                        value_115 = _Cell(True)
                                                        _stmt_stack[-1].append(value_115)
                                                        value_116 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_104, value_106, value_113, value_114, value_115)
                                                        _stmt_stack[-1].append(value_116)
                                            value_94()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_117():
                                                nonlocal local_t2p_l15177_234c035ecb_87
                                                _stmt_stack.append([])
                                                try:
                                                    value_118 = local_t2p_l15176_a7ba61d596_82.get()
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = _Cell(value_118)
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = local_t2p_l15177_234c035ecb_87
                                                    value_121 = value_120 + 1.0
                                                    value_122 = _Cell(value_121)
                                                    _stmt_stack[-1].append(value_122)
                                                    value_123 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_119, value_122)
                                                    local_t2p_l15177_234c035ecb_87 = value_123
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_117()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_90:
                                if value_90.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l15180_70db812f5f_123 = _roots.bind(_Cell(value_90.value))
                                        with _roots.heap.statement_context:
                                            value_125 = None
                                            try:
                                                try:
                                                    def value_127():
                                                        nonlocal local_t2p_l15177_234c035ecb_87
                                                        with _roots.heap.statement_context:
                                                            value_128 = local_t2p_l15176_a7ba61d596_82.get()
                                                            _stmt_stack[-1].append(value_128)
                                                            value_129 = _Cell(value_128)
                                                            _stmt_stack[-1].append(value_129)
                                                            value_130 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_129)
                                                    value_127()
                                                except _Thrown as value_126:
                                                    if value_126.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l15181_d165e1077c_130 = _roots.bind(_Cell(value_126.value))
                                                    else:
                                                        raise
                                            except BaseException as value_126:
                                                value_125 = value_126
                                            if not isinstance(value_125, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_125):
                                                        pass
                                                except BaseException as value_126:
                                                    value_125 = value_126
                                            if value_125 is not None:
                                                raise value_125
                                        _stmt_stack.append([])
                                        try:
                                            value_132 = local_t2p_l15180_70db812f5f_123.get()
                                            _stmt_stack[-1].append(value_132)
                                            raise _Thrown("_exception_e18b50ad06c684", value_132, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_90:
                            value_89 = value_90
                        if not isinstance(value_89, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_89):
                                    _stmt_stack.append([])
                                    try:
                                        value_133 = local_t2p_l15176_a7ba61d596_82.get()
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = _Cell(value_133)
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_134)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_90:
                                value_89 = value_90
                        if value_89 is not None:
                            raise value_89
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_136 = local_t2p_l15171_cf82a30ae7_17.get()
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell("manifest")
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_137, value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell("modules")
                        _stmt_stack[-1].append(value_141)
                        value_142 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_140, value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfStart_282171____ad3381fc82(state, value_143)
                        _stmt_stack[-1].append(value_144)
                        local_t2p_l15182_9869b36610_144 = _roots.bind(_Cell(value_144))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_146 = local_t2p_l15182_9869b36610_144.get()
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(0.0)
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_147, value_148)
                        local_t2p_l15183_7f00d9c537_149 = value_149
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_151 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_153 = local_t2p_l15183_7f00d9c537_149
                                            value_154 = value_153 >= 0.0
                                            value_155 = value_154
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_155:
                                            break
                                        try:
                                            def value_156():
                                                nonlocal local_t2p_l15183_7f00d9c537_149
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_157 = local_t2p_l15182_9869b36610_144.get()
                                                        _stmt_stack[-1].append(value_157)
                                                        value_158 = _Cell(value_157)
                                                        _stmt_stack[-1].append(value_158)
                                                        value_159 = local_t2p_l15183_7f00d9c537_149
                                                        value_160 = _Cell(value_159)
                                                        _stmt_stack[-1].append(value_160)
                                                        value_161 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_287012____0c06e1dc07(state, value_158, value_160)
                                                        _stmt_stack[-1].append(value_161)
                                                        local_t2p_l15184_1d874b11c4_161 = value_161
                                                        _roots.scopes[-1].append(local_t2p_l15184_1d874b11c4_161)
                                                    with _roots.heap.statement_context:
                                                        value_163 = local_t2p_l15174_1527154553_26.get()
                                                        _stmt_stack[-1].append(value_163)
                                                        value_164 = _Cell(value_163)
                                                        _stmt_stack[-1].append(value_164)
                                                        value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_164)
                                                        _stmt_stack[-1].append(value_165)
                                                        value_166 = _Cell(value_165)
                                                        _stmt_stack[-1].append(value_166)
                                                        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_167)
                                                        value_168 = _Cell(value_167)
                                                        _stmt_stack[-1].append(value_168)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_169 = local_t2p_l15184_1d874b11c4_161
                                                                value_170 = _Cell(value_169)
                                                                _stmt_stack[-1].append(value_170)
                                                                value_171 = _Cell("id")
                                                                _stmt_stack[-1].append(value_171)
                                                                value_172 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_170, value_171)
                                                                _stmt_stack[-1].append(value_172)
                                                                value_173 = _Cell(value_172)
                                                                _stmt_stack[-1].append(value_173)
                                                                value_174 = _roots.keep(_Vector([value_173], 1))
                                                                local_t2p_l15185_d8bf1bc18e_174 = _roots.bind(_Cell(value_174))
                                                            value_176 = _roots.keep(local_t2p_l15185_d8bf1bc18e_174)
                                                            value_177 = value_176
                                                        value_178 = _Cell(value_177)
                                                        _stmt_stack[-1].append(value_178)
                                                        value_179 = _Cell("visit")
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = _Cell(True)
                                                        _stmt_stack[-1].append(value_180)
                                                        value_181 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_166, value_168, value_178, value_179, value_180)
                                                        _stmt_stack[-1].append(value_181)
                                            value_156()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_182():
                                                nonlocal local_t2p_l15183_7f00d9c537_149
                                                _stmt_stack.append([])
                                                try:
                                                    value_183 = local_t2p_l15182_9869b36610_144.get()
                                                    _stmt_stack[-1].append(value_183)
                                                    value_184 = _Cell(value_183)
                                                    _stmt_stack[-1].append(value_184)
                                                    value_185 = local_t2p_l15183_7f00d9c537_149
                                                    value_186 = value_185 + 1.0
                                                    value_187 = _Cell(value_186)
                                                    _stmt_stack[-1].append(value_187)
                                                    value_188 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_184, value_187)
                                                    local_t2p_l15183_7f00d9c537_149 = value_188
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_182()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_152:
                                if value_152.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l15186_a5a57b9e73_188 = _roots.bind(_Cell(value_152.value))
                                        with _roots.heap.statement_context:
                                            value_190 = None
                                            try:
                                                try:
                                                    def value_192():
                                                        nonlocal local_t2p_l15183_7f00d9c537_149
                                                        with _roots.heap.statement_context:
                                                            value_193 = local_t2p_l15182_9869b36610_144.get()
                                                            _stmt_stack[-1].append(value_193)
                                                            value_194 = _Cell(value_193)
                                                            _stmt_stack[-1].append(value_194)
                                                            value_195 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_194)
                                                    value_192()
                                                except _Thrown as value_191:
                                                    if value_191.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l15187_9988d85a5e_195 = _roots.bind(_Cell(value_191.value))
                                                    else:
                                                        raise
                                            except BaseException as value_191:
                                                value_190 = value_191
                                            if not isinstance(value_190, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_190):
                                                        pass
                                                except BaseException as value_191:
                                                    value_190 = value_191
                                            if value_190 is not None:
                                                raise value_190
                                        _stmt_stack.append([])
                                        try:
                                            value_197 = local_t2p_l15186_a5a57b9e73_188.get()
                                            _stmt_stack[-1].append(value_197)
                                            raise _Thrown("_exception_e18b50ad06c684", value_197, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_152:
                            value_151 = value_152
                        if not isinstance(value_151, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_151):
                                    _stmt_stack.append([])
                                    try:
                                        value_198 = local_t2p_l15182_9869b36610_144.get()
                                        _stmt_stack[-1].append(value_198)
                                        value_199 = _Cell(value_198)
                                        _stmt_stack[-1].append(value_199)
                                        value_200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_199)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_152:
                                value_151 = value_152
                        if value_151 is not None:
                            raise value_151
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_201 = local_t2p_l15172_d5e69c3c85_18.get()
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfStart_282171____ad3381fc82(state, value_202)
                        _stmt_stack[-1].append(value_203)
                        local_t2p_l15188_afb8317b6b_203 = _roots.bind(_Cell(value_203))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_205 = local_t2p_l15188_afb8317b6b_203.get()
                        _stmt_stack[-1].append(value_205)
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = _Cell(0.0)
                        _stmt_stack[-1].append(value_207)
                        value_208 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_206, value_207)
                        local_t2p_l15189_bdc78e1374_208 = value_208
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_210 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_212 = local_t2p_l15189_bdc78e1374_208
                                            value_213 = value_212 >= 0.0
                                            value_214 = value_213
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_214:
                                            break
                                        try:
                                            def value_215():
                                                nonlocal local_t2p_l15189_bdc78e1374_208
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_216 = local_t2p_l15188_afb8317b6b_203.get()
                                                        _stmt_stack[-1].append(value_216)
                                                        value_217 = _Cell(value_216)
                                                        _stmt_stack[-1].append(value_217)
                                                        value_218 = local_t2p_l15189_bdc78e1374_208
                                                        value_219 = _Cell(value_218)
                                                        _stmt_stack[-1].append(value_219)
                                                        value_220 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_287012____0c06e1dc07(state, value_217, value_219)
                                                        _stmt_stack[-1].append(value_220)
                                                        local_t2p_l15190_cbf7b7ce66_220 = value_220
                                                        _roots.scopes[-1].append(local_t2p_l15190_cbf7b7ce66_220)
                                                    with _roots.heap.statement_context:
                                                        value_222 = local_t2p_l15174_1527154553_26.get()
                                                        _stmt_stack[-1].append(value_222)
                                                        value_223 = _Cell(value_222)
                                                        _stmt_stack[-1].append(value_223)
                                                        value_224 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_223)
                                                        _stmt_stack[-1].append(value_224)
                                                        value_225 = _Cell(value_224)
                                                        _stmt_stack[-1].append(value_225)
                                                        value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_226)
                                                        value_227 = _Cell(value_226)
                                                        _stmt_stack[-1].append(value_227)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_228 = local_t2p_l15190_cbf7b7ce66_220
                                                                value_229 = _Cell(value_228)
                                                                value_230 = _Vector([value_229], 1)
                                                                local_t2p_l15191_3e7d3fde76_230 = _roots.bind(_Cell(value_230))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_232 = _roots.keep(local_t2p_l15191_3e7d3fde76_230)
                                                            value_233 = value_232
                                                        value_234 = _Cell(value_233)
                                                        _stmt_stack[-1].append(value_234)
                                                        value_235 = _Cell("visit")
                                                        _stmt_stack[-1].append(value_235)
                                                        value_236 = _Cell(True)
                                                        _stmt_stack[-1].append(value_236)
                                                        value_237 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_225, value_227, value_234, value_235, value_236)
                                                        _stmt_stack[-1].append(value_237)
                                            value_215()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_238():
                                                nonlocal local_t2p_l15189_bdc78e1374_208
                                                _stmt_stack.append([])
                                                try:
                                                    value_239 = local_t2p_l15188_afb8317b6b_203.get()
                                                    _stmt_stack[-1].append(value_239)
                                                    value_240 = _Cell(value_239)
                                                    _stmt_stack[-1].append(value_240)
                                                    value_241 = local_t2p_l15189_bdc78e1374_208
                                                    value_242 = value_241 + 1.0
                                                    value_243 = _Cell(value_242)
                                                    _stmt_stack[-1].append(value_243)
                                                    value_244 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_240, value_243)
                                                    local_t2p_l15189_bdc78e1374_208 = value_244
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_238()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_211:
                                if value_211.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l15192_7b38694131_244 = _roots.bind(_Cell(value_211.value))
                                        with _roots.heap.statement_context:
                                            value_246 = None
                                            try:
                                                try:
                                                    def value_248():
                                                        nonlocal local_t2p_l15189_bdc78e1374_208
                                                        with _roots.heap.statement_context:
                                                            value_249 = local_t2p_l15188_afb8317b6b_203.get()
                                                            _stmt_stack[-1].append(value_249)
                                                            value_250 = _Cell(value_249)
                                                            _stmt_stack[-1].append(value_250)
                                                            value_251 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_250)
                                                    value_248()
                                                except _Thrown as value_247:
                                                    if value_247.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l15193_6d03d0855f_251 = _roots.bind(_Cell(value_247.value))
                                                    else:
                                                        raise
                                            except BaseException as value_247:
                                                value_246 = value_247
                                            if not isinstance(value_246, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_246):
                                                        pass
                                                except BaseException as value_247:
                                                    value_246 = value_247
                                            if value_246 is not None:
                                                raise value_246
                                        _stmt_stack.append([])
                                        try:
                                            value_253 = local_t2p_l15192_7b38694131_244.get()
                                            _stmt_stack[-1].append(value_253)
                                            raise _Thrown("_exception_e18b50ad06c684", value_253, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_211:
                            value_210 = value_211
                        if not isinstance(value_210, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_210):
                                    _stmt_stack.append([])
                                    try:
                                        value_254 = local_t2p_l15188_afb8317b6b_203.get()
                                        _stmt_stack[-1].append(value_254)
                                        value_255 = _Cell(value_254)
                                        _stmt_stack[-1].append(value_255)
                                        value_256 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_255)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_211:
                                value_210 = value_211
                        if value_210 is not None:
                            raise value_210
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_257 = local_t2p_l15171_cf82a30ae7_17.get()
                                _stmt_stack[-1].append(value_257)
                                value_258 = _Cell(value_257)
                                _stmt_stack[-1].append(value_258)
                                value_259 = _Cell("graphRows")
                                _stmt_stack[-1].append(value_259)
                                value_260 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_258, value_259)
                                _stmt_stack[-1].append(value_260)
                                local_t2p_l15194_e957087e2f_260 = value_260
                                _roots.scopes[-1].append(local_t2p_l15194_e957087e2f_260)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_262 = local_t2p_l15194_e957087e2f_260
                                value_263 = _Cell(value_262)
                                _stmt_stack[-1].append(value_263)
                                value_264 = "keys"
                                value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_264,))
                                _stmt_stack[-1].append(value_265)
                                value_266 = _Cell(value_265)
                                _stmt_stack[-1].append(value_266)
                                value_267 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_263, value_266)
                                _stmt_stack[-1].append(value_267)
                                local_t2p_l15195_7fe35ca3cb_267 = value_267
                                _roots.scopes[-1].append(local_t2p_l15195_7fe35ca3cb_267)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_269 = local_t2p_l15194_e957087e2f_260
                                value_270 = _Cell(value_269)
                                _stmt_stack[-1].append(value_270)
                                value_271 = local_t2p_l15195_7fe35ca3cb_267
                                value_272 = _Cell(value_271)
                                _stmt_stack[-1].append(value_272)
                                value_273 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_270, value_272)
                                _stmt_stack[-1].append(value_273)
                                local_t2p_l15196_b96754a45d_273 = value_273
                                _roots.scopes[-1].append(local_t2p_l15196_b96754a45d_273)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_275 = local_t2p_l15196_b96754a45d_273
                            value_276 = _Cell(value_275)
                            _stmt_stack[-1].append(value_276)
                            value_277 = local_t2p_l15194_e957087e2f_260
                            value_278 = _Cell(value_277)
                            _stmt_stack[-1].append(value_278)
                            value_279 = local_t2p_l15195_7fe35ca3cb_267
                            value_280 = _Cell(value_279)
                            _stmt_stack[-1].append(value_280)
                            with _roots.heap.scope_context:
                                try:
                                    value_281 = _Vector([], 0)
                                    local_t2p_l15197_0344e466e3_281 = _roots.bind(_Cell(value_281))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_283 = _roots.keep(local_t2p_l15197_0344e466e3_281)
                                value_284 = value_283
                            value_285 = _Cell(value_284)
                            _stmt_stack[-1].append(value_285)
                            value_286 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_276, value_278, value_280, value_285)
                            _stmt_stack[-1].append(value_286)
                            value_287 = value_286
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfStart_282171____ad3381fc82(state, value_288)
                        _stmt_stack[-1].append(value_289)
                        local_t2p_l15198_853d25440e_289 = _roots.bind(_Cell(value_289))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_291 = local_t2p_l15198_853d25440e_289.get()
                        _stmt_stack[-1].append(value_291)
                        value_292 = _Cell(value_291)
                        _stmt_stack[-1].append(value_292)
                        value_293 = _Cell(0.0)
                        _stmt_stack[-1].append(value_293)
                        value_294 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_292, value_293)
                        local_t2p_l15199_d6be01c0bf_294 = value_294
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_296 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_298 = local_t2p_l15199_d6be01c0bf_294
                                            value_299 = value_298 >= 0.0
                                            value_300 = value_299
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_300:
                                            break
                                        try:
                                            def value_301():
                                                nonlocal local_t2p_l15199_d6be01c0bf_294
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_302 = local_t2p_l15198_853d25440e_289.get()
                                                        _stmt_stack[-1].append(value_302)
                                                        value_303 = _Cell(value_302)
                                                        _stmt_stack[-1].append(value_303)
                                                        value_304 = local_t2p_l15199_d6be01c0bf_294
                                                        value_305 = _Cell(value_304)
                                                        _stmt_stack[-1].append(value_305)
                                                        value_306 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_287012____0c06e1dc07(state, value_303, value_305)
                                                        _stmt_stack[-1].append(value_306)
                                                        local_t2p_l15200_12840a5f9c_306 = value_306
                                                        _roots.scopes[-1].append(local_t2p_l15200_12840a5f9c_306)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_308 = local_t2p_l15173_ab8a0bd2ee_22.get()
                                                                _stmt_stack[-1].append(value_308)
                                                                value_309 = _Cell(value_308)
                                                                _stmt_stack[-1].append(value_309)
                                                                value_310 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_309)
                                                                _stmt_stack[-1].append(value_310)
                                                                local_t2p_l15201_4fa9878b51_310 = value_310
                                                                _roots.scopes[-1].append(local_t2p_l15201_4fa9878b51_310)
                                                            with _roots.heap.statement_context:
                                                                value_312 = local_t2p_l15201_4fa9878b51_310
                                                                value_313 = _Cell(value_312)
                                                                _stmt_stack[-1].append(value_313)
                                                                value_314 = "has"
                                                                value_315 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_314,))
                                                                _stmt_stack[-1].append(value_315)
                                                                value_316 = _Cell(value_315)
                                                                _stmt_stack[-1].append(value_316)
                                                                value_317 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_313, value_316)
                                                                _stmt_stack[-1].append(value_317)
                                                                local_t2p_l15202_49bda3113f_317 = value_317
                                                                _roots.scopes[-1].append(local_t2p_l15202_49bda3113f_317)
                                                            with _roots.heap.statement_context:
                                                                value_319 = local_t2p_l15201_4fa9878b51_310
                                                                value_320 = _Cell(value_319)
                                                                _stmt_stack[-1].append(value_320)
                                                                value_321 = local_t2p_l15202_49bda3113f_317
                                                                value_322 = _Cell(value_321)
                                                                _stmt_stack[-1].append(value_322)
                                                                value_323 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_320, value_322)
                                                                _stmt_stack[-1].append(value_323)
                                                                local_t2p_l15203_47412b394b_323 = value_323
                                                                _roots.scopes[-1].append(local_t2p_l15203_47412b394b_323)
                                                            value_325 = local_t2p_l15203_47412b394b_323
                                                            value_326 = _Cell(value_325)
                                                            _stmt_stack[-1].append(value_326)
                                                            value_327 = local_t2p_l15201_4fa9878b51_310
                                                            value_328 = _Cell(value_327)
                                                            _stmt_stack[-1].append(value_328)
                                                            value_329 = local_t2p_l15202_49bda3113f_317
                                                            value_330 = _Cell(value_329)
                                                            _stmt_stack[-1].append(value_330)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_331 = local_t2p_l15200_12840a5f9c_306
                                                                    value_332 = _Cell(value_331)
                                                                    value_333 = _Vector([value_332], 1)
                                                                    local_t2p_l15204_efecd5192a_333 = _roots.bind(_Cell(value_333))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_335 = _roots.keep(local_t2p_l15204_efecd5192a_333)
                                                                value_336 = value_335
                                                            value_337 = _Cell(value_336)
                                                            _stmt_stack[-1].append(value_337)
                                                            value_338 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_326, value_328, value_330, value_337)
                                                            _stmt_stack[-1].append(value_338)
                                                            value_339 = value_338
                                                        value_340 = _Cell(value_339)
                                                        _stmt_stack[-1].append(value_340)
                                                        value_341 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_340)
                                                        if value_341:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_342 = local_t2p_l15171_cf82a30ae7_17.get()
                                                                _stmt_stack[-1].append(value_342)
                                                                value_343 = _Cell(value_342)
                                                                _stmt_stack[-1].append(value_343)
                                                                value_344 = _Cell("graphRows")
                                                                _stmt_stack[-1].append(value_344)
                                                                value_345 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_343, value_344)
                                                                _stmt_stack[-1].append(value_345)
                                                                local_t2p_l15205_2c95f28a19_345 = value_345
                                                                _roots.scopes[-1].append(local_t2p_l15205_2c95f28a19_345)
                                                            with _roots.heap.statement_context:
                                                                value_347 = local_t2p_l15205_2c95f28a19_345
                                                                value_348 = _Cell(value_347)
                                                                _stmt_stack[-1].append(value_348)
                                                                value_349 = "delete"
                                                                value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_349,))
                                                                _stmt_stack[-1].append(value_350)
                                                                value_351 = _Cell(value_350)
                                                                _stmt_stack[-1].append(value_351)
                                                                value_352 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_348, value_351)
                                                                _stmt_stack[-1].append(value_352)
                                                                local_t2p_l15206_be88ececf1_352 = value_352
                                                                _roots.scopes[-1].append(local_t2p_l15206_be88ececf1_352)
                                                            with _roots.heap.statement_context:
                                                                value_354 = local_t2p_l15205_2c95f28a19_345
                                                                value_355 = _Cell(value_354)
                                                                _stmt_stack[-1].append(value_355)
                                                                value_356 = local_t2p_l15206_be88ececf1_352
                                                                value_357 = _Cell(value_356)
                                                                _stmt_stack[-1].append(value_357)
                                                                value_358 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_355, value_357)
                                                                _stmt_stack[-1].append(value_358)
                                                                local_t2p_l15207_1b17118df5_358 = value_358
                                                                _roots.scopes[-1].append(local_t2p_l15207_1b17118df5_358)
                                                            value_360 = local_t2p_l15207_1b17118df5_358
                                                            value_361 = _Cell(value_360)
                                                            _stmt_stack[-1].append(value_361)
                                                            value_362 = local_t2p_l15205_2c95f28a19_345
                                                            value_363 = _Cell(value_362)
                                                            _stmt_stack[-1].append(value_363)
                                                            value_364 = local_t2p_l15206_be88ececf1_352
                                                            value_365 = _Cell(value_364)
                                                            _stmt_stack[-1].append(value_365)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_366 = local_t2p_l15200_12840a5f9c_306
                                                                    value_367 = _Cell(value_366)
                                                                    value_368 = _Vector([value_367], 1)
                                                                    local_t2p_l15208_b1bc33ca16_368 = _roots.bind(_Cell(value_368))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_370 = _roots.keep(local_t2p_l15208_b1bc33ca16_368)
                                                                value_371 = value_370
                                                            value_372 = _Cell(value_371)
                                                            _stmt_stack[-1].append(value_372)
                                                            value_373 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_361, value_363, value_365, value_372)
                                                            _stmt_stack[-1].append(value_373)
                                                            value_374 = value_373
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_375 = local_t2p_l15171_cf82a30ae7_17.get()
                                                                _stmt_stack[-1].append(value_375)
                                                                value_376 = _Cell(value_375)
                                                                _stmt_stack[-1].append(value_376)
                                                                value_377 = _Cell("packageRealms")
                                                                _stmt_stack[-1].append(value_377)
                                                                value_378 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_376, value_377)
                                                                _stmt_stack[-1].append(value_378)
                                                                local_t2p_l15209_b0b397c1a0_378 = value_378
                                                                _roots.scopes[-1].append(local_t2p_l15209_b0b397c1a0_378)
                                                            with _roots.heap.statement_context:
                                                                value_380 = local_t2p_l15209_b0b397c1a0_378
                                                                value_381 = _Cell(value_380)
                                                                _stmt_stack[-1].append(value_381)
                                                                value_382 = "evict"
                                                                value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_382,))
                                                                _stmt_stack[-1].append(value_383)
                                                                value_384 = _Cell(value_383)
                                                                _stmt_stack[-1].append(value_384)
                                                                value_385 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_381, value_384)
                                                                _stmt_stack[-1].append(value_385)
                                                                local_t2p_l15210_239fe7764d_385 = value_385
                                                                _roots.scopes[-1].append(local_t2p_l15210_239fe7764d_385)
                                                            with _roots.heap.statement_context:
                                                                value_387 = local_t2p_l15209_b0b397c1a0_378
                                                                value_388 = _Cell(value_387)
                                                                _stmt_stack[-1].append(value_388)
                                                                value_389 = local_t2p_l15210_239fe7764d_385
                                                                value_390 = _Cell(value_389)
                                                                _stmt_stack[-1].append(value_390)
                                                                value_391 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_388, value_390)
                                                                _stmt_stack[-1].append(value_391)
                                                                local_t2p_l15211_4cfa88fe9e_391 = value_391
                                                                _roots.scopes[-1].append(local_t2p_l15211_4cfa88fe9e_391)
                                                            value_393 = local_t2p_l15211_4cfa88fe9e_391
                                                            value_394 = _Cell(value_393)
                                                            _stmt_stack[-1].append(value_394)
                                                            value_395 = local_t2p_l15209_b0b397c1a0_378
                                                            value_396 = _Cell(value_395)
                                                            _stmt_stack[-1].append(value_396)
                                                            value_397 = local_t2p_l15210_239fe7764d_385
                                                            value_398 = _Cell(value_397)
                                                            _stmt_stack[-1].append(value_398)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_399 = local_t2p_l15200_12840a5f9c_306
                                                                    value_400 = _Cell(value_399)
                                                                    value_401 = _Vector([value_400], 1)
                                                                    local_t2p_l15212_f3bb6f2ed7_401 = _roots.bind(_Cell(value_401))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_403 = _roots.keep(local_t2p_l15212_f3bb6f2ed7_401)
                                                                value_404 = value_403
                                                            value_405 = _Cell(value_404)
                                                            _stmt_stack[-1].append(value_405)
                                                            value_406 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_394, value_396, value_398, value_405)
                                                            _stmt_stack[-1].append(value_406)
                                                            value_407 = value_406
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_408 = local_t2p_l15171_cf82a30ae7_17.get()
                                                                local_t2p_l15213_82af9122db_408 = value_408
                                                                _roots.scopes[-1].append(local_t2p_l15213_82af9122db_408)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_410 = local_t2p_l15213_82af9122db_408
                                                                value_411 = _Cell(value_410)
                                                                _stmt_stack[-1].append(value_411)
                                                                value_412 = "invalidate"
                                                                value_413 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_412,))
                                                                _stmt_stack[-1].append(value_413)
                                                                value_414 = _Cell(value_413)
                                                                _stmt_stack[-1].append(value_414)
                                                                value_415 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_411, value_414)
                                                                _stmt_stack[-1].append(value_415)
                                                                local_t2p_l15214_138efbec1e_415 = value_415
                                                                _roots.scopes[-1].append(local_t2p_l15214_138efbec1e_415)
                                                            with _roots.heap.statement_context:
                                                                value_417 = local_t2p_l15213_82af9122db_408
                                                                value_418 = _Cell(value_417)
                                                                _stmt_stack[-1].append(value_418)
                                                                value_419 = local_t2p_l15214_138efbec1e_415
                                                                value_420 = _Cell(value_419)
                                                                _stmt_stack[-1].append(value_420)
                                                                value_421 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_418, value_420)
                                                                _stmt_stack[-1].append(value_421)
                                                                local_t2p_l15215_390702c930_421 = value_421
                                                                _roots.scopes[-1].append(local_t2p_l15215_390702c930_421)
                                                            value_423 = local_t2p_l15215_390702c930_421
                                                            value_424 = _Cell(value_423)
                                                            _stmt_stack[-1].append(value_424)
                                                            value_425 = local_t2p_l15213_82af9122db_408
                                                            value_426 = _Cell(value_425)
                                                            _stmt_stack[-1].append(value_426)
                                                            value_427 = local_t2p_l15214_138efbec1e_415
                                                            value_428 = _Cell(value_427)
                                                            _stmt_stack[-1].append(value_428)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_429 = local_t2p_l15200_12840a5f9c_306
                                                                    value_430 = _Cell(value_429)
                                                                    value_431 = _Vector([value_430], 1)
                                                                    local_t2p_l15216_3d62bed1a5_431 = _roots.bind(_Cell(value_431))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_433 = _roots.keep(local_t2p_l15216_3d62bed1a5_431)
                                                                value_434 = value_433
                                                            value_435 = _Cell(value_434)
                                                            _stmt_stack[-1].append(value_435)
                                                            value_436 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_424, value_426, value_428, value_435)
                                                            _stmt_stack[-1].append(value_436)
                                                            value_437 = value_436
                                            value_301()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_438():
                                                nonlocal local_t2p_l15199_d6be01c0bf_294
                                                _stmt_stack.append([])
                                                try:
                                                    value_439 = local_t2p_l15198_853d25440e_289.get()
                                                    _stmt_stack[-1].append(value_439)
                                                    value_440 = _Cell(value_439)
                                                    _stmt_stack[-1].append(value_440)
                                                    value_441 = local_t2p_l15199_d6be01c0bf_294
                                                    value_442 = value_441 + 1.0
                                                    value_443 = _Cell(value_442)
                                                    _stmt_stack[-1].append(value_443)
                                                    value_444 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_440, value_443)
                                                    local_t2p_l15199_d6be01c0bf_294 = value_444
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_438()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_297:
                                if value_297.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l15217_21ce9b080a_444 = _roots.bind(_Cell(value_297.value))
                                        with _roots.heap.statement_context:
                                            value_446 = None
                                            try:
                                                try:
                                                    def value_448():
                                                        nonlocal local_t2p_l15199_d6be01c0bf_294
                                                        with _roots.heap.statement_context:
                                                            value_449 = local_t2p_l15198_853d25440e_289.get()
                                                            _stmt_stack[-1].append(value_449)
                                                            value_450 = _Cell(value_449)
                                                            _stmt_stack[-1].append(value_450)
                                                            value_451 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_450)
                                                    value_448()
                                                except _Thrown as value_447:
                                                    if value_447.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l15218_292a35014b_451 = _roots.bind(_Cell(value_447.value))
                                                    else:
                                                        raise
                                            except BaseException as value_447:
                                                value_446 = value_447
                                            if not isinstance(value_446, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_446):
                                                        pass
                                                except BaseException as value_447:
                                                    value_446 = value_447
                                            if value_446 is not None:
                                                raise value_446
                                        _stmt_stack.append([])
                                        try:
                                            value_453 = local_t2p_l15217_21ce9b080a_444.get()
                                            _stmt_stack[-1].append(value_453)
                                            raise _Thrown("_exception_e18b50ad06c684", value_453, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_297:
                            value_296 = value_297
                        if not isinstance(value_296, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_296):
                                    _stmt_stack.append([])
                                    try:
                                        value_454 = local_t2p_l15198_853d25440e_289.get()
                                        _stmt_stack[-1].append(value_454)
                                        value_455 = _Cell(value_454)
                                        _stmt_stack[-1].append(value_455)
                                        value_456 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_455)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_297:
                                value_296 = value_297
                        if value_296 is not None:
                            raise value_296
            _stmt_stack.append([])
            try:
                value_457 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_457)
                raise _Return(value_457)
            except (_Return, _Thrown) as _stmt_error:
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
