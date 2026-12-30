# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____npm_cache_packages_40d85676dee7ae0556_7f05514c1d = False
def fn____npm_cache_packages_40d85676dee7ae0556_7f05514c1d(state, local_t2p_l69214_e8c22d1271_0, local_t2p_l69215_038981a3d6_1, local_t2p_l69216_98b1cc9e44_2, local_t2p_l69217_4678b82a7f_3, local_t2p_l69218_2f44643279_4, local_t2p_l69219_2742e243a3_5):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_7f05514c1d"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_7f05514c1d, unit_3d0c4d3b503e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_7f05514c1d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_7f05514c1d = True
    with state._heap.frame(state, (local_t2p_l69214_e8c22d1271_0, local_t2p_l69215_038981a3d6_1, local_t2p_l69216_98b1cc9e44_2, local_t2p_l69217_4678b82a7f_3, local_t2p_l69218_2f44643279_4, local_t2p_l69219_2742e243a3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("maybeIterable")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l69220_e7dfc12674_9 = value_9
                _roots.scopes[-1].append(local_t2p_l69220_e7dfc12674_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l69220_e7dfc12674_9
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
                value_16 = local_t2p_l69220_e7dfc12674_9
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l69219_2742e243a3_5.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _storage._copy_722c8d56560652(value_18, False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_17, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l69220_e7dfc12674_9
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("maybeIterable")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_23, value_28)
                        value_30 = value_29
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        local_t2p_l69221_34e074e3d0_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l69221_34e074e3d0_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = local_t2p_l69221_34e074e3d0_31
                    value_34 = _storage._copy_722c8d56560652(value_33, False)
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_35)
                    if value_36:
                        value_38 = local_t2p_l69221_34e074e3d0_31
                        value_39 = _storage._copy_722c8d56560652(value_38, False)
                        _stmt_stack[-1].append(value_39)
                        value_37 = value_39
                    else:
                        value_40 = "object"
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l69220_e7dfc12674_9
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell("maybeIterable")
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_47)
                        value_49 = value_48
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_42, value_51)
                        value_53 = not (value_52)
                        value_54 = value_53
                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_54,))
                        _stmt_stack[-1].append(value_55)
                        value_37 = value_55
                    value_56 = _roots.keep(value_37)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_57)
                if value_58:
                    try:
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _roots.operands[0].append(value_59)
                        return value_59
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_60 = local_t2p_l69214_e8c22d1271_0.get()
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = _Cell(value_60)
                                            _stmt_stack[-1].append(value_61)
                                            value_62 = _Cell("MAYBE_ITERATOR_SYMBOL")
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_61, value_62)
                                            _stmt_stack[-1].append(value_63)
                                            local_t2p_l69222_3208503303_63 = value_63
                                            _roots.scopes[-1].append(local_t2p_l69222_3208503303_63)
                                        value_65 = local_t2p_l69222_3208503303_63
                                        value_66 = _storage._copy_722c8d56560652(value_65, False)
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_67)
                                        if value_68:
                                            value_70 = local_t2p_l69220_e7dfc12674_9
                                            value_71 = _Cell(value_70)
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = _Cell("maybeIterable")
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_71, value_72)
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = _Cell(value_73)
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = local_t2p_l69214_e8c22d1271_0.get()
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = _Cell(value_75)
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = _Cell("MAYBE_ITERATOR_SYMBOL")
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_76, value_77)
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = _Cell(value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_74, value_79)
                                            _stmt_stack[-1].append(value_80)
                                            value_69 = value_80
                                        else:
                                            value_81 = local_t2p_l69222_3208503303_63
                                            value_82 = _storage._copy_722c8d56560652(value_81, False)
                                            _stmt_stack[-1].append(value_82)
                                            value_69 = value_82
                                        value_83 = _roots.keep(value_69)
                                    local_t2p_l69223_3082ff4e40_83 = value_83
                                    _roots.scopes[-1].append(local_t2p_l69223_3082ff4e40_83)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_85 = local_t2p_l69223_3082ff4e40_83
                                value_86 = _storage._copy_722c8d56560652(value_85, False)
                                _stmt_stack[-1].append(value_86)
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_87)
                                if value_88:
                                    value_90 = local_t2p_l69223_3082ff4e40_83
                                    value_91 = _storage._copy_722c8d56560652(value_90, False)
                                    _stmt_stack[-1].append(value_91)
                                    value_89 = value_91
                                else:
                                    value_92 = local_t2p_l69220_e7dfc12674_9
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell("maybeIterable")
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_93, value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = "@@iterator"
                                    value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_96, value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_89 = value_100
                                value_101 = _roots.keep(value_89)
                            local_t2p_l69224_bf4fa8e94b_101 = value_101
                            _roots.scopes[-1].append(local_t2p_l69224_bf4fa8e94b_101)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_103 = local_t2p_l69220_e7dfc12674_9
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l69224_bf4fa8e94b_101
                            value_106 = _storage._copy_722c8d56560652(value_105, False)
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_104, value_107)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_109 = local_t2p_l69224_bf4fa8e94b_101
                        value_110 = _storage._copy_722c8d56560652(value_109, False)
                        _stmt_stack[-1].append(value_110)
                        value_111 = value_110
                    value_112 = _roots.keep(value_111)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_113 = "function"
                value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = local_t2p_l69220_e7dfc12674_9
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell("maybeIterable")
                _stmt_stack[-1].append(value_118)
                value_119 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_117, value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_120)
                value_122 = value_121
                value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_115, value_124)
                value_126 = value_125
                value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_126,))
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_128)
                if value_129:
                    value_131 = local_t2p_l69220_e7dfc12674_9
                    value_132 = _Cell(value_131)
                    _stmt_stack[-1].append(value_132)
                    value_133 = _Cell("maybeIterable")
                    _stmt_stack[-1].append(value_133)
                    value_134 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_132, value_133)
                    _stmt_stack[-1].append(value_134)
                    value_130 = value_134
                else:
                    value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    _stmt_stack[-1].append(value_135)
                    value_130 = value_135
                _roots.operands[0].append(value_130)
                return value_130
            except (_Return, _Thrown) as _stmt_error:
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
                value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_136)
                return value_136
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_c1354ca8ff = False
def fn____npm_cache_packages_40d85676dee7ae0556_c1354ca8ff(state, local_t2p_l69469_530d001e31_0, local_t2p_l69470_374f8fb0a8_1, local_t2p_l69471_c034b55065_2, local_t2p_l69472_a7ccb4b005_3, local_t2p_l69473_f429b2cd23_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_c1354ca8ff"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_c1354ca8ff, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_c1354ca8ff:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_c1354ca8ff = True
    with state._heap.frame(state, (local_t2p_l69469_530d001e31_0, local_t2p_l69470_374f8fb0a8_1, local_t2p_l69471_c034b55065_2, local_t2p_l69472_a7ccb4b005_3, local_t2p_l69473_f429b2cd23_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("c")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l69474_89b0f72ac2_8 = value_8
                _roots.scopes[-1].append(local_t2p_l69474_89b0f72ac2_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l69474_89b0f72ac2_8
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
                value_15 = local_t2p_l69474_89b0f72ac2_8
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l69473_f429b2cd23_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _storage._copy_722c8d56560652(value_17, False)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_16, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l69474_89b0f72ac2_8
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("c")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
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
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_25)
                return value_25
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_b0bfc6a289 = False
def fn____npm_cache_packages_40d85676dee7ae0556_b0bfc6a289(state, local_t2p_l69624_d29bf15b8a_0, local_t2p_l69625_d7126eb80f_1, local_t2p_l69626_9318ec2b00_2, local_t2p_l69627_cb1ac5e4df_3, local_t2p_l69628_a216eee5c8_4, local_t2p_l69629_f4d4d81b3c_5, local_t2p_l69630_a89e126054_6):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_b0bfc6a289"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_b0bfc6a289, unit_17b7e9211340, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_b0bfc6a289:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_7 as unit_17b7e9211340
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_b0bfc6a289 = True
    with state._heap.frame(state, (local_t2p_l69624_d29bf15b8a_0, local_t2p_l69625_d7126eb80f_1, local_t2p_l69626_9318ec2b00_2, local_t2p_l69627_cb1ac5e4df_3, local_t2p_l69628_a216eee5c8_4, local_t2p_l69629_f4d4d81b3c_5, local_t2p_l69630_a89e126054_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l69624_d29bf15b8a_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l69625_d7126eb80f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l69626_9318ec2b00_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l69630_a89e126054_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l69627_cb1ac5e4df_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l69628_a216eee5c8_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l69629_f4d4d81b3c_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l69630_a89e126054_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(0.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_17b7e9211340.fn____npm_cache_packages_40d85676dee7ae0556_aa0cbd4d8f(state, value_9, value_11, value_13, value_15, value_18, value_21, value_24, value_29)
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_17c012259a = False
def fn____npm_cache_packages_40d85676dee7ae0556_17c012259a(state, local_t2p_l69679_52b0adff51_0, local_t2p_l69680_a3f6017d15_1, local_t2p_l69681_eee5d2cd2e_2, local_t2p_l69682_189c46e80d_3, local_t2p_l69683_9b8118f93a_4, local_t2p_l69684_62ee1531a2_5, local_t2p_l69685_c25dbe1bba_6):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_17c012259a"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_17c012259a, unit_4d89f1d7a209, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_17c012259a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_17c012259a = True
    with state._heap.frame(state, (local_t2p_l69679_52b0adff51_0, local_t2p_l69680_a3f6017d15_1, local_t2p_l69681_eee5d2cd2e_2, local_t2p_l69682_189c46e80d_3, local_t2p_l69683_9b8118f93a_4, local_t2p_l69684_62ee1531a2_5, local_t2p_l69685_c25dbe1bba_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("error")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l69686_ce3143f975_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l69686_ce3143f975_10.get()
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
                value_17 = local_t2p_l69686_ce3143f975_10.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l69685_c25dbe1bba_6.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_18, value_21)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_23 = 0.0
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l69679_52b0adff51_0.get()
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("payload")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell("_status")
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_25, value_33)
                        value_35 = value_34
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_35,))
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l69687_701f88afba_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l69687_701f88afba_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = local_t2p_l69687_701f88afba_36
                    value_39 = _storage._copy_722c8d56560652(value_38, False)
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_40)
                    if value_41:
                        value_43 = local_t2p_l69687_701f88afba_36
                        value_44 = _storage._copy_722c8d56560652(value_43, False)
                        _stmt_stack[-1].append(value_44)
                        value_42 = value_44
                    else:
                        value_45 = 1.0
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_45,))
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_de618a50001c.fn_t2p_rt_core_ts_jsNegate_157033____b480cfc7b5(state, value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l69679_52b0adff51_0.get()
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell("payload")
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_51, value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell("_status")
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_49, value_57)
                        value_59 = value_58
                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_59,))
                        _stmt_stack[-1].append(value_60)
                        value_42 = value_60
                    value_61 = _roots.keep(value_42)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_62)
                if value_63:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_64 = local_t2p_l69679_52b0adff51_0.get()
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = _Cell("payload")
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_65, value_66)
                                        _stmt_stack[-1].append(value_67)
                                        local_t2p_l69688_33e250d14f_67 = value_67
                                        _roots.scopes[-1].append(local_t2p_l69688_33e250d14f_67)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_69 = "_status"
                                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                                        local_t2p_l69689_76d0277bc5_70 = value_70
                                        _roots.scopes[-1].append(local_t2p_l69689_76d0277bc5_70)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        try:
                                            value_72 = 2.0
                                            value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_72,))
                                            local_t2p_l69690_d654719fa5_73 = value_73
                                            _roots.scopes[-1].append(local_t2p_l69690_d654719fa5_73)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_75 = local_t2p_l69688_33e250d14f_67
                                            value_76 = _storage._copy_722c8d56560652(value_75, False)
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = _Cell(value_76)
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = local_t2p_l69689_76d0277bc5_70
                                            value_79 = _storage._copy_722c8d56560652(value_78, False)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = _Cell(value_79)
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = local_t2p_l69690_d654719fa5_73
                                            value_82 = _storage._copy_722c8d56560652(value_81, False)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _Cell(value_82)
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = _Cell(True)
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_77, value_80, value_83, value_84)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_86 = local_t2p_l69690_d654719fa5_73
                                        value_87 = _storage._copy_722c8d56560652(value_86, False)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = value_87
                                    value_89 = _roots.keep(value_88)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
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
                                        value_90 = local_t2p_l69679_52b0adff51_0.get()
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = _Cell(value_90)
                                        _stmt_stack[-1].append(value_91)
                                        value_92 = _Cell("payload")
                                        _stmt_stack[-1].append(value_92)
                                        value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_91, value_92)
                                        _stmt_stack[-1].append(value_93)
                                        local_t2p_l69691_7e9c65113c_93 = value_93
                                        _roots.scopes[-1].append(local_t2p_l69691_7e9c65113c_93)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_95 = "_result"
                                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                                        local_t2p_l69692_2344a31c72_96 = value_96
                                        _roots.scopes[-1].append(local_t2p_l69692_2344a31c72_96)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_98 = local_t2p_l69686_ce3143f975_10.get()
                                            _stmt_stack[-1].append(value_98)
                                            value_99 = _Cell(value_98)
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = _Cell("error")
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_99, value_100)
                                            _stmt_stack[-1].append(value_101)
                                            local_t2p_l69693_eaf0c50ee5_101 = value_101
                                            _roots.scopes[-1].append(local_t2p_l69693_eaf0c50ee5_101)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_103 = local_t2p_l69691_7e9c65113c_93
                                            value_104 = _storage._copy_722c8d56560652(value_103, False)
                                            _stmt_stack[-1].append(value_104)
                                            value_105 = _Cell(value_104)
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = local_t2p_l69692_2344a31c72_96
                                            value_107 = _storage._copy_722c8d56560652(value_106, False)
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = _Cell(value_107)
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = local_t2p_l69693_eaf0c50ee5_101
                                            value_110 = _storage._copy_722c8d56560652(value_109, False)
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = _Cell(value_110)
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = _Cell(True)
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_105, value_108, value_111, value_112)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_114 = local_t2p_l69693_eaf0c50ee5_101
                                        value_115 = _storage._copy_722c8d56560652(value_114, False)
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = value_115
                                    value_117 = _roots.keep(value_116)
                            except (_Return, _Thrown) as _stmt_error:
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
                                            value_118 = 0.0
                                            value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_118,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = value_120
                                    value_122 = _Cell(value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = local_t2p_l69680_a3f6017d15_1.get()
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _Cell("thenable")
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_124, value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell("status")
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_127, value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_122, value_130)
                                    value_132 = value_131
                                    value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_132,))
                                    _stmt_stack[-1].append(value_133)
                                    local_t2p_l69694_5c2e28ebb7_133 = value_133
                                    _roots.scopes[-1].append(local_t2p_l69694_5c2e28ebb7_133)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_135 = local_t2p_l69694_5c2e28ebb7_133
                                value_136 = _storage._copy_722c8d56560652(value_135, False)
                                _stmt_stack[-1].append(value_136)
                                value_137 = _Cell(value_136)
                                _stmt_stack[-1].append(value_137)
                                value_138 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_137)
                                if value_138:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_140():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_141 = local_t2p_l69680_a3f6017d15_1.get()
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = _Cell(value_141)
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = _Cell("thenable")
                                                        _stmt_stack[-1].append(value_143)
                                                        value_144 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_142, value_143)
                                                        _stmt_stack[-1].append(value_144)
                                                        local_t2p_l69695_795c51ad3b_144 = value_144
                                                        _roots.scopes[-1].append(local_t2p_l69695_795c51ad3b_144)
                                                    try:
                                                        value_146 = "status"
                                                        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
                                                        local_t2p_l69696_c5d5d808cd_147 = value_147
                                                        _roots.scopes[-1].append(local_t2p_l69696_c5d5d808cd_147)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_149 = "rejected"
                                                            value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_149,))
                                                            local_t2p_l69697_043219ed38_150 = value_150
                                                            _roots.scopes[-1].append(local_t2p_l69697_043219ed38_150)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_152 = local_t2p_l69695_795c51ad3b_144
                                                            value_153 = _storage._copy_722c8d56560652(value_152, False)
                                                            _stmt_stack[-1].append(value_153)
                                                            value_154 = _Cell(value_153)
                                                            _stmt_stack[-1].append(value_154)
                                                            value_155 = local_t2p_l69696_c5d5d808cd_147
                                                            value_156 = _storage._copy_722c8d56560652(value_155, False)
                                                            _stmt_stack[-1].append(value_156)
                                                            value_157 = _Cell(value_156)
                                                            _stmt_stack[-1].append(value_157)
                                                            value_158 = local_t2p_l69697_043219ed38_150
                                                            value_159 = _storage._copy_722c8d56560652(value_158, False)
                                                            _stmt_stack[-1].append(value_159)
                                                            value_160 = _Cell(value_159)
                                                            _stmt_stack[-1].append(value_160)
                                                            value_161 = _Cell(True)
                                                            _stmt_stack[-1].append(value_161)
                                                            value_162 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_154, value_157, value_160, value_161)
                                                        value_163 = local_t2p_l69697_043219ed38_150
                                                        value_164 = _storage._copy_722c8d56560652(value_163, False)
                                                        _stmt_stack[-1].append(value_164)
                                                        value_165 = value_164
                                                    value_166 = _roots.keep(value_165)
                                                return value_166
                                            value_167 = _roots.keep(value_140())
                                        def value_168():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_169 = local_t2p_l69680_a3f6017d15_1.get()
                                                    _stmt_stack[-1].append(value_169)
                                                    value_170 = _Cell(value_169)
                                                    _stmt_stack[-1].append(value_170)
                                                    value_171 = _Cell("thenable")
                                                    _stmt_stack[-1].append(value_171)
                                                    value_172 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_170, value_171)
                                                    _stmt_stack[-1].append(value_172)
                                                    local_t2p_l69698_fb57fbe95f_172 = value_172
                                                    _roots.scopes[-1].append(local_t2p_l69698_fb57fbe95f_172)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_174 = "reason"
                                                    value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
                                                    local_t2p_l69699_5b6b37bfce_175 = value_175
                                                    _roots.scopes[-1].append(local_t2p_l69699_5b6b37bfce_175)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_177 = local_t2p_l69686_ce3143f975_10.get()
                                                        _stmt_stack[-1].append(value_177)
                                                        value_178 = _Cell(value_177)
                                                        _stmt_stack[-1].append(value_178)
                                                        value_179 = _Cell("error")
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_178, value_179)
                                                        _stmt_stack[-1].append(value_180)
                                                        local_t2p_l69700_a613cefb2b_180 = value_180
                                                        _roots.scopes[-1].append(local_t2p_l69700_a613cefb2b_180)
                                                    with _roots.heap.statement_context:
                                                        value_182 = local_t2p_l69698_fb57fbe95f_172
                                                        value_183 = _storage._copy_722c8d56560652(value_182, False)
                                                        _stmt_stack[-1].append(value_183)
                                                        value_184 = _Cell(value_183)
                                                        _stmt_stack[-1].append(value_184)
                                                        value_185 = local_t2p_l69699_5b6b37bfce_175
                                                        value_186 = _storage._copy_722c8d56560652(value_185, False)
                                                        _stmt_stack[-1].append(value_186)
                                                        value_187 = _Cell(value_186)
                                                        _stmt_stack[-1].append(value_187)
                                                        value_188 = local_t2p_l69700_a613cefb2b_180
                                                        value_189 = _storage._copy_722c8d56560652(value_188, False)
                                                        _stmt_stack[-1].append(value_189)
                                                        value_190 = _Cell(value_189)
                                                        _stmt_stack[-1].append(value_190)
                                                        value_191 = _Cell(True)
                                                        _stmt_stack[-1].append(value_191)
                                                        value_192 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_184, value_187, value_190, value_191)
                                                    value_193 = local_t2p_l69700_a613cefb2b_180
                                                    value_194 = _storage._copy_722c8d56560652(value_193, False)
                                                    _stmt_stack[-1].append(value_194)
                                                    value_195 = value_194
                                                value_196 = _roots.keep(value_195)
                                            return value_196
                                        value_197 = _roots.keep(value_168())
                                        value_198 = value_197
                                    value_139 = value_198
                                else:
                                    value_199 = local_t2p_l69694_5c2e28ebb7_133
                                    value_200 = _storage._copy_722c8d56560652(value_199, False)
                                    _stmt_stack[-1].append(value_200)
                                    value_139 = value_200
                                value_201 = _roots.keep(value_139)
                            value_202 = _roots.keep(value_201)
                else:
                    pass
            try:
                value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_203)
                return value_203
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_c5294224b4 = False
def fn____npm_cache_packages_40d85676dee7ae0556_c5294224b4(state, local_t2p_l69827_976062b528_0, local_t2p_l69828_c13aae9414_1, local_t2p_l69829_ea0ed9f211_2, local_t2p_l69830_979b94fd88_3):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_c5294224b4"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_c5294224b4, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_c5294224b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_c5294224b4 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l69827_976062b528_0, local_t2p_l69828_c13aae9414_1, local_t2p_l69829_ea0ed9f211_2, local_t2p_l69830_979b94fd88_3, _leaf_result))

_linked_fn____npm_cache_packages_40d85676dee7ae0556_836b9048ee = False
def fn____npm_cache_packages_40d85676dee7ae0556_836b9048ee(state, local_t2p_l70102_6130222cc2_0, local_t2p_l70103_58d81756a1_1, local_t2p_l70104_832c3e0172_2, local_t2p_l70105_e3a6207207_3, local_t2p_l70106_aac042f2c0_4, local_t2p_l70107_c0a96b0fc9_5, local_t2p_l70108_aad48b8fab_6):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_836b9048ee"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_836b9048ee, unit_51fda80c043a, unit_cb6774967185
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_836b9048ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_0 as unit_cb6774967185
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_836b9048ee = True
    with state._heap.frame(state, (local_t2p_l70102_6130222cc2_0, local_t2p_l70103_58d81756a1_1, local_t2p_l70104_832c3e0172_2, local_t2p_l70105_e3a6207207_3, local_t2p_l70106_aac042f2c0_4, local_t2p_l70107_c0a96b0fc9_5, local_t2p_l70108_aad48b8fab_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l70102_6130222cc2_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l70103_58d81756a1_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l70104_832c3e0172_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l70108_aad48b8fab_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l70105_e3a6207207_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l70106_aac042f2c0_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l70107_c0a96b0fc9_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _storage._copy_722c8d56560652(value_22, False)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l70108_aad48b8fab_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(0.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l70108_aad48b8fab_6.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(1.0)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l70108_aad48b8fab_6.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(2.0)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_cb6774967185.fn____npm_cache_packages_40d85676dee7ae0556_4dbde74a50(state, value_9, value_11, value_13, value_15, value_18, value_21, value_24, value_29, value_34, value_39)
                _stmt_stack[-1].append(value_40)
                _roots.operands[0].append(value_40)
                return value_40
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_1901f4af57 = False
def fn____npm_cache_packages_40d85676dee7ae0556_1901f4af57(state, local_t2p_l70574_f8e69e4230_0, local_t2p_l70575_efb7f6afb6_1, local_t2p_l70576_1b5acb13ea_2, local_t2p_l70577_72b0b346ba_3, local_t2p_l70578_d97ad7b511_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_1901f4af57"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_1901f4af57, unit_4f305b13f833
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_1901f4af57:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_a as unit_4f305b13f833
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_1901f4af57 = True
    with state._heap.frame(state, (local_t2p_l70574_f8e69e4230_0, local_t2p_l70575_efb7f6afb6_1, local_t2p_l70576_1b5acb13ea_2, local_t2p_l70577_72b0b346ba_3, local_t2p_l70578_d97ad7b511_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l70574_f8e69e4230_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l70578_d97ad7b511_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l70575_efb7f6afb6_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l70576_1b5acb13ea_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l70577_72b0b346ba_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4f305b13f833.fn____npm_cache_packages_40d85676dee7ae0556_a952ef14b0(state, value_7, value_9, value_12, value_15, value_18)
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_181156a5de = False
def fn____npm_cache_packages_40d85676dee7ae0556_181156a5de(state):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_181156a5de"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_181156a5de, unit_1f9095525dce, unit_2e30ba55036d, unit_4b9ea847849a
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_181156a5de:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_d as unit_1f9095525dce
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_a as unit_2e30ba55036d
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_4 as unit_4b9ea847849a
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_181156a5de = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                def value_1():
                    def invoke(argument0):
                        return unit_4b9ea847849a.fn____npm_cache_packages_40d85676dee7ae0556_4cb6bbf96d(state, _Cell(argument0))
                    def clone():
                        return value_1()
                    return _Function(unit_4b9ea847849a.fn____npm_cache_packages_40d85676dee7ae0556_4cb6bbf96d, invoke, clone, state._function_code(unit_4b9ea847849a.fn____npm_cache_packages_40d85676dee7ae0556_4cb6bbf96d), (state, ))
                value_2 = _roots.keep(value_1())
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                def value_4():
                    def invoke(argument0):
                        return unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_e9992d189f(state, _Cell(argument0))
                    def clone():
                        return value_4()
                    return _Function(unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_e9992d189f, invoke, clone, state._function_code(unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_e9992d189f), (state, ))
                value_5 = _roots.keep(value_4())
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_2e30ba55036d.fn_t2p_rt_commonjs_ts_jsBundlerCommonJsModu_5a75148c4f(state, value_3, value_6, value_7)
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
