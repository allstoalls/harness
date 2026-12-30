# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_clsx._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_clsx import _values as _storage
_linked_fn____npm_cache_packages_7989b441606d52b056_018242b2ee = False
def fn____npm_cache_packages_7989b441606d52b056_018242b2ee(state, local_t2p_l32713_d138c56c2f_0, local_t2p_l32714_7a4a5d1e22_1, local_t2p_l32715_afbaa0bae6_2, local_t2p_l32716_3dafc214a3_3):
    "Generated function: fn____npm_cache_packages_7989b441606d52b056_018242b2ee"
    global _linked_fn____npm_cache_packages_7989b441606d52b056_018242b2ee, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_7989b441606d52b056_018242b2ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_7989b441606d52b056_018242b2ee = True
    with state._heap.frame(state, (local_t2p_l32713_d138c56c2f_0, local_t2p_l32714_7a4a5d1e22_1, local_t2p_l32715_afbaa0bae6_2, local_t2p_l32716_3dafc214a3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("t")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l32717_955b451b80_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l32717_955b451b80_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("f")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l32718_030f06f8d9_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l32718_030f06f8d9_16.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = _Cell("n")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l32719_2085cf6b07_25 = _roots.bind(_Cell(value_25))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l32719_2085cf6b07_25.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = _Cell("o")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l32720_66c8814d1f_34 = _roots.bind(_Cell(value_34))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l32720_66c8814d1f_34.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_37, value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l32719_2085cf6b07_25.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = ""
                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_42, value_45)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_47 = "string"
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l32716_3dafc214a3_3.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _storage._copy_722c8d56560652(value_50, False)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_52)
                        value_54 = value_53
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_49, value_56)
                        value_58 = value_57
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l32721_d4df21fb5a_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l32721_d4df21fb5a_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = local_t2p_l32721_d4df21fb5a_59
                    value_62 = _storage._copy_722c8d56560652(value_61, False)
                    _stmt_stack[-1].append(value_62)
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_63)
                    if value_64:
                        value_66 = local_t2p_l32721_d4df21fb5a_59
                        value_67 = _storage._copy_722c8d56560652(value_66, False)
                        _stmt_stack[-1].append(value_67)
                        value_65 = value_67
                    else:
                        value_68 = "number"
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = local_t2p_l32716_3dafc214a3_3.get()
                        _stmt_stack[-1].append(value_71)
                        value_72 = _storage._copy_722c8d56560652(value_71, False)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_73)
                        value_75 = value_74
                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_70, value_77)
                        value_79 = value_78
                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_79,))
                        _stmt_stack[-1].append(value_80)
                        value_65 = value_80
                    value_81 = _roots.keep(value_65)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_82)
                if value_83:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_84 = local_t2p_l32719_2085cf6b07_25.get()
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell("n")
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_85, value_86)
                                    _stmt_stack[-1].append(value_87)
                                    local_t2p_l32722_4f8f68678c_87 = value_87
                                    _roots.scopes[-1].append(local_t2p_l32722_4f8f68678c_87)
                                except (_Return, _Thrown) as _stmt_error:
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
                                        value_89 = local_t2p_l32722_4f8f68678c_87
                                        value_90 = _storage._copy_722c8d56560652(value_89, False)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = _Cell(value_90)
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = local_t2p_l32716_3dafc214a3_3.get()
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = _storage._copy_722c8d56560652(value_92, False)
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = _Cell(value_93)
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_91, value_94)
                                        _stmt_stack[-1].append(value_95)
                                        local_t2p_l32723_2ce8a6d90b_95 = value_95
                                        _roots.scopes[-1].append(local_t2p_l32723_2ce8a6d90b_95)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_97 = local_t2p_l32719_2085cf6b07_25.get()
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = _Cell(value_97)
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = local_t2p_l32723_2ce8a6d90b_95
                                        value_100 = _storage._copy_722c8d56560652(value_99, False)
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = _Cell(value_100)
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_98, value_101)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_103 = local_t2p_l32723_2ce8a6d90b_95
                                    value_104 = _storage._copy_722c8d56560652(value_103, False)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = value_104
                                value_106 = _roots.keep(value_105)
                            value_107 = _roots.keep(value_106)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_108 = "object"
                        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = local_t2p_l32716_3dafc214a3_3.get()
                        _stmt_stack[-1].append(value_111)
                        value_112 = _storage._copy_722c8d56560652(value_111, False)
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_113)
                        value_115 = value_114
                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_110, value_117)
                        value_119 = value_118
                        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_119,))
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_121)
                        if value_122:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_123 = _Cell("Array")
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = _Cell(True)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_123, value_124)
                                        _stmt_stack[-1].append(value_125)
                                        local_t2p_l32724_119a9ac190_125 = value_125
                                        _roots.scopes[-1].append(local_t2p_l32724_119a9ac190_125)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_127 = local_t2p_l32724_119a9ac190_125
                                        value_128 = _storage._copy_722c8d56560652(value_127, False)
                                        _stmt_stack[-1].append(value_128)
                                        value_129 = _Cell(value_128)
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = "isArray"
                                        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = _Cell(value_131)
                                        _stmt_stack[-1].append(value_132)
                                        value_133 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_129, value_132)
                                        _stmt_stack[-1].append(value_133)
                                        local_t2p_l32725_987e23a3be_133 = value_133
                                        _roots.scopes[-1].append(local_t2p_l32725_987e23a3be_133)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_135 = local_t2p_l32724_119a9ac190_125
                                        value_136 = _storage._copy_722c8d56560652(value_135, False)
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = _Cell(value_136)
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = local_t2p_l32725_987e23a3be_133
                                        value_139 = _storage._copy_722c8d56560652(value_138, False)
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = _Cell(value_139)
                                        _stmt_stack[-1].append(value_140)
                                        value_141 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_137, value_140)
                                        _stmt_stack[-1].append(value_141)
                                        local_t2p_l32726_f3c692fae8_141 = value_141
                                        _roots.scopes[-1].append(local_t2p_l32726_f3c692fae8_141)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_143 = local_t2p_l32726_f3c692fae8_141
                                    value_144 = _storage._copy_722c8d56560652(value_143, False)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell(value_144)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = local_t2p_l32724_119a9ac190_125
                                    value_147 = _storage._copy_722c8d56560652(value_146, False)
                                    _stmt_stack[-1].append(value_147)
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = local_t2p_l32725_987e23a3be_133
                                    value_150 = _storage._copy_722c8d56560652(value_149, False)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell(value_150)
                                    _stmt_stack[-1].append(value_151)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_152 = local_t2p_l32716_3dafc214a3_3.get()
                                            value_153 = _storage._copy_722c8d56560652(value_152, False)
                                            value_154 = _Cell(value_153)
                                            value_155 = _Vector([value_154], 1)
                                            local_t2p_l32727_8be24d4296_155 = _roots.bind(_Cell(value_155))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_157 = _roots.keep(local_t2p_l32727_8be24d4296_155)
                                        value_158 = value_157
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    value_160 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_145, value_148, value_151, value_159)
                                    _stmt_stack[-1].append(value_160)
                                    value_161 = value_160
                                value_162 = _Cell(value_161)
                                _stmt_stack[-1].append(value_162)
                                value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_162)
                                if value_163:
                                    _stmt_stack.append([])
                                    try:
                                        value_164 = local_t2p_l32720_66c8814d1f_34.get()
                                        _stmt_stack[-1].append(value_164)
                                        value_165 = _Cell(value_164)
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = local_t2p_l32716_3dafc214a3_3.get()
                                        _stmt_stack[-1].append(value_166)
                                        value_167 = _storage._copy_722c8d56560652(value_166, False)
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = _Cell(value_167)
                                        _stmt_stack[-1].append(value_168)
                                        value_169 = _Cell("length")
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_168, value_169)
                                        _stmt_stack[-1].append(value_170)
                                        value_171 = _Cell(value_170)
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_165, value_171)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_173():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_174 = 0.0
                                                            value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_174,))
                                                            local_t2p_l32728_2acd1f93ee_175 = value_175
                                                            _roots.scopes[-1].append(local_t2p_l32728_2acd1f93ee_175)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_177 = local_t2p_l32717_955b451b80_7.get()
                                                            _stmt_stack[-1].append(value_177)
                                                            value_178 = _Cell(value_177)
                                                            _stmt_stack[-1].append(value_178)
                                                            value_179 = local_t2p_l32728_2acd1f93ee_175
                                                            value_180 = _storage._copy_722c8d56560652(value_179, False)
                                                            _stmt_stack[-1].append(value_180)
                                                            value_181 = _Cell(value_180)
                                                            _stmt_stack[-1].append(value_181)
                                                            value_182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_178, value_181)
                                                        value_183 = local_t2p_l32728_2acd1f93ee_175
                                                        value_184 = _storage._copy_722c8d56560652(value_183, False)
                                                        _stmt_stack[-1].append(value_184)
                                                        value_185 = value_184
                                                    value_186 = _roots.keep(value_185)
                                            with _roots.heap.statement_context:
                                                while True:
                                                    with _roots.heap.statement_context:
                                                        value_187 = local_t2p_l32717_955b451b80_7.get()
                                                        _stmt_stack[-1].append(value_187)
                                                        value_188 = _Cell(value_187)
                                                        _stmt_stack[-1].append(value_188)
                                                        value_189 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_188)
                                                        _stmt_stack[-1].append(value_189)
                                                        value_190 = _Cell(value_189)
                                                        _stmt_stack[-1].append(value_190)
                                                        value_191 = local_t2p_l32720_66c8814d1f_34.get()
                                                        _stmt_stack[-1].append(value_191)
                                                        value_192 = _Cell(value_191)
                                                        _stmt_stack[-1].append(value_192)
                                                        value_193 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_192)
                                                        _stmt_stack[-1].append(value_193)
                                                        value_194 = _Cell(value_193)
                                                        _stmt_stack[-1].append(value_194)
                                                        value_195 = _Cell("Lt")
                                                        _stmt_stack[-1].append(value_195)
                                                        value_196 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_190, value_194, value_195)
                                                        value_197 = value_196
                                                        value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_197,))
                                                        _stmt_stack[-1].append(value_198)
                                                        value_199 = _Cell(value_198)
                                                        _stmt_stack[-1].append(value_199)
                                                        value_200 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_199)
                                                        value_201 = value_200
                                                    if not value_201:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_202 = local_t2p_l32716_3dafc214a3_3.get()
                                                                    _stmt_stack[-1].append(value_202)
                                                                    value_203 = _storage._copy_722c8d56560652(value_202, False)
                                                                    _stmt_stack[-1].append(value_203)
                                                                    value_204 = _Cell(value_203)
                                                                    _stmt_stack[-1].append(value_204)
                                                                    value_205 = local_t2p_l32717_955b451b80_7.get()
                                                                    _stmt_stack[-1].append(value_205)
                                                                    value_206 = _Cell(value_205)
                                                                    _stmt_stack[-1].append(value_206)
                                                                    value_207 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_206)
                                                                    _stmt_stack[-1].append(value_207)
                                                                    value_208 = _Cell(value_207)
                                                                    _stmt_stack[-1].append(value_208)
                                                                    value_209 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_204, value_208)
                                                                    _stmt_stack[-1].append(value_209)
                                                                    local_t2p_l32729_d02ec0c9e2_209 = _roots.bind(_Cell(value_209))
                                                                with _roots.heap.statement_context:
                                                                    while True:
                                                                        try:
                                                                            value_211 = True
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        if not value_211:
                                                                            break
                                                                        try:
                                                                            with _roots.heap.statement_context:
                                                                                value_212 = local_t2p_l32729_d02ec0c9e2_209.get()
                                                                                _stmt_stack[-1].append(value_212)
                                                                                value_213 = _storage._copy_722c8d56560652(value_212, False)
                                                                                _stmt_stack[-1].append(value_213)
                                                                                value_214 = _Cell(value_213)
                                                                                _stmt_stack[-1].append(value_214)
                                                                                value_215 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_214)
                                                                                if value_215:
                                                                                    def value_216():
                                                                                        with _roots.heap.statement_context:
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_217 = _Cell("___npm_cache_packages_7989b441606d52b0566561b4777f3a386030d7a67df793e2395a3607b6e35926c779d1a5e5ed1959aabae6438681448d7ac1080e407d2126d383f24af5d84264_package_dist_clsx_mjs:9")
                                                                                                        _stmt_stack[-1].append(value_217)
                                                                                                        value_218 = _Cell("r")
                                                                                                        _stmt_stack[-1].append(value_218)
                                                                                                        value_219 = _Cell(1.0)
                                                                                                        _stmt_stack[-1].append(value_219)
                                                                                                        value_220 = _Cell("function r(e){var t,f,n=\"\";if(\"string\"==typeof e||\"number\"==typeof e)n+=e;else if(\"object\"==typeof e)if(Array.isArray(e)){var o=e.length;for(t=0;t<o;t++)e[t]&&(f=r(e[t]))&&(n&&(n+=\" \"),n+=f)}else for(f in e)e[f]&&(n&&(n+=\" \"),n+=f);return n}")
                                                                                                        _stmt_stack[-1].append(value_220)
                                                                                                        value_221 = _Cell(True)
                                                                                                        _stmt_stack[-1].append(value_221)
                                                                                                        value_222 = _Cell(True)
                                                                                                        _stmt_stack[-1].append(value_222)
                                                                                                        def value_223():
                                                                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                                                                return fn____npm_cache_packages_7989b441606d52b056_d01246f93b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                                            def clone():
                                                                                                                return value_223()
                                                                                                            return _Function(fn____npm_cache_packages_7989b441606d52b056_d01246f93b, invoke, clone, state._function_code(fn____npm_cache_packages_7989b441606d52b056_d01246f93b), (state, ))
                                                                                                        value_224 = _roots.keep(value_223())
                                                                                                        value_225 = _Cell(value_224)
                                                                                                        _stmt_stack[-1].append(value_225)
                                                                                                        value_226 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, value_217, value_218, value_219, value_220, value_221, value_222, value_225)
                                                                                                        _stmt_stack[-1].append(value_226)
                                                                                                        value_227 = _Cell(value_226)
                                                                                                        _stmt_stack[-1].append(value_227)
                                                                                                        value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                        _stmt_stack[-1].append(value_228)
                                                                                                        value_229 = _Cell(value_228)
                                                                                                        _stmt_stack[-1].append(value_229)
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_230 = local_t2p_l32716_3dafc214a3_3.get()
                                                                                                                _stmt_stack[-1].append(value_230)
                                                                                                                value_231 = _storage._copy_722c8d56560652(value_230, False)
                                                                                                                _stmt_stack[-1].append(value_231)
                                                                                                                value_232 = _Cell(value_231)
                                                                                                                _stmt_stack[-1].append(value_232)
                                                                                                                value_233 = local_t2p_l32717_955b451b80_7.get()
                                                                                                                _stmt_stack[-1].append(value_233)
                                                                                                                value_234 = _Cell(value_233)
                                                                                                                _stmt_stack[-1].append(value_234)
                                                                                                                value_235 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_234)
                                                                                                                _stmt_stack[-1].append(value_235)
                                                                                                                value_236 = _Cell(value_235)
                                                                                                                _stmt_stack[-1].append(value_236)
                                                                                                                value_237 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_232, value_236)
                                                                                                                _stmt_stack[-1].append(value_237)
                                                                                                                value_238 = _Cell(value_237)
                                                                                                                _stmt_stack[-1].append(value_238)
                                                                                                                value_239 = _roots.keep(_Vector([value_238], 1))
                                                                                                                local_t2p_l32730_396250e85e_239 = _roots.bind(_Cell(value_239))
                                                                                                            value_241 = _roots.keep(local_t2p_l32730_396250e85e_239)
                                                                                                            value_242 = value_241
                                                                                                        value_243 = _Cell(value_242)
                                                                                                        _stmt_stack[-1].append(value_243)
                                                                                                        value_244 = _Cell("r")
                                                                                                        _stmt_stack[-1].append(value_244)
                                                                                                        value_245 = _Cell(True)
                                                                                                        _stmt_stack[-1].append(value_245)
                                                                                                        value_246 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_227, value_229, value_243, value_244, value_245)
                                                                                                        _stmt_stack[-1].append(value_246)
                                                                                                        local_t2p_l32731_3f0ffd8ae4_246 = value_246
                                                                                                        _roots.scopes[-1].append(local_t2p_l32731_3f0ffd8ae4_246)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_248 = local_t2p_l32718_030f06f8d9_16.get()
                                                                                                        _stmt_stack[-1].append(value_248)
                                                                                                        value_249 = _Cell(value_248)
                                                                                                        _stmt_stack[-1].append(value_249)
                                                                                                        value_250 = local_t2p_l32731_3f0ffd8ae4_246
                                                                                                        value_251 = _storage._copy_722c8d56560652(value_250, False)
                                                                                                        _stmt_stack[-1].append(value_251)
                                                                                                        value_252 = _Cell(value_251)
                                                                                                        _stmt_stack[-1].append(value_252)
                                                                                                        value_253 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_249, value_252)
                                                                                                    value_254 = local_t2p_l32731_3f0ffd8ae4_246
                                                                                                    value_255 = _storage._copy_722c8d56560652(value_254, False)
                                                                                                    _stmt_stack[-1].append(value_255)
                                                                                                    value_256 = value_255
                                                                                                value_257 = _roots.keep(value_256)
                                                                                            local_t2p_l32729_d02ec0c9e2_209.value = _storage._store_722c8d56560652(local_t2p_l32729_d02ec0c9e2_209.value, value_257)
                                                                                    value_216()
                                                                                else:
                                                                                    def value_258():
                                                                                        with _roots.heap.statement_context:
                                                                                            raise _Break()
                                                                                    value_258()
                                                                            with _roots.heap.statement_context:
                                                                                value_259 = local_t2p_l32729_d02ec0c9e2_209.get()
                                                                                _stmt_stack[-1].append(value_259)
                                                                                value_260 = _storage._copy_722c8d56560652(value_259, False)
                                                                                _stmt_stack[-1].append(value_260)
                                                                                value_261 = _Cell(value_260)
                                                                                _stmt_stack[-1].append(value_261)
                                                                                value_262 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_261)
                                                                                if value_262:
                                                                                    def value_263():
                                                                                        with _roots.heap.statement_context:
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_264 = local_t2p_l32719_2085cf6b07_25.get()
                                                                                                            _stmt_stack[-1].append(value_264)
                                                                                                            value_265 = _Cell(value_264)
                                                                                                            _stmt_stack[-1].append(value_265)
                                                                                                            value_266 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_265)
                                                                                                            _stmt_stack[-1].append(value_266)
                                                                                                            local_t2p_l32732_c325bad780_266 = value_266
                                                                                                            _roots.scopes[-1].append(local_t2p_l32732_c325bad780_266)
                                                                                                        value_268 = local_t2p_l32732_c325bad780_266
                                                                                                        value_269 = _storage._copy_722c8d56560652(value_268, False)
                                                                                                        _stmt_stack[-1].append(value_269)
                                                                                                        value_270 = _Cell(value_269)
                                                                                                        _stmt_stack[-1].append(value_270)
                                                                                                        value_271 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_270)
                                                                                                        if value_271:
                                                                                                            with _roots.heap.scope_context:
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_273 = local_t2p_l32719_2085cf6b07_25.get()
                                                                                                                        _stmt_stack[-1].append(value_273)
                                                                                                                        value_274 = _Cell(value_273)
                                                                                                                        _stmt_stack[-1].append(value_274)
                                                                                                                        value_275 = _Cell("n")
                                                                                                                        _stmt_stack[-1].append(value_275)
                                                                                                                        value_276 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_274, value_275)
                                                                                                                        _stmt_stack[-1].append(value_276)
                                                                                                                        local_t2p_l32733_55c9a50424_276 = value_276
                                                                                                                        _roots.scopes[-1].append(local_t2p_l32733_55c9a50424_276)
                                                                                                                    with _roots.heap.scope_context:
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_278 = local_t2p_l32733_55c9a50424_276
                                                                                                                            value_279 = _storage._copy_722c8d56560652(value_278, False)
                                                                                                                            _stmt_stack[-1].append(value_279)
                                                                                                                            value_280 = _Cell(value_279)
                                                                                                                            _stmt_stack[-1].append(value_280)
                                                                                                                            value_281 = " "
                                                                                                                            value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_281,))
                                                                                                                            _stmt_stack[-1].append(value_282)
                                                                                                                            value_283 = _Cell(value_282)
                                                                                                                            _stmt_stack[-1].append(value_283)
                                                                                                                            value_284 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_280, value_283)
                                                                                                                            _stmt_stack[-1].append(value_284)
                                                                                                                            local_t2p_l32734_d8fbcc8d11_284 = value_284
                                                                                                                            _roots.scopes[-1].append(local_t2p_l32734_d8fbcc8d11_284)
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_286 = local_t2p_l32719_2085cf6b07_25.get()
                                                                                                                            _stmt_stack[-1].append(value_286)
                                                                                                                            value_287 = _Cell(value_286)
                                                                                                                            _stmt_stack[-1].append(value_287)
                                                                                                                            value_288 = local_t2p_l32734_d8fbcc8d11_284
                                                                                                                            value_289 = _storage._copy_722c8d56560652(value_288, False)
                                                                                                                            _stmt_stack[-1].append(value_289)
                                                                                                                            value_290 = _Cell(value_289)
                                                                                                                            _stmt_stack[-1].append(value_290)
                                                                                                                            value_291 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_287, value_290)
                                                                                                                        value_292 = local_t2p_l32734_d8fbcc8d11_284
                                                                                                                        value_293 = _storage._copy_722c8d56560652(value_292, False)
                                                                                                                        _stmt_stack[-1].append(value_293)
                                                                                                                        value_294 = value_293
                                                                                                                    value_295 = _roots.keep(value_294)
                                                                                                                value_296 = _roots.keep(value_295)
                                                                                                            value_272 = value_296
                                                                                                        else:
                                                                                                            value_297 = local_t2p_l32732_c325bad780_266
                                                                                                            value_298 = _storage._copy_722c8d56560652(value_297, False)
                                                                                                            _stmt_stack[-1].append(value_298)
                                                                                                            value_272 = value_298
                                                                                                        value_299 = _roots.keep(value_272)
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_300 = local_t2p_l32719_2085cf6b07_25.get()
                                                                                                            _stmt_stack[-1].append(value_300)
                                                                                                            value_301 = _Cell(value_300)
                                                                                                            _stmt_stack[-1].append(value_301)
                                                                                                            value_302 = _Cell("n")
                                                                                                            _stmt_stack[-1].append(value_302)
                                                                                                            value_303 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_301, value_302)
                                                                                                            _stmt_stack[-1].append(value_303)
                                                                                                            local_t2p_l32735_8d1c856bf7_303 = value_303
                                                                                                            _roots.scopes[-1].append(local_t2p_l32735_8d1c856bf7_303)
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_305 = local_t2p_l32735_8d1c856bf7_303
                                                                                                                value_306 = _storage._copy_722c8d56560652(value_305, False)
                                                                                                                _stmt_stack[-1].append(value_306)
                                                                                                                value_307 = _Cell(value_306)
                                                                                                                _stmt_stack[-1].append(value_307)
                                                                                                                value_308 = local_t2p_l32718_030f06f8d9_16.get()
                                                                                                                _stmt_stack[-1].append(value_308)
                                                                                                                value_309 = _Cell(value_308)
                                                                                                                _stmt_stack[-1].append(value_309)
                                                                                                                value_310 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_309)
                                                                                                                _stmt_stack[-1].append(value_310)
                                                                                                                value_311 = _Cell(value_310)
                                                                                                                _stmt_stack[-1].append(value_311)
                                                                                                                value_312 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_307, value_311)
                                                                                                                _stmt_stack[-1].append(value_312)
                                                                                                                local_t2p_l32736_cba02bdd64_312 = value_312
                                                                                                                _roots.scopes[-1].append(local_t2p_l32736_cba02bdd64_312)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_314 = local_t2p_l32719_2085cf6b07_25.get()
                                                                                                                _stmt_stack[-1].append(value_314)
                                                                                                                value_315 = _Cell(value_314)
                                                                                                                _stmt_stack[-1].append(value_315)
                                                                                                                value_316 = local_t2p_l32736_cba02bdd64_312
                                                                                                                value_317 = _storage._copy_722c8d56560652(value_316, False)
                                                                                                                _stmt_stack[-1].append(value_317)
                                                                                                                value_318 = _Cell(value_317)
                                                                                                                _stmt_stack[-1].append(value_318)
                                                                                                                value_319 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_315, value_318)
                                                                                                            value_320 = local_t2p_l32736_cba02bdd64_312
                                                                                                            value_321 = _storage._copy_722c8d56560652(value_320, False)
                                                                                                            _stmt_stack[-1].append(value_321)
                                                                                                            value_322 = value_321
                                                                                                        value_323 = _roots.keep(value_322)
                                                                                                    value_324 = _roots.keep(value_323)
                                                                                                value_325 = _roots.keep(value_324)
                                                                                            local_t2p_l32729_d02ec0c9e2_209.value = _storage._store_722c8d56560652(local_t2p_l32729_d02ec0c9e2_209.value, value_325)
                                                                                    value_263()
                                                                                else:
                                                                                    def value_326():
                                                                                        with _roots.heap.statement_context:
                                                                                            raise _Break()
                                                                                    value_326()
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
                                                                value_327 = local_t2p_l32729_d02ec0c9e2_209.get()
                                                                _stmt_stack[-1].append(value_327)
                                                                value_328 = _storage._copy_722c8d56560652(value_327, False)
                                                                _stmt_stack[-1].append(value_328)
                                                                value_329 = value_328
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_330 = local_t2p_l32717_955b451b80_7.get()
                                                                    _stmt_stack[-1].append(value_330)
                                                                    value_331 = _Cell(value_330)
                                                                    _stmt_stack[-1].append(value_331)
                                                                    value_332 = _Cell("t")
                                                                    _stmt_stack[-1].append(value_332)
                                                                    value_333 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_331, value_332)
                                                                    _stmt_stack[-1].append(value_333)
                                                                    value_334 = _Cell(value_333)
                                                                    _stmt_stack[-1].append(value_334)
                                                                    value_335 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_334)
                                                                    _stmt_stack[-1].append(value_335)
                                                                    local_t2p_l32737_d94ca9a8d2_335 = value_335
                                                                    _roots.scopes[-1].append(local_t2p_l32737_d94ca9a8d2_335)
                                                                with _roots.heap.statement_context:
                                                                    value_337 = local_t2p_l32737_d94ca9a8d2_335
                                                                    value_338 = _storage._copy_722c8d56560652(value_337, False)
                                                                    _stmt_stack[-1].append(value_338)
                                                                    value_339 = _Cell(value_338)
                                                                    _stmt_stack[-1].append(value_339)
                                                                    value_340 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_340)
                                                                    value_341 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_339, value_340)
                                                                    _stmt_stack[-1].append(value_341)
                                                                    local_t2p_l32738_5d465fa126_341 = value_341
                                                                    _roots.scopes[-1].append(local_t2p_l32738_5d465fa126_341)
                                                                with _roots.heap.statement_context:
                                                                    value_343 = local_t2p_l32717_955b451b80_7.get()
                                                                    _stmt_stack[-1].append(value_343)
                                                                    value_344 = _Cell(value_343)
                                                                    _stmt_stack[-1].append(value_344)
                                                                    value_345 = local_t2p_l32738_5d465fa126_341
                                                                    value_346 = _storage._copy_722c8d56560652(value_345, False)
                                                                    _stmt_stack[-1].append(value_346)
                                                                    value_347 = _Cell(value_346)
                                                                    _stmt_stack[-1].append(value_347)
                                                                    value_348 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_344, value_347)
                                                                value_349 = local_t2p_l32737_d94ca9a8d2_335
                                                                value_350 = _storage._copy_722c8d56560652(value_349, False)
                                                                _stmt_stack[-1].append(value_350)
                                                                value_351 = value_350
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_173()
                                else:
                                    with _roots.heap.statement_context:
                                        def value_352():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_353 = local_t2p_l32716_3dafc214a3_3.get()
                                                    _stmt_stack[-1].append(value_353)
                                                    value_354 = _storage._copy_722c8d56560652(value_353, False)
                                                    _stmt_stack[-1].append(value_354)
                                                    value_355 = _Cell(value_354)
                                                    _stmt_stack[-1].append(value_355)
                                                    value_356 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsForInStart_315618____9b34f5d60d(state, value_355)
                                                    _stmt_stack[-1].append(value_356)
                                                    local_t2p_l32739_d4c84bf629_356 = value_356
                                                    _roots.scopes[-1].append(local_t2p_l32739_d4c84bf629_356)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                            value_358 = local_t2p_l32739_d4c84bf629_356
                                                            value_359 = _storage._copy_722c8d56560652(value_358, False)
                                                            _stmt_stack[-1].append(value_359)
                                                            value_360 = _Cell(value_359)
                                                            _stmt_stack[-1].append(value_360)
                                                            value_361 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInNext_319420____b5da7105ac(state, value_360)
                                                            value_362 = value_361
                                                        if not value_362:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_363 = local_t2p_l32718_030f06f8d9_16.get()
                                                                _stmt_stack[-1].append(value_363)
                                                                value_364 = _Cell(value_363)
                                                                _stmt_stack[-1].append(value_364)
                                                                value_365 = local_t2p_l32739_d4c84bf629_356
                                                                value_366 = _storage._copy_722c8d56560652(value_365, False)
                                                                _stmt_stack[-1].append(value_366)
                                                                value_367 = _Cell(value_366)
                                                                _stmt_stack[-1].append(value_367)
                                                                value_368 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForInValue_319996____3dbe6c9bc2(state, value_367)
                                                                _stmt_stack[-1].append(value_368)
                                                                value_369 = _Cell(value_368)
                                                                _stmt_stack[-1].append(value_369)
                                                                value_370 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_364, value_369)
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_371 = local_t2p_l32716_3dafc214a3_3.get()
                                                                        _stmt_stack[-1].append(value_371)
                                                                        value_372 = _storage._copy_722c8d56560652(value_371, False)
                                                                        _stmt_stack[-1].append(value_372)
                                                                        value_373 = _Cell(value_372)
                                                                        _stmt_stack[-1].append(value_373)
                                                                        value_374 = local_t2p_l32718_030f06f8d9_16.get()
                                                                        _stmt_stack[-1].append(value_374)
                                                                        value_375 = _Cell(value_374)
                                                                        _stmt_stack[-1].append(value_375)
                                                                        value_376 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_375)
                                                                        _stmt_stack[-1].append(value_376)
                                                                        value_377 = _Cell(value_376)
                                                                        _stmt_stack[-1].append(value_377)
                                                                        value_378 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_373, value_377)
                                                                        _stmt_stack[-1].append(value_378)
                                                                        local_t2p_l32740_a562d9a4ea_378 = value_378
                                                                        _roots.scopes[-1].append(local_t2p_l32740_a562d9a4ea_378)
                                                                    value_380 = local_t2p_l32740_a562d9a4ea_378
                                                                    value_381 = _storage._copy_722c8d56560652(value_380, False)
                                                                    _stmt_stack[-1].append(value_381)
                                                                    value_382 = _Cell(value_381)
                                                                    _stmt_stack[-1].append(value_382)
                                                                    value_383 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_382)
                                                                    if value_383:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_385 = local_t2p_l32719_2085cf6b07_25.get()
                                                                                        _stmt_stack[-1].append(value_385)
                                                                                        value_386 = _Cell(value_385)
                                                                                        _stmt_stack[-1].append(value_386)
                                                                                        value_387 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_386)
                                                                                        _stmt_stack[-1].append(value_387)
                                                                                        local_t2p_l32741_ebfd7c5561_387 = value_387
                                                                                        _roots.scopes[-1].append(local_t2p_l32741_ebfd7c5561_387)
                                                                                    value_389 = local_t2p_l32741_ebfd7c5561_387
                                                                                    value_390 = _storage._copy_722c8d56560652(value_389, False)
                                                                                    _stmt_stack[-1].append(value_390)
                                                                                    value_391 = _Cell(value_390)
                                                                                    _stmt_stack[-1].append(value_391)
                                                                                    value_392 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_391)
                                                                                    if value_392:
                                                                                        def value_394():
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_395 = local_t2p_l32719_2085cf6b07_25.get()
                                                                                                        _stmt_stack[-1].append(value_395)
                                                                                                        value_396 = _Cell(value_395)
                                                                                                        _stmt_stack[-1].append(value_396)
                                                                                                        value_397 = _Cell("n")
                                                                                                        _stmt_stack[-1].append(value_397)
                                                                                                        value_398 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_396, value_397)
                                                                                                        _stmt_stack[-1].append(value_398)
                                                                                                        local_t2p_l32742_66c14c629e_398 = value_398
                                                                                                        _roots.scopes[-1].append(local_t2p_l32742_66c14c629e_398)
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_400 = local_t2p_l32742_66c14c629e_398
                                                                                                            value_401 = _storage._copy_722c8d56560652(value_400, False)
                                                                                                            _stmt_stack[-1].append(value_401)
                                                                                                            value_402 = _Cell(value_401)
                                                                                                            _stmt_stack[-1].append(value_402)
                                                                                                            value_403 = " "
                                                                                                            value_404 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_403,))
                                                                                                            _stmt_stack[-1].append(value_404)
                                                                                                            value_405 = _Cell(value_404)
                                                                                                            _stmt_stack[-1].append(value_405)
                                                                                                            value_406 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_402, value_405)
                                                                                                            _stmt_stack[-1].append(value_406)
                                                                                                            local_t2p_l32743_2898ee04ee_406 = value_406
                                                                                                            _roots.scopes[-1].append(local_t2p_l32743_2898ee04ee_406)
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_408 = local_t2p_l32719_2085cf6b07_25.get()
                                                                                                            _stmt_stack[-1].append(value_408)
                                                                                                            value_409 = _Cell(value_408)
                                                                                                            _stmt_stack[-1].append(value_409)
                                                                                                            value_410 = local_t2p_l32743_2898ee04ee_406
                                                                                                            value_411 = _storage._copy_722c8d56560652(value_410, False)
                                                                                                            _stmt_stack[-1].append(value_411)
                                                                                                            value_412 = _Cell(value_411)
                                                                                                            _stmt_stack[-1].append(value_412)
                                                                                                            value_413 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_409, value_412)
                                                                                                        value_414 = local_t2p_l32743_2898ee04ee_406
                                                                                                        value_415 = _storage._copy_722c8d56560652(value_414, False)
                                                                                                        _stmt_stack[-1].append(value_415)
                                                                                                        value_416 = value_415
                                                                                                    value_417 = _roots.keep(value_416)
                                                                                                value_418 = _roots.keep(value_417)
                                                                                            return value_418
                                                                                        value_419 = _roots.keep(value_394())
                                                                                        value_393 = value_419
                                                                                    else:
                                                                                        value_420 = local_t2p_l32741_ebfd7c5561_387
                                                                                        value_421 = _storage._copy_722c8d56560652(value_420, False)
                                                                                        _stmt_stack[-1].append(value_421)
                                                                                        value_393 = value_421
                                                                                    value_422 = _roots.keep(value_393)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_423 = local_t2p_l32719_2085cf6b07_25.get()
                                                                                        _stmt_stack[-1].append(value_423)
                                                                                        value_424 = _Cell(value_423)
                                                                                        _stmt_stack[-1].append(value_424)
                                                                                        value_425 = _Cell("n")
                                                                                        _stmt_stack[-1].append(value_425)
                                                                                        value_426 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_424, value_425)
                                                                                        _stmt_stack[-1].append(value_426)
                                                                                        local_t2p_l32744_cd7a2052ba_426 = _roots.bind(_Cell(value_426))
                                                                                    def value_428():
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_429 = local_t2p_l32744_cd7a2052ba_426.get()
                                                                                                _stmt_stack[-1].append(value_429)
                                                                                                value_430 = _storage._copy_722c8d56560652(value_429, False)
                                                                                                _stmt_stack[-1].append(value_430)
                                                                                                value_431 = _Cell(value_430)
                                                                                                _stmt_stack[-1].append(value_431)
                                                                                                value_432 = local_t2p_l32718_030f06f8d9_16.get()
                                                                                                _stmt_stack[-1].append(value_432)
                                                                                                value_433 = _Cell(value_432)
                                                                                                _stmt_stack[-1].append(value_433)
                                                                                                value_434 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_433)
                                                                                                _stmt_stack[-1].append(value_434)
                                                                                                value_435 = _Cell(value_434)
                                                                                                _stmt_stack[-1].append(value_435)
                                                                                                value_436 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_431, value_435)
                                                                                                _stmt_stack[-1].append(value_436)
                                                                                                local_t2p_l32745_45271b285b_436 = value_436
                                                                                                _roots.scopes[-1].append(local_t2p_l32745_45271b285b_436)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_438 = local_t2p_l32719_2085cf6b07_25.get()
                                                                                                _stmt_stack[-1].append(value_438)
                                                                                                value_439 = _Cell(value_438)
                                                                                                _stmt_stack[-1].append(value_439)
                                                                                                value_440 = local_t2p_l32745_45271b285b_436
                                                                                                value_441 = _storage._copy_722c8d56560652(value_440, False)
                                                                                                _stmt_stack[-1].append(value_441)
                                                                                                value_442 = _Cell(value_441)
                                                                                                _stmt_stack[-1].append(value_442)
                                                                                                value_443 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_439, value_442)
                                                                                            value_444 = local_t2p_l32745_45271b285b_436
                                                                                            value_445 = _storage._copy_722c8d56560652(value_444, False)
                                                                                            _stmt_stack[-1].append(value_445)
                                                                                            value_446 = value_445
                                                                                        return value_446
                                                                                    value_447 = _roots.keep(value_428())
                                                                                    value_448 = value_447
                                                                                value_449 = _roots.keep(value_448)
                                                                            value_450 = _roots.keep(value_449)
                                                                        value_384 = value_450
                                                                    else:
                                                                        value_451 = local_t2p_l32740_a562d9a4ea_378
                                                                        value_452 = _storage._copy_722c8d56560652(value_451, False)
                                                                        _stmt_stack[-1].append(value_452)
                                                                        value_384 = value_452
                                                                    value_453 = _roots.keep(value_384)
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
                                        value_352()
                        else:
                            pass
            _stmt_stack.append([])
            try:
                value_454 = local_t2p_l32719_2085cf6b07_25.get()
                _stmt_stack[-1].append(value_454)
                value_455 = _Cell(value_454)
                _stmt_stack[-1].append(value_455)
                value_456 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_455)
                _stmt_stack[-1].append(value_456)
                _roots.operands[0].append(value_456)
                return value_456
            except (_Return, _Thrown) as _stmt_error:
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
                value_457 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_457)
                return value_457
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_7989b441606d52b056_c9d317078f = False
def fn____npm_cache_packages_7989b441606d52b056_c9d317078f(state, local_t2p_l32746_78e349cbd6_0, local_t2p_l32747_46266c3521_1, local_t2p_l32748_ca1a9febe1_2):
    "Generated function: fn____npm_cache_packages_7989b441606d52b056_c9d317078f"
    global _linked_fn____npm_cache_packages_7989b441606d52b056_c9d317078f, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_e6a74994bc62, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_7989b441606d52b056_c9d317078f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import arguments_676cb3286c as unit_e6a74994bc62
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_7989b441606d52b056_c9d317078f = True
    with state._heap.frame(state, (local_t2p_l32746_78e349cbd6_0, local_t2p_l32747_46266c3521_1, local_t2p_l32748_ca1a9febe1_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("arguments")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l32749_91a9657092_6 = _roots.bind(_Cell(value_6))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l32749_91a9657092_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32747_46266c3521_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    try:
                        value_12 = _Vector([], 0)
                        local_t2p_l32750_2c67ebc706_12 = _roots.bind(_Cell(value_12))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = _roots.keep(local_t2p_l32750_2c67ebc706_12)
                    value_15 = value_14
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_e6a74994bc62.fn_t2p_rt_arguments_ts_jsArgumentsNew_423___80573e0885(state, value_11, value_16, value_17, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = _Cell("e")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l32751_85abbd407a_25 = _roots.bind(_Cell(value_25))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l32751_85abbd407a_25.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = _Cell("t")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l32752_bdaffa36d7_34 = _roots.bind(_Cell(value_34))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l32752_bdaffa36d7_34.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_37, value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = _Cell("f")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                local_t2p_l32753_41bb98866d_43 = _roots.bind(_Cell(value_43))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l32753_41bb98866d_43.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_46, value_48)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = _Cell("n")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(True)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                local_t2p_l32754_755779e9f6_52 = _roots.bind(_Cell(value_52))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l32754_755779e9f6_52.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = _Cell("o")
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(True)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_59, value_60)
                _stmt_stack[-1].append(value_61)
                local_t2p_l32755_26cb58eccf_61 = value_61
                _roots.scopes[-1].append(local_t2p_l32755_26cb58eccf_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l32755_26cb58eccf_61
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_64, value_66)
            except (_Return, _Thrown) as _stmt_error:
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
                _stmt_stack.append([])
                try:
                    value_68 = local_t2p_l32753_41bb98866d_43.get()
                    _stmt_stack[-1].append(value_68)
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = 0.0
                    value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_70,))
                    _stmt_stack[-1].append(value_71)
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_69, value_72)
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    value_74 = local_t2p_l32754_755779e9f6_52.get()
                    _stmt_stack[-1].append(value_74)
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = ""
                    value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                    _stmt_stack[-1].append(value_77)
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_75, value_78)
                except (_Return, _Thrown) as _stmt_error:
                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                        _stmt_stack[-2].append(_stmt_error.value)
                    raise
                finally:
                    _stmt_stack.pop()
                    if _stmt_heap.tables:
                        _stmt_heap.work += 1
                        if _stmt_heap.work >= _stmt_heap._poll_at:
                            _stmt_heap.collect()
                _stmt_stack.append([])
                try:
                    value_80 = local_t2p_l32755_26cb58eccf_61
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = local_t2p_l32749_91a9657092_6.get()
                    _stmt_stack[-1].append(value_82)
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = _Cell("arguments")
                    _stmt_stack[-1].append(value_84)
                    value_85 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_83, value_84)
                    _stmt_stack[-1].append(value_85)
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = _Cell("length")
                    _stmt_stack[-1].append(value_87)
                    value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_86, value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = _Cell(value_88)
                    _stmt_stack[-1].append(value_89)
                    value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_81, value_89)
                except (_Return, _Thrown) as _stmt_error:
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
                            value_91 = local_t2p_l32753_41bb98866d_43.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l32755_26cb58eccf_61
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell("Lt")
                            _stmt_stack[-1].append(value_99)
                            value_100 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_94, value_98, value_99)
                            value_101 = value_100
                            value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_101,))
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_103)
                            value_105 = value_104
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        if not value_105:
                            break
                        try:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_106():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_107 = local_t2p_l32749_91a9657092_6.get()
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = _Cell(value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = _Cell("arguments")
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_108, value_109)
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(value_110)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = local_t2p_l32753_41bb98866d_43.get()
                                                        _stmt_stack[-1].append(value_112)
                                                        value_113 = _Cell(value_112)
                                                        _stmt_stack[-1].append(value_113)
                                                        value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113)
                                                        _stmt_stack[-1].append(value_114)
                                                        value_115 = _Cell(value_114)
                                                        _stmt_stack[-1].append(value_115)
                                                        value_116 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_111, value_115)
                                                        _stmt_stack[-1].append(value_116)
                                                        local_t2p_l32756_98c77e4a01_116 = value_116
                                                        _roots.scopes[-1].append(local_t2p_l32756_98c77e4a01_116)
                                                    with _roots.heap.statement_context:
                                                        value_118 = local_t2p_l32751_85abbd407a_25.get()
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = _Cell(value_118)
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = local_t2p_l32756_98c77e4a01_116
                                                        value_121 = _storage._copy_722c8d56560652(value_120, False)
                                                        _stmt_stack[-1].append(value_121)
                                                        value_122 = _Cell(value_121)
                                                        _stmt_stack[-1].append(value_122)
                                                        value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_119, value_122)
                                                    value_124 = local_t2p_l32756_98c77e4a01_116
                                                    value_125 = _storage._copy_722c8d56560652(value_124, False)
                                                    _stmt_stack[-1].append(value_125)
                                                    value_126 = value_125
                                                value_127 = _roots.keep(value_126)
                                            return value_127
                                        value_128 = _roots.keep(value_106())
                                        local_t2p_l32757_4ffe11f5ce_128 = _roots.bind(_Cell(value_128))
                                    with _roots.heap.statement_context:
                                        while True:
                                            try:
                                                value_130 = True
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                            if not value_130:
                                                break
                                            try:
                                                def value_131():
                                                    with _roots.heap.statement_context:
                                                        value_132 = local_t2p_l32757_4ffe11f5ce_128.get()
                                                        _stmt_stack[-1].append(value_132)
                                                        value_133 = _storage._copy_722c8d56560652(value_132, False)
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = _Cell(value_133)
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_134)
                                                        if value_135:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_136 = _Cell("___npm_cache_packages_7989b441606d52b0566561b4777f3a386030d7a67df793e2395a3607b6e35926c779d1a5e5ed1959aabae6438681448d7ac1080e407d2126d383f24af5d84264_package_dist_clsx_mjs:9")
                                                                            _stmt_stack[-1].append(value_136)
                                                                            value_137 = _Cell("r")
                                                                            _stmt_stack[-1].append(value_137)
                                                                            value_138 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_138)
                                                                            value_139 = _Cell("function r(e){var t,f,n=\"\";if(\"string\"==typeof e||\"number\"==typeof e)n+=e;else if(\"object\"==typeof e)if(Array.isArray(e)){var o=e.length;for(t=0;t<o;t++)e[t]&&(f=r(e[t]))&&(n&&(n+=\" \"),n+=f)}else for(f in e)e[f]&&(n&&(n+=\" \"),n+=f);return n}")
                                                                            _stmt_stack[-1].append(value_139)
                                                                            value_140 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_140)
                                                                            value_141 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_141)
                                                                            def value_142():
                                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                                    return fn____npm_cache_packages_7989b441606d52b056_d01246f93b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                def clone():
                                                                                    return value_142()
                                                                                return _Function(fn____npm_cache_packages_7989b441606d52b056_d01246f93b, invoke, clone, state._function_code(fn____npm_cache_packages_7989b441606d52b056_d01246f93b), (state, ))
                                                                            value_143 = _roots.keep(value_142())
                                                                            value_144 = _Cell(value_143)
                                                                            _stmt_stack[-1].append(value_144)
                                                                            value_145 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, value_136, value_137, value_138, value_139, value_140, value_141, value_144)
                                                                            _stmt_stack[-1].append(value_145)
                                                                            value_146 = _Cell(value_145)
                                                                            _stmt_stack[-1].append(value_146)
                                                                            value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_147)
                                                                            value_148 = _Cell(value_147)
                                                                            _stmt_stack[-1].append(value_148)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_149 = local_t2p_l32751_85abbd407a_25.get()
                                                                                    _stmt_stack[-1].append(value_149)
                                                                                    value_150 = _Cell(value_149)
                                                                                    _stmt_stack[-1].append(value_150)
                                                                                    value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150)
                                                                                    _stmt_stack[-1].append(value_151)
                                                                                    value_152 = _Cell(value_151)
                                                                                    _stmt_stack[-1].append(value_152)
                                                                                    value_153 = _roots.keep(_Vector([value_152], 1))
                                                                                    local_t2p_l32758_1e26cebe1e_153 = _roots.bind(_Cell(value_153))
                                                                                value_155 = _roots.keep(local_t2p_l32758_1e26cebe1e_153)
                                                                                value_156 = value_155
                                                                            value_157 = _Cell(value_156)
                                                                            _stmt_stack[-1].append(value_157)
                                                                            value_158 = _Cell("r")
                                                                            _stmt_stack[-1].append(value_158)
                                                                            value_159 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_159)
                                                                            value_160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_146, value_148, value_157, value_158, value_159)
                                                                            _stmt_stack[-1].append(value_160)
                                                                            local_t2p_l32759_2b6d1f0c63_160 = value_160
                                                                            _roots.scopes[-1].append(local_t2p_l32759_2b6d1f0c63_160)
                                                                        with _roots.heap.statement_context:
                                                                            value_162 = local_t2p_l32752_bdaffa36d7_34.get()
                                                                            _stmt_stack[-1].append(value_162)
                                                                            value_163 = _Cell(value_162)
                                                                            _stmt_stack[-1].append(value_163)
                                                                            value_164 = local_t2p_l32759_2b6d1f0c63_160
                                                                            value_165 = _storage._copy_722c8d56560652(value_164, False)
                                                                            _stmt_stack[-1].append(value_165)
                                                                            value_166 = _Cell(value_165)
                                                                            _stmt_stack[-1].append(value_166)
                                                                            value_167 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_163, value_166)
                                                                        value_168 = local_t2p_l32759_2b6d1f0c63_160
                                                                        value_169 = _storage._copy_722c8d56560652(value_168, False)
                                                                        _stmt_stack[-1].append(value_169)
                                                                        value_170 = value_169
                                                                    value_171 = _roots.keep(value_170)
                                                                local_t2p_l32757_4ffe11f5ce_128.value = _storage._store_722c8d56560652(local_t2p_l32757_4ffe11f5ce_128.value, value_171)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                raise _Break()
                                                    with _roots.heap.statement_context:
                                                        value_172 = local_t2p_l32757_4ffe11f5ce_128.get()
                                                        _stmt_stack[-1].append(value_172)
                                                        value_173 = _storage._copy_722c8d56560652(value_172, False)
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = _Cell(value_173)
                                                        _stmt_stack[-1].append(value_174)
                                                        value_175 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_174)
                                                        if value_175:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_176 = local_t2p_l32754_755779e9f6_52.get()
                                                                                _stmt_stack[-1].append(value_176)
                                                                                value_177 = _Cell(value_176)
                                                                                _stmt_stack[-1].append(value_177)
                                                                                value_178 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_177)
                                                                                _stmt_stack[-1].append(value_178)
                                                                                local_t2p_l32760_da7c2d5db4_178 = value_178
                                                                                _roots.scopes[-1].append(local_t2p_l32760_da7c2d5db4_178)
                                                                            value_180 = local_t2p_l32760_da7c2d5db4_178
                                                                            value_181 = _storage._copy_722c8d56560652(value_180, False)
                                                                            _stmt_stack[-1].append(value_181)
                                                                            value_182 = _Cell(value_181)
                                                                            _stmt_stack[-1].append(value_182)
                                                                            value_183 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_182)
                                                                            if value_183:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_185 = local_t2p_l32754_755779e9f6_52.get()
                                                                                            _stmt_stack[-1].append(value_185)
                                                                                            value_186 = _Cell(value_185)
                                                                                            _stmt_stack[-1].append(value_186)
                                                                                            value_187 = _Cell("n")
                                                                                            _stmt_stack[-1].append(value_187)
                                                                                            value_188 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_186, value_187)
                                                                                            _stmt_stack[-1].append(value_188)
                                                                                            local_t2p_l32761_bfe63a673b_188 = value_188
                                                                                            _roots.scopes[-1].append(local_t2p_l32761_bfe63a673b_188)
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_190 = local_t2p_l32761_bfe63a673b_188
                                                                                                value_191 = _storage._copy_722c8d56560652(value_190, False)
                                                                                                _stmt_stack[-1].append(value_191)
                                                                                                value_192 = _Cell(value_191)
                                                                                                _stmt_stack[-1].append(value_192)
                                                                                                value_193 = " "
                                                                                                value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_193,))
                                                                                                _stmt_stack[-1].append(value_194)
                                                                                                value_195 = _Cell(value_194)
                                                                                                _stmt_stack[-1].append(value_195)
                                                                                                value_196 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_192, value_195)
                                                                                                _stmt_stack[-1].append(value_196)
                                                                                                local_t2p_l32762_cb7103744c_196 = value_196
                                                                                                _roots.scopes[-1].append(local_t2p_l32762_cb7103744c_196)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_198 = local_t2p_l32754_755779e9f6_52.get()
                                                                                                _stmt_stack[-1].append(value_198)
                                                                                                value_199 = _Cell(value_198)
                                                                                                _stmt_stack[-1].append(value_199)
                                                                                                value_200 = local_t2p_l32762_cb7103744c_196
                                                                                                value_201 = _storage._copy_722c8d56560652(value_200, False)
                                                                                                _stmt_stack[-1].append(value_201)
                                                                                                value_202 = _Cell(value_201)
                                                                                                _stmt_stack[-1].append(value_202)
                                                                                                value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_199, value_202)
                                                                                            value_204 = local_t2p_l32762_cb7103744c_196
                                                                                            value_205 = _storage._copy_722c8d56560652(value_204, False)
                                                                                            _stmt_stack[-1].append(value_205)
                                                                                            value_206 = value_205
                                                                                        value_207 = _roots.keep(value_206)
                                                                                    value_208 = _roots.keep(value_207)
                                                                                value_184 = value_208
                                                                            else:
                                                                                value_209 = local_t2p_l32760_da7c2d5db4_178
                                                                                value_210 = _storage._copy_722c8d56560652(value_209, False)
                                                                                _stmt_stack[-1].append(value_210)
                                                                                value_184 = value_210
                                                                            value_211 = _roots.keep(value_184)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_212 = local_t2p_l32754_755779e9f6_52.get()
                                                                                _stmt_stack[-1].append(value_212)
                                                                                value_213 = _Cell(value_212)
                                                                                _stmt_stack[-1].append(value_213)
                                                                                value_214 = _Cell("n")
                                                                                _stmt_stack[-1].append(value_214)
                                                                                value_215 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_213, value_214)
                                                                                _stmt_stack[-1].append(value_215)
                                                                                local_t2p_l32763_5896c904c6_215 = value_215
                                                                                _roots.scopes[-1].append(local_t2p_l32763_5896c904c6_215)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_217 = local_t2p_l32763_5896c904c6_215
                                                                                    value_218 = _storage._copy_722c8d56560652(value_217, False)
                                                                                    _stmt_stack[-1].append(value_218)
                                                                                    value_219 = _Cell(value_218)
                                                                                    _stmt_stack[-1].append(value_219)
                                                                                    value_220 = local_t2p_l32752_bdaffa36d7_34.get()
                                                                                    _stmt_stack[-1].append(value_220)
                                                                                    value_221 = _Cell(value_220)
                                                                                    _stmt_stack[-1].append(value_221)
                                                                                    value_222 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_221)
                                                                                    _stmt_stack[-1].append(value_222)
                                                                                    value_223 = _Cell(value_222)
                                                                                    _stmt_stack[-1].append(value_223)
                                                                                    value_224 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_219, value_223)
                                                                                    _stmt_stack[-1].append(value_224)
                                                                                    local_t2p_l32764_597c60e636_224 = value_224
                                                                                    _roots.scopes[-1].append(local_t2p_l32764_597c60e636_224)
                                                                                with _roots.heap.statement_context:
                                                                                    value_226 = local_t2p_l32754_755779e9f6_52.get()
                                                                                    _stmt_stack[-1].append(value_226)
                                                                                    value_227 = _Cell(value_226)
                                                                                    _stmt_stack[-1].append(value_227)
                                                                                    value_228 = local_t2p_l32764_597c60e636_224
                                                                                    value_229 = _storage._copy_722c8d56560652(value_228, False)
                                                                                    _stmt_stack[-1].append(value_229)
                                                                                    value_230 = _Cell(value_229)
                                                                                    _stmt_stack[-1].append(value_230)
                                                                                    value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_227, value_230)
                                                                                value_232 = local_t2p_l32764_597c60e636_224
                                                                                value_233 = _storage._copy_722c8d56560652(value_232, False)
                                                                                _stmt_stack[-1].append(value_233)
                                                                                value_234 = value_233
                                                                            value_235 = _roots.keep(value_234)
                                                                        value_236 = _roots.keep(value_235)
                                                                    value_237 = _roots.keep(value_236)
                                                                local_t2p_l32757_4ffe11f5ce_128.value = _storage._store_722c8d56560652(local_t2p_l32757_4ffe11f5ce_128.value, value_237)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                raise _Break()
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                                value_131()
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
                                    value_238 = local_t2p_l32757_4ffe11f5ce_128.get()
                                    _stmt_stack[-1].append(value_238)
                                    value_239 = _storage._copy_722c8d56560652(value_238, False)
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = value_239
                        except _Continue:
                            pass
                        except _Break:
                            break
                        try:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_241 = local_t2p_l32753_41bb98866d_43.get()
                                        _stmt_stack[-1].append(value_241)
                                        value_242 = _Cell(value_241)
                                        _stmt_stack[-1].append(value_242)
                                        value_243 = _Cell("f")
                                        _stmt_stack[-1].append(value_243)
                                        value_244 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_242, value_243)
                                        _stmt_stack[-1].append(value_244)
                                        value_245 = _Cell(value_244)
                                        _stmt_stack[-1].append(value_245)
                                        value_246 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_245)
                                        _stmt_stack[-1].append(value_246)
                                        local_t2p_l32765_a6720ee06f_246 = value_246
                                        _roots.scopes[-1].append(local_t2p_l32765_a6720ee06f_246)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_248 = local_t2p_l32765_a6720ee06f_246
                                        value_249 = _storage._copy_722c8d56560652(value_248, False)
                                        _stmt_stack[-1].append(value_249)
                                        value_250 = _Cell(value_249)
                                        _stmt_stack[-1].append(value_250)
                                        value_251 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_251)
                                        value_252 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_250, value_251)
                                        _stmt_stack[-1].append(value_252)
                                        local_t2p_l32766_85fb17599b_252 = value_252
                                        _roots.scopes[-1].append(local_t2p_l32766_85fb17599b_252)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_254 = local_t2p_l32753_41bb98866d_43.get()
                                        _stmt_stack[-1].append(value_254)
                                        value_255 = _Cell(value_254)
                                        _stmt_stack[-1].append(value_255)
                                        value_256 = local_t2p_l32766_85fb17599b_252
                                        value_257 = _storage._copy_722c8d56560652(value_256, False)
                                        _stmt_stack[-1].append(value_257)
                                        value_258 = _Cell(value_257)
                                        _stmt_stack[-1].append(value_258)
                                        value_259 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_255, value_258)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_260 = local_t2p_l32765_a6720ee06f_246
                                    value_261 = _storage._copy_722c8d56560652(value_260, False)
                                    _stmt_stack[-1].append(value_261)
                                    value_262 = value_261
                            except (_Return, _Thrown) as _stmt_error:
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
                            continue
                        except _Break:
                            break
            _stmt_stack.append([])
            try:
                value_263 = local_t2p_l32754_755779e9f6_52.get()
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell(value_263)
                _stmt_stack[-1].append(value_264)
                value_265 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_264)
                _stmt_stack[-1].append(value_265)
                _roots.operands[0].append(value_265)
                return value_265
            except (_Return, _Thrown) as _stmt_error:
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
                value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_266)
                return value_266
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_7989b441606d52b056_9190ce210e = False
def fn____npm_cache_packages_7989b441606d52b056_9190ce210e(state) -> None:
    "Generated function: fn____npm_cache_packages_7989b441606d52b056_9190ce210e"
    global _linked_fn____npm_cache_packages_7989b441606d52b056_9190ce210e, unit_73e301235121, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_7989b441606d52b056_9190ce210e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_7989b441606d52b056_9190ce210e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_7989b441606d52b056_522a31b105.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("___npm_cache_packages_7989b441606d52b0566561b4777f3a386030d7a67df793e2395a3607b6e35926c779d1a5e5ed1959aabae6438681448d7ac1080e407d2126d383f24af5d84264_package_dist_clsx_mjs:257")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("clsx")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(0.0)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("function clsx(){for(var e,t,f=0,n=\"\",o=arguments.length;f<o;f++)(e=arguments[f])&&(t=r(e))&&(n&&(n+=\" \"),n+=t);return n}")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                def value_9():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_7989b441606d52b056_b2991b9b36(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_9()
                    return _Function(fn____npm_cache_packages_7989b441606d52b056_b2991b9b36, invoke, clone, state._function_code(fn____npm_cache_packages_7989b441606d52b056_b2991b9b36), (state, ))
                value_10 = _roots.keep(value_9())
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, value_3, value_4, value_5, value_6, value_7, value_8, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_13)
            except (_Return, _Thrown) as _stmt_error:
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

def fn____npm_cache_packages_7989b441606d52b056_e1fd9e41c4(state):
    "Generated function: fn____npm_cache_packages_7989b441606d52b056_e1fd9e41c4"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l32767_c7d08e55ba_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l32767_c7d08e55ba_1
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

_linked_fn____npm_cache_packages_7989b441606d52b056_c5efc22a4e = False
def fn____npm_cache_packages_7989b441606d52b056_c5efc22a4e(state) -> None:
    "Generated function: fn____npm_cache_packages_7989b441606d52b056_c5efc22a4e"
    global _linked_fn____npm_cache_packages_7989b441606d52b056_c5efc22a4e, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_7989b441606d52b056_c5efc22a4e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_7989b441606d52b056_c5efc22a4e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_7989b441606d52b056_9c6841c317.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = state.global____npm_cache_packages_7989b441606d52b056_9c6841c317.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global____npm_cache_packages_7989b441606d52b056_9c6841c317.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_7989b441606d52b056_69159427f1 = False
def fn____npm_cache_packages_7989b441606d52b056_69159427f1(state):
    "Generated function: fn____npm_cache_packages_7989b441606d52b056_69159427f1"
    global _linked_fn____npm_cache_packages_7989b441606d52b056_69159427f1, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_7989b441606d52b056_69159427f1:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_7989b441606d52b056_69159427f1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("clsx")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_7989b441606d52b056_9c6841c317.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("clsx_257")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn____npm_cache_packages_7989b441606d52b056_8ed7ffb505(state)
                    def clone():
                        return value_5()
                    return _Function(fn____npm_cache_packages_7989b441606d52b056_8ed7ffb505, invoke, clone, state._function_code(fn____npm_cache_packages_7989b441606d52b056_8ed7ffb505), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("default")
                _stmt_stack[-1].append(value_10)
                value_11 = state.global____npm_cache_packages_7989b441606d52b056_9c6841c317.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("t2p_default_export_value")
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke():
                        return fn____npm_cache_packages_7989b441606d52b056_51e2bf263a(state)
                    def clone():
                        return value_14()
                    return _Function(fn____npm_cache_packages_7989b441606d52b056_51e2bf263a, invoke, clone, state._function_code(fn____npm_cache_packages_7989b441606d52b056_51e2bf263a), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_10, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _roots.keep(_Vector([value_9, value_18], 2))
                local_t2p_l32768_74b46e9433_19 = _roots.bind(_Cell(value_19))
            except (_Return, _Thrown) as _stmt_error:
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
                value_21 = local_t2p_l32768_74b46e9433_19
                _roots.operands[0].append(value_21)
                return value_21
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_7989b441606d52b056_41bbf10add(state):
    "Generated function: fn____npm_cache_packages_7989b441606d52b056_41bbf10add"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l32769_073146fe5f_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l32769_073146fe5f_1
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

_linked_fn____npm_cache_packages_7989b441606d52b056_d01246f93b = False
def fn____npm_cache_packages_7989b441606d52b056_d01246f93b(state, local_t2p_l32770_eef7ab76f2_0, local_t2p_l32771_ffd6d72ce5_1, local_t2p_l32772_83d5fec216_2, local_t2p_l32773_f4970e6926_3):
    "Generated function: fn____npm_cache_packages_7989b441606d52b056_d01246f93b"
    global _linked_fn____npm_cache_packages_7989b441606d52b056_d01246f93b, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_7989b441606d52b056_d01246f93b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_7989b441606d52b056_d01246f93b = True
    with state._heap.frame(state, (local_t2p_l32770_eef7ab76f2_0, local_t2p_l32771_ffd6d72ce5_1, local_t2p_l32772_83d5fec216_2, local_t2p_l32773_f4970e6926_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l32771_ffd6d72ce5_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l32773_f4970e6926_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32770_eef7ab76f2_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l32773_f4970e6926_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = fn____npm_cache_packages_7989b441606d52b056_018242b2ee(state, value_7, value_9, value_12, value_17)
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

def fn____npm_cache_packages_7989b441606d52b056_b2991b9b36(state, local_t2p_l32774_577571ff55_0, local_t2p_l32775_d057feb8ae_1, local_t2p_l32776_3f135821da_2, local_t2p_l32777_26a0972baf_3):
    "Generated function: fn____npm_cache_packages_7989b441606d52b056_b2991b9b36"
    with state._heap.frame(state, (local_t2p_l32774_577571ff55_0, local_t2p_l32775_d057feb8ae_1, local_t2p_l32776_3f135821da_2, local_t2p_l32777_26a0972baf_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l32775_d057feb8ae_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _storage._copy_722c8d56560652(value_5, False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l32777_26a0972baf_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l32774_577571ff55_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn____npm_cache_packages_7989b441606d52b056_c9d317078f(state, value_7, value_9, value_12)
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

def fn____npm_cache_packages_7989b441606d52b056_dbd4b933bf(state):
    "Generated function: fn____npm_cache_packages_7989b441606d52b056_dbd4b933bf"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_7989b441606d52b056_9c6841c317.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_7989b441606d52b056_8ed7ffb505 = False
def fn____npm_cache_packages_7989b441606d52b056_8ed7ffb505(state):
    "Generated function: fn____npm_cache_packages_7989b441606d52b056_8ed7ffb505"
    global _linked_fn____npm_cache_packages_7989b441606d52b056_8ed7ffb505, unit_73e301235121
    if not _linked_fn____npm_cache_packages_7989b441606d52b056_8ed7ffb505:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_7989b441606d52b056_8ed7ffb505 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_7989b441606d52b0566561b4777f3a386030d7a67df793e2395a3607b6e35926c779d1a5e5ed1959aabae6438681448d7ac1080e407d2126d383f24af5d84264_package_dist_clsx_mjs:257")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("clsx")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(0.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function clsx(){for(var e,t,f=0,n=\"\",o=arguments.length;f<o;f++)(e=arguments[f])&&(t=r(e))&&(n&&(n+=\" \"),n+=t);return n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_7989b441606d52b056_b2991b9b36(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn____npm_cache_packages_7989b441606d52b056_b2991b9b36, invoke, clone, state._function_code(fn____npm_cache_packages_7989b441606d52b056_b2991b9b36), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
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

def fn____npm_cache_packages_7989b441606d52b056_51e2bf263a(state):
    "Generated function: fn____npm_cache_packages_7989b441606d52b056_51e2bf263a"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_7989b441606d52b056_522a31b105.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_7989b441606d52b056_26f6166b9e = False
def fn____npm_cache_packages_7989b441606d52b056_26f6166b9e(state) -> None:
    "Generated function: fn____npm_cache_packages_7989b441606d52b056_26f6166b9e"
    global _linked_fn____npm_cache_packages_7989b441606d52b056_26f6166b9e, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_7989b441606d52b056_26f6166b9e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_7989b441606d52b056_26f6166b9e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_7989b441606d52b056_9c6841c317.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn____npm_cache_packages_7989b441606d52b056_e1fd9e41c4(state)
                    def clone():
                        return value_3()
                    return _Function(fn____npm_cache_packages_7989b441606d52b056_e1fd9e41c4, invoke, clone, state._function_code(fn____npm_cache_packages_7989b441606d52b056_e1fd9e41c4), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn____npm_cache_packages_7989b441606d52b056_9190ce210e(state)
                    def clone():
                        return value_6()
                    return _Function(fn____npm_cache_packages_7989b441606d52b056_9190ce210e, invoke, clone, state._function_code(fn____npm_cache_packages_7989b441606d52b056_9190ce210e), (state, ))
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
                value_10 = state.global____npm_cache_packages_7989b441606d52b056_9c6841c317.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn____npm_cache_packages_7989b441606d52b056_69159427f1(state)
                    def clone():
                        return value_12()
                    return _Function(fn____npm_cache_packages_7989b441606d52b056_69159427f1, invoke, clone, state._function_code(fn____npm_cache_packages_7989b441606d52b056_69159427f1), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn____npm_cache_packages_7989b441606d52b056_41bbf10add(state)
                    def clone():
                        return value_15()
                    return _Function(fn____npm_cache_packages_7989b441606d52b056_41bbf10add, invoke, clone, state._function_code(fn____npm_cache_packages_7989b441606d52b056_41bbf10add), (state, ))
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

_linked_fn____npm_cache_packages_7989b441606d52b056_7aff11d896 = False
def fn____npm_cache_packages_7989b441606d52b056_7aff11d896(state):
    "Generated function: fn____npm_cache_packages_7989b441606d52b056_7aff11d896"
    global _linked_fn____npm_cache_packages_7989b441606d52b056_7aff11d896, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_7989b441606d52b056_7aff11d896:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_7989b441606d52b056_7aff11d896 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("default")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_7989b441606d52b056_5c3f9486c3 = False
def fn____npm_cache_packages_7989b441606d52b056_5c3f9486c3(state):
    "Generated function: fn____npm_cache_packages_7989b441606d52b056_5c3f9486c3"
    global _linked_fn____npm_cache_packages_7989b441606d52b056_5c3f9486c3, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_7989b441606d52b056_5c3f9486c3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_7989b441606d52b056_5c3f9486c3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1 = _Vector([], 0)
                        local_t2p_l72900_6454c203de_1 = _roots.bind(_Cell(value_1))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_3 = _roots.keep(local_t2p_l72900_6454c203de_1)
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

def fn____npm_cache_packages_7989b441606d52b056_a93e0d0838(state) -> None:
    "Generated function: fn____npm_cache_packages_7989b441606d52b056_a93e0d0838"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_7989b441606d52b056_26f6166b9e(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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

def fn____npm_cache_packages_7989b441606d52b056_aa5217227a(state):
    "Generated function: fn____npm_cache_packages_7989b441606d52b056_aa5217227a"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_7989b441606d52b056_7aff11d896(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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

def fn____npm_cache_packages_7989b441606d52b056_7d1e09f578(state):
    "Generated function: fn____npm_cache_packages_7989b441606d52b056_7d1e09f578"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_7989b441606d52b056_5c3f9486c3(state)
                _stmt_stack[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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

def fn____npm_cache_packages_7989b441606d52b056_2aad0e768f(state) -> None:
    "Generated function: fn____npm_cache_packages_7989b441606d52b056_2aad0e768f"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_7989b441606d52b056_a93e0d0838(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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
