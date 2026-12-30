# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_9cc30317e4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9cc30317e4(state, local_t2p_l1117_af23be2dfd_0, local_t2p_l1118_aebb9bd0d5_1, local_t2p_l1119_a7f4635d43_2, local_t2p_l1120_c39107b961_3, local_t2p_l1121_bb05cbfa67_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9cc30317e4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9cc30317e4, unit_025fc604b542, unit_232313f05355, unit_2b3d16df7014, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_c6a971e3d376, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9cc30317e4:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_5 as unit_025fc604b542
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.classic import from_json_schema_3cc29ff9e8 as unit_2b3d16df7014
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core import registries_6ce8e88ea1 as unit_c6a971e3d376
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9cc30317e4 = True
    with state._heap.frame(state, (local_t2p_l1117_af23be2dfd_0, local_t2p_l1118_aebb9bd0d5_1, local_t2p_l1119_a7f4635d43_2, local_t2p_l1120_c39107b961_3, local_t2p_l1121_bb05cbfa67_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("normalized")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l1122_b3c1f89f72_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("version")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l1123_ac5b5e871f_12 = value_12
                _roots.scopes[-1].append(local_t2p_l1123_ac5b5e871f_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("defs")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l1124_23445257a5_16 = value_16
                _roots.scopes[-1].append(local_t2p_l1124_23445257a5_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("ctx")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l1125_d5b13939e9_20 = value_20
                _roots.scopes[-1].append(local_t2p_l1125_d5b13939e9_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l1120_c39107b961_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_23)
                value_25 = value_24
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = "boolean"
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_27, value_30)
                value_32 = value_31
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_34)
                if value_35:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l1120_c39107b961_3.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_37)
                        if value_38:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_40 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588.get()
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell("z")
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_41, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    local_t2p_l1126_0bb08889cf_43 = value_43
                                    _roots.scopes[-1].append(local_t2p_l1126_0bb08889cf_43)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_45 = local_t2p_l1126_0bb08889cf_43
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = "any"
                                    value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_46, value_49)
                                    _stmt_stack[-1].append(value_50)
                                    local_t2p_l1127_4f25995696_50 = value_50
                                    _roots.scopes[-1].append(local_t2p_l1127_4f25995696_50)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_52 = local_t2p_l1126_0bb08889cf_43
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = local_t2p_l1127_4f25995696_50
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_53, value_55)
                                    _stmt_stack[-1].append(value_56)
                                    local_t2p_l1128_a1f5f07b7e_56 = value_56
                                    _roots.scopes[-1].append(local_t2p_l1128_a1f5f07b7e_56)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_58 = local_t2p_l1128_a1f5f07b7e_56
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = local_t2p_l1126_0bb08889cf_43
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = local_t2p_l1127_4f25995696_50
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                with _roots.heap.scope_context:
                                    try:
                                        value_64 = _Vector([], 0)
                                        local_t2p_l1129_24b8944fa4_64 = _roots.bind(_Cell(value_64))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_66 = _roots.keep(local_t2p_l1129_24b8944fa4_64)
                                    value_67 = value_66
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_59, value_61, value_63, value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = value_69
                            value_39 = value_70
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_71 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588.get()
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell("z")
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_72, value_73)
                                    _stmt_stack[-1].append(value_74)
                                    local_t2p_l1130_1245eab668_74 = value_74
                                    _roots.scopes[-1].append(local_t2p_l1130_1245eab668_74)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_76 = local_t2p_l1130_1245eab668_74
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = "never"
                                    value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_77, value_80)
                                    _stmt_stack[-1].append(value_81)
                                    local_t2p_l1131_ecf8788dfa_81 = value_81
                                    _roots.scopes[-1].append(local_t2p_l1131_ecf8788dfa_81)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_83 = local_t2p_l1130_1245eab668_74
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = local_t2p_l1131_ecf8788dfa_81
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_84, value_86)
                                    _stmt_stack[-1].append(value_87)
                                    local_t2p_l1132_4570ac54ee_87 = value_87
                                    _roots.scopes[-1].append(local_t2p_l1132_4570ac54ee_87)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_89 = local_t2p_l1132_4570ac54ee_87
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = local_t2p_l1130_1245eab668_74
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = local_t2p_l1131_ecf8788dfa_81
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                with _roots.heap.scope_context:
                                    try:
                                        value_95 = _Vector([], 0)
                                        local_t2p_l1133_0ef4a9882e_95 = _roots.bind(_Cell(value_95))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_97 = _roots.keep(local_t2p_l1133_0ef4a9882e_95)
                                    value_98 = value_97
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_90, value_92, value_94, value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = value_100
                            value_39 = value_101
                        raise _Return(value_39)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_102 = local_t2p_l1122_b3c1f89f72_8.get()
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_103, value_105)
            except (_Return, _Thrown) as _stmt_error:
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
                value_107 = None
                try:
                    try:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_109():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_110 = _Cell("JSON")
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = _Cell(True)
                                                    _stmt_stack[-1].append(value_111)
                                                    value_112 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_110, value_111)
                                                    _stmt_stack[-1].append(value_112)
                                                    local_t2p_l1134_0760a10d62_112 = value_112
                                                    _roots.scopes[-1].append(local_t2p_l1134_0760a10d62_112)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_114 = local_t2p_l1134_0760a10d62_112
                                                    value_115 = _Cell(value_114)
                                                    _stmt_stack[-1].append(value_115)
                                                    value_116 = "parse"
                                                    value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = _Cell(value_117)
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_115, value_118)
                                                    _stmt_stack[-1].append(value_119)
                                                    local_t2p_l1135_2adecf0759_119 = value_119
                                                    _roots.scopes[-1].append(local_t2p_l1135_2adecf0759_119)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_121 = local_t2p_l1134_0760a10d62_112
                                                    value_122 = _Cell(value_121)
                                                    _stmt_stack[-1].append(value_122)
                                                    value_123 = local_t2p_l1135_2adecf0759_119
                                                    value_124 = _Cell(value_123)
                                                    _stmt_stack[-1].append(value_124)
                                                    value_125 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_122, value_124)
                                                    _stmt_stack[-1].append(value_125)
                                                    local_t2p_l1136_47c7ec5d96_125 = value_125
                                                    _roots.scopes[-1].append(local_t2p_l1136_47c7ec5d96_125)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_127 = local_t2p_l1136_47c7ec5d96_125
                                                value_128 = _Cell(value_127)
                                                _stmt_stack[-1].append(value_128)
                                                value_129 = local_t2p_l1134_0760a10d62_112
                                                value_130 = _Cell(value_129)
                                                _stmt_stack[-1].append(value_130)
                                                value_131 = local_t2p_l1135_2adecf0759_119
                                                value_132 = _Cell(value_131)
                                                _stmt_stack[-1].append(value_132)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_133 = _Cell("JSON")
                                                                _stmt_stack[-1].append(value_133)
                                                                value_134 = _Cell(True)
                                                                _stmt_stack[-1].append(value_134)
                                                                value_135 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_133, value_134)
                                                                _stmt_stack[-1].append(value_135)
                                                                local_t2p_l1137_12b0df9f81_135 = value_135
                                                                _roots.scopes[-1].append(local_t2p_l1137_12b0df9f81_135)
                                                            with _roots.heap.statement_context:
                                                                value_137 = local_t2p_l1137_12b0df9f81_135
                                                                value_138 = _Cell(value_137)
                                                                _stmt_stack[-1].append(value_138)
                                                                value_139 = "stringify"
                                                                value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_139,))
                                                                _stmt_stack[-1].append(value_140)
                                                                value_141 = _Cell(value_140)
                                                                _stmt_stack[-1].append(value_141)
                                                                value_142 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_138, value_141)
                                                                _stmt_stack[-1].append(value_142)
                                                                local_t2p_l1138_803c20f5a9_142 = value_142
                                                                _roots.scopes[-1].append(local_t2p_l1138_803c20f5a9_142)
                                                            with _roots.heap.statement_context:
                                                                value_144 = local_t2p_l1137_12b0df9f81_135
                                                                value_145 = _Cell(value_144)
                                                                _stmt_stack[-1].append(value_145)
                                                                value_146 = local_t2p_l1138_803c20f5a9_142
                                                                value_147 = _Cell(value_146)
                                                                _stmt_stack[-1].append(value_147)
                                                                value_148 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_145, value_147)
                                                                _stmt_stack[-1].append(value_148)
                                                                local_t2p_l1139_adc0719576_148 = value_148
                                                                _roots.scopes[-1].append(local_t2p_l1139_adc0719576_148)
                                                            value_150 = local_t2p_l1139_adc0719576_148
                                                            value_151 = _Cell(value_150)
                                                            _stmt_stack[-1].append(value_151)
                                                            value_152 = local_t2p_l1137_12b0df9f81_135
                                                            value_153 = _Cell(value_152)
                                                            _stmt_stack[-1].append(value_153)
                                                            value_154 = local_t2p_l1138_803c20f5a9_142
                                                            value_155 = _Cell(value_154)
                                                            _stmt_stack[-1].append(value_155)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_156 = local_t2p_l1120_c39107b961_3.get()
                                                                    value_157 = _Cell(value_156)
                                                                    value_158 = _Vector([value_157], 1)
                                                                    local_t2p_l1140_d1dba124eb_158 = _roots.bind(_Cell(value_158))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_160 = _roots.keep(local_t2p_l1140_d1dba124eb_158)
                                                                value_161 = value_160
                                                            value_162 = _Cell(value_161)
                                                            _stmt_stack[-1].append(value_162)
                                                            value_163 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_151, value_153, value_155, value_162)
                                                            _stmt_stack[-1].append(value_163)
                                                            value_164 = value_163
                                                        value_165 = _Cell(value_164)
                                                        _stmt_stack[-1].append(value_165)
                                                        value_166 = _roots.keep(_Vector([value_165], 1))
                                                        local_t2p_l1141_7fa8b14fcb_166 = _roots.bind(_Cell(value_166))
                                                    value_168 = _roots.keep(local_t2p_l1141_7fa8b14fcb_166)
                                                    value_169 = value_168
                                                value_170 = _Cell(value_169)
                                                _stmt_stack[-1].append(value_170)
                                                value_171 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_128, value_130, value_132, value_170)
                                                _stmt_stack[-1].append(value_171)
                                                value_172 = value_171
                                            return value_172
                                        value_173 = _roots.keep(value_109())
                                        local_t2p_l1142_1894439895_173 = value_173
                                        _roots.scopes[-1].append(local_t2p_l1142_1894439895_173)
                                    _stmt_stack.append([])
                                    try:
                                        value_175 = local_t2p_l1122_b3c1f89f72_8.get()
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = _Cell(value_175)
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = local_t2p_l1142_1894439895_173
                                        value_178 = _Cell(value_177)
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_176, value_178)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_180 = local_t2p_l1142_1894439895_173
                                    value_181 = value_180
                                value_182 = _roots.keep(value_181)
                    except _Thrown as value_108:
                        if value_108.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l1143_8eebfb4069_182 = _roots.bind(_Cell(value_108.value))
                                _stmt_stack.append([])
                                try:
                                    value_184 = _Cell("Error")
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = _Cell(True)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_184, value_185)
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = _Cell(value_186)
                                    _stmt_stack[-1].append(value_187)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_188 = "fromJSONSchema input is not valid JSON (possibly cyclic); use $defs/$ref for recursive schemas"
                                            value_189 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_188,))
                                            value_190 = _Cell(value_189)
                                            value_191 = _Vector([value_190], 1)
                                            local_t2p_l1144_c87b11c899_191 = _roots.bind(_Cell(value_191))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_193 = _roots.keep(local_t2p_l1144_c87b11c899_191)
                                        value_194 = value_193
                                    value_195 = _Cell(value_194)
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_187, value_195)
                                    _stmt_stack[-1].append(value_196)
                                    raise _Thrown("_exception_e18b50ad06c684", value_196, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_108:
                    value_107 = value_108
                if not isinstance(value_107, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_107):
                            pass
                    except BaseException as value_108:
                        value_107 = value_108
                if value_107 is not None:
                    raise value_107
            _stmt_stack.append([])
            try:
                value_197 = local_t2p_l1123_ac5b5e871f_12
                value_198 = _Cell(value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:1723")
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell("detectVersion")
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(2.0)
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell("function detectVersion(schema, defaultTarget) {\n    const $schema = schema.$schema;\n    if ($schema === \"https://json-schema.org/draft/2020-12/schema\") {\n        return \"draft-2020-12\";\n    }\n    if ($schema === \"http://json-schema.org/draft-07/schema#\") {\n        return \"draft-7\";\n    }\n    if ($schema === \"http://json-schema.org/draft-04/schema#\") {\n        return \"draft-4\";\n    }\n    // Use defaultTarget if provided, otherwise default to draft-2020-12\n    return defaultTarget ?? \"draft-2020-12\";\n}")
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell(True)
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(True)
                _stmt_stack[-1].append(value_204)
                def value_205():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_025fc604b542.fn____npm_cache_packages_e149b34141797f1bdf_aded7622a1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_205()
                    return _Function(unit_025fc604b542.fn____npm_cache_packages_e149b34141797f1bdf_aded7622a1, invoke, clone, state._function_code(unit_025fc604b542.fn____npm_cache_packages_e149b34141797f1bdf_aded7622a1), (state, ))
                value_206 = _roots.keep(value_205())
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_199, value_200, value_201, value_202, value_203, value_204, value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_212 = local_t2p_l1122_b3c1f89f72_8.get()
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        with _roots.heap.scope_context:
                            try:
                                value_216 = local_t2p_l1121_bb05cbfa67_4.get()
                                local_t2p_l1145_410750a4d8_216 = value_216
                                _roots.scopes[-1].append(local_t2p_l1145_410750a4d8_216)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_218 = local_t2p_l1145_410750a4d8_216
                            value_219 = value_218.tag
                            value_220 = value_219 == 0
                            value_221 = value_220
                            if not value_220:
                                value_222 = local_t2p_l1145_410750a4d8_216
                                value_223 = value_222.tag
                                value_224 = value_223 == 1
                                value_221 = value_224
                            if value_221:
                                value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_226)
                                value_225 = value_226
                            else:
                                value_227 = local_t2p_l1145_410750a4d8_216
                                value_228 = _Cell(value_227)
                                _stmt_stack[-1].append(value_228)
                                value_229 = _Cell("defaultTarget")
                                _stmt_stack[-1].append(value_229)
                                value_230 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_228, value_229)
                                _stmt_stack[-1].append(value_230)
                                value_225 = value_230
                            value_231 = _roots.keep(value_225)
                        value_232 = _Cell(value_231)
                        _stmt_stack[-1].append(value_232)
                        value_233 = _roots.keep(_Vector([value_215, value_232], 2))
                        local_t2p_l1146_cfff42b6f7_233 = _roots.bind(_Cell(value_233))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_235 = _roots.keep(local_t2p_l1146_cfff42b6f7_233)
                    value_236 = value_235
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = _Cell("detectVersion")
                _stmt_stack[-1].append(value_238)
                value_239 = _Cell(True)
                _stmt_stack[-1].append(value_239)
                value_240 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_209, value_211, value_237, value_238, value_239)
                _stmt_stack[-1].append(value_240)
                value_241 = _Cell(value_240)
                _stmt_stack[-1].append(value_241)
                value_242 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_198, value_241)
            except (_Return, _Thrown) as _stmt_error:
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
                value_243 = local_t2p_l1124_23445257a5_16
                value_244 = _Cell(value_243)
                _stmt_stack[-1].append(value_244)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_245 = local_t2p_l1122_b3c1f89f72_8.get()
                        _stmt_stack[-1].append(value_245)
                        value_246 = _Cell(value_245)
                        _stmt_stack[-1].append(value_246)
                        value_247 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = _Cell(value_247)
                        _stmt_stack[-1].append(value_248)
                        value_249 = _Cell("$defs")
                        _stmt_stack[-1].append(value_249)
                        value_250 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_248, value_249)
                        _stmt_stack[-1].append(value_250)
                        local_t2p_l1147_0f0441cc3f_250 = _roots.bind(_Cell(value_250))
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_252 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_252:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_253 = local_t2p_l1147_0f0441cc3f_250.get()
                                    _stmt_stack[-1].append(value_253)
                                    value_254 = _Cell(value_253)
                                    _stmt_stack[-1].append(value_254)
                                    value_255 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_254)
                                    value_256 = not (value_255)
                                    if value_256:
                                        def value_257():
                                            _stmt_stack.append([])
                                            try:
                                                value_258 = local_t2p_l1122_b3c1f89f72_8.get()
                                                _stmt_stack[-1].append(value_258)
                                                value_259 = _Cell(value_258)
                                                _stmt_stack[-1].append(value_259)
                                                value_260 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_259)
                                                _stmt_stack[-1].append(value_260)
                                                value_261 = _Cell(value_260)
                                                _stmt_stack[-1].append(value_261)
                                                value_262 = _Cell("definitions")
                                                _stmt_stack[-1].append(value_262)
                                                value_263 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_261, value_262)
                                                _stmt_stack[-1].append(value_263)
                                                local_t2p_l1147_0f0441cc3f_250.value = value_263
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_257()
                                    else:
                                        def value_264():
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
                                        value_264()
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_265 = local_t2p_l1147_0f0441cc3f_250.get()
                                    _stmt_stack[-1].append(value_265)
                                    value_266 = _Cell(value_265)
                                    _stmt_stack[-1].append(value_266)
                                    value_267 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_266)
                                    value_268 = not (value_267)
                                    if value_268:
                                        def value_269():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_270 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_270)
                                                        local_t2p_l1148_47a2de92d5_270 = value_270
                                                        _roots.scopes[-1].append(local_t2p_l1148_47a2de92d5_270)
                                                    value_272 = local_t2p_l1148_47a2de92d5_270
                                                    value_273 = value_272
                                                local_t2p_l1147_0f0441cc3f_250.value = value_273
                                        value_269()
                                    else:
                                        def value_274():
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
                                        value_274()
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
                    value_275 = local_t2p_l1147_0f0441cc3f_250.get()
                    _stmt_stack[-1].append(value_275)
                    value_276 = value_275
                value_277 = _Cell(value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_244, value_277)
            _stmt_stack.append([])
            try:
                value_279 = local_t2p_l1125_d5b13939e9_20
                value_280 = _Cell(value_279)
                _stmt_stack[-1].append(value_280)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_281 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_281)
                        local_t2p_l1149_9821e3a5c3_281 = value_281
                        _roots.scopes[-1].append(local_t2p_l1149_9821e3a5c3_281)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_283 = local_t2p_l1149_9821e3a5c3_281
                        value_284 = _Cell(value_283)
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell("version")
                        _stmt_stack[-1].append(value_285)
                        value_286 = local_t2p_l1123_ac5b5e871f_12
                        value_287 = _Cell(value_286)
                        _stmt_stack[-1].append(value_287)
                        value_288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_284, value_285, value_289)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_291 = local_t2p_l1149_9821e3a5c3_281
                        value_292 = _Cell(value_291)
                        _stmt_stack[-1].append(value_292)
                        value_293 = _Cell("defs")
                        _stmt_stack[-1].append(value_293)
                        value_294 = local_t2p_l1124_23445257a5_16
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        value_296 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_295)
                        _stmt_stack[-1].append(value_296)
                        value_297 = _Cell(value_296)
                        _stmt_stack[-1].append(value_297)
                        value_298 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_292, value_293, value_297)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_299 = local_t2p_l1149_9821e3a5c3_281
                        value_300 = _Cell(value_299)
                        _stmt_stack[-1].append(value_300)
                        value_301 = _Cell("refs")
                        _stmt_stack[-1].append(value_301)
                        value_302 = _Cell("Map")
                        _stmt_stack[-1].append(value_302)
                        value_303 = _Cell(True)
                        _stmt_stack[-1].append(value_303)
                        value_304 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_302, value_303)
                        _stmt_stack[-1].append(value_304)
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        with _roots.heap.scope_context:
                            try:
                                value_306 = _Vector([], 0)
                                local_t2p_l1150_5c304d2740_306 = _roots.bind(_Cell(value_306))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_308 = _roots.keep(local_t2p_l1150_5c304d2740_306)
                            value_309 = value_308
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        value_311 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_305, value_310)
                        _stmt_stack[-1].append(value_311)
                        value_312 = _Cell(value_311)
                        _stmt_stack[-1].append(value_312)
                        value_313 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_300, value_301, value_312)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_314 = local_t2p_l1149_9821e3a5c3_281
                        value_315 = _Cell(value_314)
                        _stmt_stack[-1].append(value_315)
                        value_316 = _Cell("processing")
                        _stmt_stack[-1].append(value_316)
                        value_317 = _Cell("Set")
                        _stmt_stack[-1].append(value_317)
                        value_318 = _Cell(True)
                        _stmt_stack[-1].append(value_318)
                        value_319 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_317, value_318)
                        _stmt_stack[-1].append(value_319)
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        with _roots.heap.scope_context:
                            try:
                                value_321 = _Vector([], 0)
                                local_t2p_l1151_df4acaaa09_321 = _roots.bind(_Cell(value_321))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_323 = _roots.keep(local_t2p_l1151_df4acaaa09_321)
                            value_324 = value_323
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        value_326 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_320, value_325)
                        _stmt_stack[-1].append(value_326)
                        value_327 = _Cell(value_326)
                        _stmt_stack[-1].append(value_327)
                        value_328 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_315, value_316, value_327)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_329 = local_t2p_l1149_9821e3a5c3_281
                        value_330 = _Cell(value_329)
                        _stmt_stack[-1].append(value_330)
                        value_331 = _Cell("rootSchema")
                        _stmt_stack[-1].append(value_331)
                        value_332 = local_t2p_l1122_b3c1f89f72_8.get()
                        _stmt_stack[-1].append(value_332)
                        value_333 = _Cell(value_332)
                        _stmt_stack[-1].append(value_333)
                        value_334 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = _Cell(value_334)
                        _stmt_stack[-1].append(value_335)
                        value_336 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_330, value_331, value_335)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_337 = local_t2p_l1149_9821e3a5c3_281
                        value_338 = _Cell(value_337)
                        _stmt_stack[-1].append(value_338)
                        value_339 = _Cell("registry")
                        _stmt_stack[-1].append(value_339)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_340 = local_t2p_l1121_bb05cbfa67_4.get()
                                        local_t2p_l1152_98e9b8f484_340 = value_340
                                        _roots.scopes[-1].append(local_t2p_l1152_98e9b8f484_340)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_342 = local_t2p_l1152_98e9b8f484_340
                                    value_343 = value_342.tag
                                    value_344 = value_343 == 0
                                    value_345 = value_344
                                    if not value_344:
                                        value_346 = local_t2p_l1152_98e9b8f484_340
                                        value_347 = value_346.tag
                                        value_348 = value_347 == 1
                                        value_345 = value_348
                                    if value_345:
                                        value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_350)
                                        value_349 = value_350
                                    else:
                                        value_351 = local_t2p_l1152_98e9b8f484_340
                                        value_352 = _Cell(value_351)
                                        _stmt_stack[-1].append(value_352)
                                        value_353 = _Cell("registry")
                                        _stmt_stack[-1].append(value_353)
                                        value_354 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_352, value_353)
                                        _stmt_stack[-1].append(value_354)
                                        value_349 = value_354
                                    value_355 = _roots.keep(value_349)
                                local_t2p_l1153_6cd3bb7472_355 = value_355
                                _roots.scopes[-1].append(local_t2p_l1153_6cd3bb7472_355)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_357 = local_t2p_l1153_6cd3bb7472_355
                            value_358 = value_357.tag
                            value_359 = value_358 == 0
                            value_360 = value_359
                            if not value_359:
                                value_361 = local_t2p_l1153_6cd3bb7472_355
                                value_362 = value_361.tag
                                value_363 = value_362 == 1
                                value_360 = value_363
                            if value_360:
                                value_365 = state.global____npm_cache_packages_e149b34141797f1bdf_43669fa668.get()
                                _stmt_stack[-1].append(value_365)
                                value_366 = _Cell(value_365)
                                _stmt_stack[-1].append(value_366)
                                value_367 = _Cell("globalRegistry")
                                _stmt_stack[-1].append(value_367)
                                value_368 = _Cell("globalRegistry")
                                _stmt_stack[-1].append(value_368)
                                value_369 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_366, value_367, value_368)
                                _stmt_stack[-1].append(value_369)
                                value_364 = value_369
                            else:
                                value_370 = local_t2p_l1153_6cd3bb7472_355
                                value_364 = value_370
                            value_371 = _roots.keep(value_364)
                        value_372 = _Cell(value_371)
                        _stmt_stack[-1].append(value_372)
                        value_373 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_338, value_339, value_372)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_374 = local_t2p_l1149_9821e3a5c3_281
                    value_375 = value_374
                value_376 = _Cell(value_375)
                _stmt_stack[-1].append(value_376)
                value_377 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_280, value_376)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_378 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:32198")
                _stmt_stack[-1].append(value_378)
                value_379 = _Cell("convertSchema")
                _stmt_stack[-1].append(value_379)
                value_380 = _Cell(2.0)
                _stmt_stack[-1].append(value_380)
                value_381 = _Cell("function convertSchema(schema, ctx) {\n    if (typeof schema === \"boolean\") {\n        return schema ? z.any() : z.never();\n    }\n    // Convert base schema first (ignoring composition keywords)\n    let baseSchema = convertBaseSchema(schema, ctx);\n    const hasExplicitType = schema.type || schema.enum !== undefined || schema.const !== undefined;\n    // Process composition keywords LAST (they can appear together)\n    // Handle anyOf - wrap base schema with union\n    if (schema.anyOf && Array.isArray(schema.anyOf)) {\n        const options = schema.anyOf.map((s) => convertSchema(s, ctx));\n        const anyOfUnion = z.union(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, anyOfUnion) : anyOfUnion;\n    }\n    // Handle oneOf - exclusive union (exactly one must match)\n    if (schema.oneOf && Array.isArray(schema.oneOf)) {\n        const options = schema.oneOf.map((s) => convertSchema(s, ctx));\n        const oneOfUnion = z.xor(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, oneOfUnion) : oneOfUnion;\n    }\n    // Handle allOf - wrap base schema with intersection\n    if (schema.allOf && Array.isArray(schema.allOf)) {\n        if (schema.allOf.length === 0) {\n            baseSchema = hasExplicitType ? baseSchema : z.any();\n        }\n        else {\n            let result = hasExplicitType ? baseSchema : convertSchema(schema.allOf[0], ctx);\n            const startIdx = hasExplicitType ? 0 : 1;\n            for (let i = startIdx; i < schema.allOf.length; i++) {\n                result = z.intersection(result, convertSchema(schema.allOf[i], ctx));\n            }\n            baseSchema = result;\n        }\n    }\n    // Handle nullable (OpenAPI 3.0)\n    if (schema.nullable === true && ctx.version === \"openapi-3.0\") {\n        baseSchema = z.nullable(baseSchema);\n    }\n    // Handle readOnly\n    if (schema.readOnly === true) {\n        baseSchema = z.readonly(baseSchema);\n    }\n    // Apply `default` so it wraps the fully-composed schema. This ensures `parse(undefined) -> default` works regardless of which branch of `convertBaseSchema` produced the inner schema (enum/const/not/typed/etc.).\n    if (schema.default !== undefined) {\n        baseSchema = baseSchema.default(schema.default);\n    }\n    // Collect non-description annotation metadata into the user-supplied registry. Description is handled separately below via `.describe()` to preserve the contract that `schema.description` reads from globalRegistry.\n    const extraMeta = {};\n    const coreMetadataKeys = [\"$id\", \"id\", \"$comment\", \"$anchor\", \"$vocabulary\", \"$dynamicRef\", \"$dynamicAnchor\"];\n    for (const key of coreMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    const contentMetadataKeys = [\"contentEncoding\", \"contentMediaType\", \"contentSchema\"];\n    for (const key of contentMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    // `propertyNames` and `contains` are enforced by a guard, which `toJSONSchema` cannot infer, so the original keyword is carried as metadata to keep the round-trip lossless. Only where it was actually applied: on any other type it is inert, and on a `$ref` the metadata would land on the target every reference shares. A carried subschema is copied verbatim while the root `$defs` stay behind, so one holding a `$ref` is dropped rather than emitted as a dangling reference.\n    if (schema.type === \"object\" && schema.$ref === undefined) {\n        if (schema.propertyNames !== undefined && !containsRef(schema.propertyNames)) {\n            extraMeta.propertyNames = schema.propertyNames;\n        }\n        for (const key of [\"minProperties\", \"maxProperties\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    if (schema.type === \"array\" && schema.$ref === undefined) {\n        if (schema.contains !== undefined && !containsRef(schema.contains)) {\n            extraMeta.contains = schema.contains;\n        }\n        for (const key of [\"uniqueItems\", \"minContains\", \"maxContains\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    for (const key of Object.keys(schema)) {\n        if (!RECOGNIZED_KEYS.has(key)) {\n            assignProp(extraMeta, key, schema[key]);\n        }\n    }\n    if (Object.keys(extraMeta).length > 0) {\n        ctx.registry.add(baseSchema, extraMeta);\n    }\n    // Apply description last. `.describe()` clones the schema and sets `_zod.parent` on the clone, so registry lookups on the returned reference still resolve `extraMeta` via parent inheritance.\n    if (schema.description) {\n        baseSchema = baseSchema.describe(schema.description);\n    }\n    return baseSchema;\n}")
                _stmt_stack[-1].append(value_381)
                value_382 = _Cell(True)
                _stmt_stack[-1].append(value_382)
                value_383 = _Cell(True)
                _stmt_stack[-1].append(value_383)
                def value_384():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_384()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee), (state, ))
                value_385 = _roots.keep(value_384())
                value_386 = _Cell(value_385)
                _stmt_stack[-1].append(value_386)
                value_387 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_378, value_379, value_380, value_381, value_382, value_383, value_386)
                _stmt_stack[-1].append(value_387)
                value_388 = _Cell(value_387)
                _stmt_stack[-1].append(value_388)
                value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_389)
                value_390 = _Cell(value_389)
                _stmt_stack[-1].append(value_390)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_391 = local_t2p_l1122_b3c1f89f72_8.get()
                        _stmt_stack[-1].append(value_391)
                        value_392 = _Cell(value_391)
                        _stmt_stack[-1].append(value_392)
                        value_393 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_392)
                        _stmt_stack[-1].append(value_393)
                        value_394 = _Cell(value_393)
                        _stmt_stack[-1].append(value_394)
                        value_395 = local_t2p_l1125_d5b13939e9_20
                        value_396 = _Cell(value_395)
                        _stmt_stack[-1].append(value_396)
                        value_397 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_396)
                        _stmt_stack[-1].append(value_397)
                        value_398 = _Cell(value_397)
                        _stmt_stack[-1].append(value_398)
                        value_399 = _roots.keep(_Vector([value_394, value_398], 2))
                        local_t2p_l1154_e0e91b4285_399 = _roots.bind(_Cell(value_399))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_401 = _roots.keep(local_t2p_l1154_e0e91b4285_399)
                    value_402 = value_401
                value_403 = _Cell(value_402)
                _stmt_stack[-1].append(value_403)
                value_404 = _Cell("convertSchema")
                _stmt_stack[-1].append(value_404)
                value_405 = _Cell(True)
                _stmt_stack[-1].append(value_405)
                value_406 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_388, value_390, value_403, value_404, value_405)
                _stmt_stack[-1].append(value_406)
                raise _Return(value_406)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_407)
                raise _Return(value_407)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c935f68bd4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c935f68bd4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c935f68bd4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c935f68bd4, unit_2b3d16df7014, unit_5f1acd6a945c, unit_a0145784101d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c935f68bd4:
        from pcc_npm_zod.units.v4.classic import from_json_schema_3cc29ff9e8 as unit_2b3d16df7014
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_3 as unit_a0145784101d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c935f68bd4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("fromJSONSchema")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_9049425792.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("fromJSONSchema_37139")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return unit_a0145784101d.fn____npm_cache_packages_e149b34141797f1bdf_9e96293b46(state)
                    def clone():
                        return value_5()
                    return _Function(unit_a0145784101d.fn____npm_cache_packages_e149b34141797f1bdf_9e96293b46, invoke, clone, state._function_code(unit_a0145784101d.fn____npm_cache_packages_e149b34141797f1bdf_9e96293b46), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleValueEx_3cda2e1f20(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l1163_0385e4fdb4_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l1163_0385e4fdb4_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0a4f920dba = False
def fn____npm_cache_packages_e149b34141797f1bdf_0a4f920dba(state, local_t2p_l1300_e1827f414e_0, local_t2p_l1301_92099740ff_1, local_t2p_l1302_fa0bc6be84_2, local_t2p_l1303_885e366366_3, local_t2p_l1304_72c49bd72d_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0a4f920dba"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a4f920dba, unit_1bf7917af486, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e027055a89dc, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a4f920dba:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_a as unit_1bf7917af486
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_1 as unit_e027055a89dc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a4f920dba = True
    with state._heap.frame(state, (local_t2p_l1300_e1827f414e_0, local_t2p_l1301_92099740ff_1, local_t2p_l1302_fa0bc6be84_2, local_t2p_l1303_885e366366_3, local_t2p_l1304_72c49bd72d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("items")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l1305_e2e8581b30_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1305_e2e8581b30_8.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1304_72c49bd72d_4.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("value")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_18 = _Cell("Array")
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(True)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1306_3a991e7162_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1306_3a991e7162_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l1306_3a991e7162_20
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = "isArray"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l1307_19d812566a_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l1307_19d812566a_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l1306_3a991e7162_20
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l1307_19d812566a_27
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_30, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l1308_189a6aafe6_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l1308_189a6aafe6_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = local_t2p_l1308_189a6aafe6_33
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l1306_3a991e7162_20
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l1307_19d812566a_27
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_41 = local_t2p_l1305_e2e8581b30_8.get()
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _roots.keep(_Vector([value_44], 1))
                            local_t2p_l1309_270e541cf8_45 = _roots.bind(_Cell(value_45))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_47 = _roots.keep(local_t2p_l1309_270e541cf8_45)
                        value_48 = value_47
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_36, value_38, value_40, value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = value_50
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_52)
                value_54 = not (value_53)
                value_55 = value_54
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_57)
                if value_58:
                    _stmt_stack.append([])
                    try:
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_59)
                        raise _Return(value_59)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_60 = local_t2p_l1300_e1827f414e_0.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell("uniqueItems")
                _stmt_stack[-1].append(value_62)
                value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_61, value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = True
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_65,))
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_64, value_67)
                value_69 = value_68
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_71)
                if value_72:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_73 = _Cell("firstSeen")
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(False)
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_73, value_74)
                            _stmt_stack[-1].append(value_75)
                            local_t2p_l1310_3613d8cd44_75 = _roots.bind(_Cell(value_75))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_77 = local_t2p_l1310_3613d8cd44_75.get()
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell("Map")
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(True)
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_79, value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            with _roots.heap.scope_context:
                                try:
                                    value_83 = _Vector([], 0)
                                    local_t2p_l1311_97e8d11cca_83 = _roots.bind(_Cell(value_83))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_85 = _roots.keep(local_t2p_l1311_97e8d11cca_83)
                                value_86 = value_85
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_82, value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_78, value_89)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_91 = _Cell("i")
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(True)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_91, value_92)
                                    _stmt_stack[-1].append(value_93)
                                    local_t2p_l1312_27ee713011_93 = _roots.bind(_Cell(value_93))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_95 = local_t2p_l1312_27ee713011_93.get()
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = 0.0
                                    value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_97,))
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_96, value_99)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_101 = local_t2p_l1312_27ee713011_93.get()
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_102)
                                    _stmt_stack[-1].append(value_103)
                                    local_t2p_l1312_27ee713011_93.value = value_103
                                except (_Return, _Thrown) as _stmt_error:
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
                                            value_104 = local_t2p_l1312_27ee713011_93.get()
                                            _stmt_stack[-1].append(value_104)
                                            value_105 = _Cell(value_104)
                                            _stmt_stack[-1].append(value_105)
                                            value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105)
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = _Cell(value_106)
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = local_t2p_l1305_e2e8581b30_8.get()
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = _Cell(value_108)
                                            _stmt_stack[-1].append(value_109)
                                            value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_109)
                                            _stmt_stack[-1].append(value_110)
                                            value_111 = _Cell(value_110)
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = _Cell("length")
                                            _stmt_stack[-1].append(value_112)
                                            value_113 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_111, value_112)
                                            _stmt_stack[-1].append(value_113)
                                            value_114 = _Cell(value_113)
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = _Cell("Lt")
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_107, value_114, value_115)
                                            value_117 = value_116
                                            value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_117,))
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = _Cell(value_118)
                                            _stmt_stack[-1].append(value_119)
                                            value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_119)
                                            value_121 = value_120
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_121:
                                            break
                                        try:
                                            def value_122():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_123 = _Cell("key")
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = _Cell(False)
                                                        _stmt_stack[-1].append(value_124)
                                                        value_125 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_123, value_124)
                                                        _stmt_stack[-1].append(value_125)
                                                        local_t2p_l1313_2e9ecc8816_125 = value_125
                                                        _roots.scopes[-1].append(local_t2p_l1313_2e9ecc8816_125)
                                                    with _roots.heap.statement_context:
                                                        value_127 = _Cell("first")
                                                        _stmt_stack[-1].append(value_127)
                                                        value_128 = _Cell(False)
                                                        _stmt_stack[-1].append(value_128)
                                                        value_129 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_127, value_128)
                                                        _stmt_stack[-1].append(value_129)
                                                        local_t2p_l1314_037bf3f312_129 = value_129
                                                        _roots.scopes[-1].append(local_t2p_l1314_037bf3f312_129)
                                                    with _roots.heap.statement_context:
                                                        value_131 = local_t2p_l1313_2e9ecc8816_125
                                                        value_132 = _Cell(value_131)
                                                        _stmt_stack[-1].append(value_132)
                                                        value_133 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:6138")
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = _Cell("canonicalKey")
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = _Cell(2.0)
                                                        _stmt_stack[-1].append(value_135)
                                                        value_136 = _Cell("function canonicalKey(value, seen) {\n    if (value === null)\n        return \"z\";\n    const type = typeof value;\n    if (type !== \"object\") {\n        if (type === \"number\" && Number.isNaN(value))\n            return null;\n        const raw = String(value);\n        return `${type[0]}${raw.length}:${raw}`;\n    }\n    if (seen.has(value))\n        return null;\n    seen.add(value);\n    try {\n        if (Array.isArray(value)) {\n            const parts = [];\n            for (const item of value) {\n                const key = canonicalKey(item, seen);\n                if (key === null)\n                    return null;\n                parts.push(key);\n            }\n            return `a${parts.length}:[${parts.join(\",\")}]`;\n        }\n        const keys = Object.keys(value).sort();\n        const parts = [];\n        for (const k of keys) {\n            const key = canonicalKey(value[k], seen);\n            if (key === null)\n                return null;\n            parts.push(`${k.length}:${k}=${key}`);\n        }\n        return `o${parts.length}:{${parts.join(\",\")}}`;\n    }\n    finally {\n        seen.delete(value);\n    }\n}")
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = _Cell(True)
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = _Cell(True)
                                                        _stmt_stack[-1].append(value_138)
                                                        def value_139():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_139()
                                                            return _Function(unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8, invoke, clone, state._function_code(unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_a35a2c82f8), (state, ))
                                                        value_140 = _roots.keep(value_139())
                                                        value_141 = _Cell(value_140)
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_133, value_134, value_135, value_136, value_137, value_138, value_141)
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = _Cell(value_142)
                                                        _stmt_stack[-1].append(value_143)
                                                        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_144)
                                                        value_145 = _Cell(value_144)
                                                        _stmt_stack[-1].append(value_145)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_146 = local_t2p_l1305_e2e8581b30_8.get()
                                                                _stmt_stack[-1].append(value_146)
                                                                value_147 = _Cell(value_146)
                                                                _stmt_stack[-1].append(value_147)
                                                                value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_147)
                                                                _stmt_stack[-1].append(value_148)
                                                                value_149 = _Cell(value_148)
                                                                _stmt_stack[-1].append(value_149)
                                                                value_150 = local_t2p_l1312_27ee713011_93.get()
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = _Cell(value_150)
                                                                _stmt_stack[-1].append(value_151)
                                                                value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151)
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = _Cell(value_152)
                                                                _stmt_stack[-1].append(value_153)
                                                                value_154 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_149, value_153)
                                                                _stmt_stack[-1].append(value_154)
                                                                value_155 = _Cell(value_154)
                                                                _stmt_stack[-1].append(value_155)
                                                                value_156 = _Cell("Set")
                                                                _stmt_stack[-1].append(value_156)
                                                                value_157 = _Cell(True)
                                                                _stmt_stack[-1].append(value_157)
                                                                value_158 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_156, value_157)
                                                                _stmt_stack[-1].append(value_158)
                                                                value_159 = _Cell(value_158)
                                                                _stmt_stack[-1].append(value_159)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_160 = _Vector([], 0)
                                                                        local_t2p_l1315_6d85839cc5_160 = _roots.bind(_Cell(value_160))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_162 = _roots.keep(local_t2p_l1315_6d85839cc5_160)
                                                                    value_163 = value_162
                                                                value_164 = _Cell(value_163)
                                                                _stmt_stack[-1].append(value_164)
                                                                value_165 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_159, value_164)
                                                                _stmt_stack[-1].append(value_165)
                                                                value_166 = _Cell(value_165)
                                                                _stmt_stack[-1].append(value_166)
                                                                value_167 = _roots.keep(_Vector([value_155, value_166], 2))
                                                                local_t2p_l1316_94b83c0777_167 = _roots.bind(_Cell(value_167))
                                                            value_169 = _roots.keep(local_t2p_l1316_94b83c0777_167)
                                                            value_170 = value_169
                                                        value_171 = _Cell(value_170)
                                                        _stmt_stack[-1].append(value_171)
                                                        value_172 = _Cell("canonicalKey")
                                                        _stmt_stack[-1].append(value_172)
                                                        value_173 = _Cell(True)
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_143, value_145, value_171, value_172, value_173)
                                                        _stmt_stack[-1].append(value_174)
                                                        value_175 = _Cell(value_174)
                                                        _stmt_stack[-1].append(value_175)
                                                        value_176 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_132, value_175)
                                                    with _roots.heap.statement_context:
                                                        value_177 = local_t2p_l1313_2e9ecc8816_125
                                                        value_178 = _Cell(value_177)
                                                        _stmt_stack[-1].append(value_178)
                                                        value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_178)
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = _Cell(value_179)
                                                        _stmt_stack[-1].append(value_180)
                                                        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                        _stmt_stack[-1].append(value_181)
                                                        value_182 = _Cell(value_181)
                                                        _stmt_stack[-1].append(value_182)
                                                        value_183 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_180, value_182)
                                                        value_184 = value_183
                                                        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_184,))
                                                        _stmt_stack[-1].append(value_185)
                                                        value_186 = _Cell(value_185)
                                                        _stmt_stack[-1].append(value_186)
                                                        value_187 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_186)
                                                        if value_187:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_188 = local_t2p_l1314_037bf3f312_129
                                                        value_189 = _Cell(value_188)
                                                        _stmt_stack[-1].append(value_189)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_190 = local_t2p_l1310_3613d8cd44_75.get()
                                                                _stmt_stack[-1].append(value_190)
                                                                value_191 = _Cell(value_190)
                                                                _stmt_stack[-1].append(value_191)
                                                                value_192 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_191)
                                                                _stmt_stack[-1].append(value_192)
                                                                local_t2p_l1317_65ba9e4b78_192 = value_192
                                                                _roots.scopes[-1].append(local_t2p_l1317_65ba9e4b78_192)
                                                            with _roots.heap.statement_context:
                                                                value_194 = local_t2p_l1317_65ba9e4b78_192
                                                                value_195 = _Cell(value_194)
                                                                _stmt_stack[-1].append(value_195)
                                                                value_196 = "get"
                                                                value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
                                                                _stmt_stack[-1].append(value_197)
                                                                value_198 = _Cell(value_197)
                                                                _stmt_stack[-1].append(value_198)
                                                                value_199 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_195, value_198)
                                                                _stmt_stack[-1].append(value_199)
                                                                local_t2p_l1318_7602cd944c_199 = value_199
                                                                _roots.scopes[-1].append(local_t2p_l1318_7602cd944c_199)
                                                            with _roots.heap.statement_context:
                                                                value_201 = local_t2p_l1317_65ba9e4b78_192
                                                                value_202 = _Cell(value_201)
                                                                _stmt_stack[-1].append(value_202)
                                                                value_203 = local_t2p_l1318_7602cd944c_199
                                                                value_204 = _Cell(value_203)
                                                                _stmt_stack[-1].append(value_204)
                                                                value_205 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_202, value_204)
                                                                _stmt_stack[-1].append(value_205)
                                                                local_t2p_l1319_8e6c12d567_205 = value_205
                                                                _roots.scopes[-1].append(local_t2p_l1319_8e6c12d567_205)
                                                            value_207 = local_t2p_l1319_8e6c12d567_205
                                                            value_208 = _Cell(value_207)
                                                            _stmt_stack[-1].append(value_208)
                                                            value_209 = local_t2p_l1317_65ba9e4b78_192
                                                            value_210 = _Cell(value_209)
                                                            _stmt_stack[-1].append(value_210)
                                                            value_211 = local_t2p_l1318_7602cd944c_199
                                                            value_212 = _Cell(value_211)
                                                            _stmt_stack[-1].append(value_212)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_213 = local_t2p_l1313_2e9ecc8816_125
                                                                    value_214 = _Cell(value_213)
                                                                    _stmt_stack[-1].append(value_214)
                                                                    value_215 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_214)
                                                                    _stmt_stack[-1].append(value_215)
                                                                    value_216 = _Cell(value_215)
                                                                    _stmt_stack[-1].append(value_216)
                                                                    value_217 = _roots.keep(_Vector([value_216], 1))
                                                                    local_t2p_l1320_0e63055124_217 = _roots.bind(_Cell(value_217))
                                                                value_219 = _roots.keep(local_t2p_l1320_0e63055124_217)
                                                                value_220 = value_219
                                                            value_221 = _Cell(value_220)
                                                            _stmt_stack[-1].append(value_221)
                                                            value_222 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_208, value_210, value_212, value_221)
                                                            _stmt_stack[-1].append(value_222)
                                                            value_223 = value_222
                                                        value_224 = _Cell(value_223)
                                                        _stmt_stack[-1].append(value_224)
                                                        value_225 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_189, value_224)
                                                    with _roots.heap.statement_context:
                                                        value_226 = local_t2p_l1314_037bf3f312_129
                                                        value_227 = _Cell(value_226)
                                                        _stmt_stack[-1].append(value_227)
                                                        value_228 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_227)
                                                        _stmt_stack[-1].append(value_228)
                                                        value_229 = _Cell(value_228)
                                                        _stmt_stack[-1].append(value_229)
                                                        value_230 = _Cell("undefined")
                                                        _stmt_stack[-1].append(value_230)
                                                        value_231 = _Cell(True)
                                                        _stmt_stack[-1].append(value_231)
                                                        value_232 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_230, value_231)
                                                        _stmt_stack[-1].append(value_232)
                                                        value_233 = _Cell(value_232)
                                                        _stmt_stack[-1].append(value_233)
                                                        value_234 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_229, value_233)
                                                        value_235 = value_234
                                                        value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_235,))
                                                        _stmt_stack[-1].append(value_236)
                                                        value_237 = _Cell(value_236)
                                                        _stmt_stack[-1].append(value_237)
                                                        value_238 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_237)
                                                        if value_238:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_239 = local_t2p_l1310_3613d8cd44_75.get()
                                                                        _stmt_stack[-1].append(value_239)
                                                                        value_240 = _Cell(value_239)
                                                                        _stmt_stack[-1].append(value_240)
                                                                        value_241 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_240)
                                                                        _stmt_stack[-1].append(value_241)
                                                                        local_t2p_l1321_25514f801d_241 = value_241
                                                                        _roots.scopes[-1].append(local_t2p_l1321_25514f801d_241)
                                                                    with _roots.heap.statement_context:
                                                                        value_243 = local_t2p_l1321_25514f801d_241
                                                                        value_244 = _Cell(value_243)
                                                                        _stmt_stack[-1].append(value_244)
                                                                        value_245 = "set"
                                                                        value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_245,))
                                                                        _stmt_stack[-1].append(value_246)
                                                                        value_247 = _Cell(value_246)
                                                                        _stmt_stack[-1].append(value_247)
                                                                        value_248 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_244, value_247)
                                                                        _stmt_stack[-1].append(value_248)
                                                                        local_t2p_l1322_756a391089_248 = value_248
                                                                        _roots.scopes[-1].append(local_t2p_l1322_756a391089_248)
                                                                    with _roots.heap.statement_context:
                                                                        value_250 = local_t2p_l1321_25514f801d_241
                                                                        value_251 = _Cell(value_250)
                                                                        _stmt_stack[-1].append(value_251)
                                                                        value_252 = local_t2p_l1322_756a391089_248
                                                                        value_253 = _Cell(value_252)
                                                                        _stmt_stack[-1].append(value_253)
                                                                        value_254 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_251, value_253)
                                                                        _stmt_stack[-1].append(value_254)
                                                                        local_t2p_l1323_d093f98300_254 = value_254
                                                                        _roots.scopes[-1].append(local_t2p_l1323_d093f98300_254)
                                                                    value_256 = local_t2p_l1323_d093f98300_254
                                                                    value_257 = _Cell(value_256)
                                                                    _stmt_stack[-1].append(value_257)
                                                                    value_258 = local_t2p_l1321_25514f801d_241
                                                                    value_259 = _Cell(value_258)
                                                                    _stmt_stack[-1].append(value_259)
                                                                    value_260 = local_t2p_l1322_756a391089_248
                                                                    value_261 = _Cell(value_260)
                                                                    _stmt_stack[-1].append(value_261)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_262 = local_t2p_l1313_2e9ecc8816_125
                                                                            value_263 = _Cell(value_262)
                                                                            _stmt_stack[-1].append(value_263)
                                                                            value_264 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_263)
                                                                            _stmt_stack[-1].append(value_264)
                                                                            value_265 = _Cell(value_264)
                                                                            _stmt_stack[-1].append(value_265)
                                                                            value_266 = local_t2p_l1312_27ee713011_93.get()
                                                                            _stmt_stack[-1].append(value_266)
                                                                            value_267 = _Cell(value_266)
                                                                            _stmt_stack[-1].append(value_267)
                                                                            value_268 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_267)
                                                                            _stmt_stack[-1].append(value_268)
                                                                            value_269 = _Cell(value_268)
                                                                            _stmt_stack[-1].append(value_269)
                                                                            value_270 = _roots.keep(_Vector([value_265, value_269], 2))
                                                                            local_t2p_l1324_4e4b2a8f03_270 = _roots.bind(_Cell(value_270))
                                                                        value_272 = _roots.keep(local_t2p_l1324_4e4b2a8f03_270)
                                                                        value_273 = value_272
                                                                    value_274 = _Cell(value_273)
                                                                    _stmt_stack[-1].append(value_274)
                                                                    value_275 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_257, value_259, value_261, value_274)
                                                                    _stmt_stack[-1].append(value_275)
                                                                    value_276 = value_275
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_277 = local_t2p_l1304_72c49bd72d_4.get()
                                                                _stmt_stack[-1].append(value_277)
                                                                value_278 = _Cell(value_277)
                                                                _stmt_stack[-1].append(value_278)
                                                                value_279 = _Cell("issues")
                                                                _stmt_stack[-1].append(value_279)
                                                                value_280 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_278, value_279)
                                                                _stmt_stack[-1].append(value_280)
                                                                local_t2p_l1325_1b71715160_280 = value_280
                                                                _roots.scopes[-1].append(local_t2p_l1325_1b71715160_280)
                                                            with _roots.heap.statement_context:
                                                                value_282 = local_t2p_l1325_1b71715160_280
                                                                value_283 = _Cell(value_282)
                                                                _stmt_stack[-1].append(value_283)
                                                                value_284 = "push"
                                                                value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_284,))
                                                                _stmt_stack[-1].append(value_285)
                                                                value_286 = _Cell(value_285)
                                                                _stmt_stack[-1].append(value_286)
                                                                value_287 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_283, value_286)
                                                                _stmt_stack[-1].append(value_287)
                                                                local_t2p_l1326_d8536add1b_287 = value_287
                                                                _roots.scopes[-1].append(local_t2p_l1326_d8536add1b_287)
                                                            with _roots.heap.statement_context:
                                                                value_289 = local_t2p_l1325_1b71715160_280
                                                                value_290 = _Cell(value_289)
                                                                _stmt_stack[-1].append(value_290)
                                                                value_291 = local_t2p_l1326_d8536add1b_287
                                                                value_292 = _Cell(value_291)
                                                                _stmt_stack[-1].append(value_292)
                                                                value_293 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_290, value_292)
                                                                _stmt_stack[-1].append(value_293)
                                                                local_t2p_l1327_535037eea0_293 = value_293
                                                                _roots.scopes[-1].append(local_t2p_l1327_535037eea0_293)
                                                            value_295 = local_t2p_l1327_535037eea0_293
                                                            value_296 = _Cell(value_295)
                                                            _stmt_stack[-1].append(value_296)
                                                            value_297 = local_t2p_l1325_1b71715160_280
                                                            value_298 = _Cell(value_297)
                                                            _stmt_stack[-1].append(value_298)
                                                            value_299 = local_t2p_l1326_d8536add1b_287
                                                            value_300 = _Cell(value_299)
                                                            _stmt_stack[-1].append(value_300)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_301 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                            _stmt_stack[-1].append(value_301)
                                                                            local_t2p_l1328_df27689e03_301 = value_301
                                                                            _roots.scopes[-1].append(local_t2p_l1328_df27689e03_301)
                                                                        with _roots.heap.statement_context:
                                                                            value_303 = local_t2p_l1328_df27689e03_301
                                                                            value_304 = _Cell(value_303)
                                                                            _stmt_stack[-1].append(value_304)
                                                                            value_305 = _Cell("code")
                                                                            _stmt_stack[-1].append(value_305)
                                                                            value_306 = "custom"
                                                                            value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_306,))
                                                                            _stmt_stack[-1].append(value_307)
                                                                            value_308 = _Cell(value_307)
                                                                            _stmt_stack[-1].append(value_308)
                                                                            value_309 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_304, value_305, value_308)
                                                                        with _roots.heap.statement_context:
                                                                            value_310 = local_t2p_l1328_df27689e03_301
                                                                            value_311 = _Cell(value_310)
                                                                            _stmt_stack[-1].append(value_311)
                                                                            value_312 = _Cell("message")
                                                                            _stmt_stack[-1].append(value_312)
                                                                            value_313 = "Array items must be unique: element at index "
                                                                            value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_313,))
                                                                            _stmt_stack[-1].append(value_314)
                                                                            value_315 = _Cell(value_314)
                                                                            _stmt_stack[-1].append(value_315)
                                                                            value_316 = local_t2p_l1312_27ee713011_93.get()
                                                                            _stmt_stack[-1].append(value_316)
                                                                            value_317 = _Cell(value_316)
                                                                            _stmt_stack[-1].append(value_317)
                                                                            value_318 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_317)
                                                                            _stmt_stack[-1].append(value_318)
                                                                            value_319 = _Cell(value_318)
                                                                            _stmt_stack[-1].append(value_319)
                                                                            value_320 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_319)
                                                                            _stmt_stack[-1].append(value_320)
                                                                            value_321 = _Cell(value_320)
                                                                            _stmt_stack[-1].append(value_321)
                                                                            value_322 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_315, value_321)
                                                                            _stmt_stack[-1].append(value_322)
                                                                            value_323 = _Cell(value_322)
                                                                            _stmt_stack[-1].append(value_323)
                                                                            value_324 = " duplicates the one at index "
                                                                            value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_324,))
                                                                            _stmt_stack[-1].append(value_325)
                                                                            value_326 = _Cell(value_325)
                                                                            _stmt_stack[-1].append(value_326)
                                                                            value_327 = local_t2p_l1314_037bf3f312_129
                                                                            value_328 = _Cell(value_327)
                                                                            _stmt_stack[-1].append(value_328)
                                                                            value_329 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_328)
                                                                            _stmt_stack[-1].append(value_329)
                                                                            value_330 = _Cell(value_329)
                                                                            _stmt_stack[-1].append(value_330)
                                                                            value_331 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_330)
                                                                            _stmt_stack[-1].append(value_331)
                                                                            value_332 = _Cell(value_331)
                                                                            _stmt_stack[-1].append(value_332)
                                                                            value_333 = ""
                                                                            value_334 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_333,))
                                                                            _stmt_stack[-1].append(value_334)
                                                                            value_335 = _Cell(value_334)
                                                                            _stmt_stack[-1].append(value_335)
                                                                            value_336 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_332, value_335)
                                                                            _stmt_stack[-1].append(value_336)
                                                                            value_337 = _Cell(value_336)
                                                                            _stmt_stack[-1].append(value_337)
                                                                            value_338 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_326, value_337)
                                                                            _stmt_stack[-1].append(value_338)
                                                                            value_339 = _Cell(value_338)
                                                                            _stmt_stack[-1].append(value_339)
                                                                            value_340 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_323, value_339)
                                                                            _stmt_stack[-1].append(value_340)
                                                                            value_341 = _Cell(value_340)
                                                                            _stmt_stack[-1].append(value_341)
                                                                            value_342 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_311, value_312, value_341)
                                                                        with _roots.heap.statement_context:
                                                                            value_343 = local_t2p_l1328_df27689e03_301
                                                                            value_344 = _Cell(value_343)
                                                                            _stmt_stack[-1].append(value_344)
                                                                            value_345 = _Cell("input")
                                                                            _stmt_stack[-1].append(value_345)
                                                                            value_346 = local_t2p_l1305_e2e8581b30_8.get()
                                                                            _stmt_stack[-1].append(value_346)
                                                                            value_347 = _Cell(value_346)
                                                                            _stmt_stack[-1].append(value_347)
                                                                            value_348 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_347)
                                                                            _stmt_stack[-1].append(value_348)
                                                                            value_349 = _Cell(value_348)
                                                                            _stmt_stack[-1].append(value_349)
                                                                            value_350 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_344, value_345, value_349)
                                                                        with _roots.heap.statement_context:
                                                                            value_351 = local_t2p_l1328_df27689e03_301
                                                                            value_352 = _Cell(value_351)
                                                                            _stmt_stack[-1].append(value_352)
                                                                            value_353 = _Cell("path")
                                                                            _stmt_stack[-1].append(value_353)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_354 = local_t2p_l1312_27ee713011_93.get()
                                                                                    _stmt_stack[-1].append(value_354)
                                                                                    value_355 = _Cell(value_354)
                                                                                    _stmt_stack[-1].append(value_355)
                                                                                    value_356 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_355)
                                                                                    _stmt_stack[-1].append(value_356)
                                                                                    value_357 = _Cell(value_356)
                                                                                    _stmt_stack[-1].append(value_357)
                                                                                    value_358 = _roots.keep(_Vector([value_357], 1))
                                                                                    local_t2p_l1329_27b9b079a7_358 = _roots.bind(_Cell(value_358))
                                                                                value_360 = _roots.keep(local_t2p_l1329_27b9b079a7_358)
                                                                                value_361 = value_360
                                                                            value_362 = _Cell(value_361)
                                                                            _stmt_stack[-1].append(value_362)
                                                                            value_363 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_362)
                                                                            _stmt_stack[-1].append(value_363)
                                                                            value_364 = _Cell(value_363)
                                                                            _stmt_stack[-1].append(value_364)
                                                                            value_365 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_352, value_353, value_364)
                                                                        with _roots.heap.statement_context:
                                                                            value_366 = local_t2p_l1328_df27689e03_301
                                                                            value_367 = _Cell(value_366)
                                                                            _stmt_stack[-1].append(value_367)
                                                                            value_368 = _Cell("continue")
                                                                            _stmt_stack[-1].append(value_368)
                                                                            value_369 = True
                                                                            value_370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_369,))
                                                                            _stmt_stack[-1].append(value_370)
                                                                            value_371 = _Cell(value_370)
                                                                            _stmt_stack[-1].append(value_371)
                                                                            value_372 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_367, value_368, value_371)
                                                                        value_373 = local_t2p_l1328_df27689e03_301
                                                                        value_374 = value_373
                                                                    value_375 = _Cell(value_374)
                                                                    _stmt_stack[-1].append(value_375)
                                                                    value_376 = _roots.keep(_Vector([value_375], 1))
                                                                    local_t2p_l1330_c9453930cf_376 = _roots.bind(_Cell(value_376))
                                                                value_378 = _roots.keep(local_t2p_l1330_c9453930cf_376)
                                                                value_379 = value_378
                                                            value_380 = _Cell(value_379)
                                                            _stmt_stack[-1].append(value_380)
                                                            value_381 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_296, value_298, value_300, value_380)
                                                            _stmt_stack[-1].append(value_381)
                                                            value_382 = value_381
                                            value_122()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_383():
                                                _stmt_stack.append([])
                                                try:
                                                    value_384 = local_t2p_l1312_27ee713011_93.get()
                                                    _stmt_stack[-1].append(value_384)
                                                    value_385 = _Cell(value_384)
                                                    _stmt_stack[-1].append(value_385)
                                                    value_386 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_385)
                                                    _stmt_stack[-1].append(value_386)
                                                    local_t2p_l1312_27ee713011_93.value = value_386
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                            value_387 = local_t2p_l1312_27ee713011_93.get()
                                                            _stmt_stack[-1].append(value_387)
                                                            value_388 = _Cell(value_387)
                                                            _stmt_stack[-1].append(value_388)
                                                            value_389 = _Cell("i")
                                                            _stmt_stack[-1].append(value_389)
                                                            value_390 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_388, value_389)
                                                            _stmt_stack[-1].append(value_390)
                                                            value_391 = _Cell(value_390)
                                                            _stmt_stack[-1].append(value_391)
                                                            value_392 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_391)
                                                            _stmt_stack[-1].append(value_392)
                                                            local_t2p_l1331_4485f46601_392 = value_392
                                                            _roots.scopes[-1].append(local_t2p_l1331_4485f46601_392)
                                                        with _roots.heap.statement_context:
                                                            value_394 = local_t2p_l1331_4485f46601_392
                                                            value_395 = _Cell(value_394)
                                                            _stmt_stack[-1].append(value_395)
                                                            value_396 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_396)
                                                            value_397 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_395, value_396)
                                                            _stmt_stack[-1].append(value_397)
                                                            local_t2p_l1332_d3a753b02b_397 = value_397
                                                            _roots.scopes[-1].append(local_t2p_l1332_d3a753b02b_397)
                                                        with _roots.heap.statement_context:
                                                            value_399 = local_t2p_l1312_27ee713011_93.get()
                                                            _stmt_stack[-1].append(value_399)
                                                            value_400 = _Cell(value_399)
                                                            _stmt_stack[-1].append(value_400)
                                                            value_401 = local_t2p_l1332_d3a753b02b_397
                                                            value_402 = _Cell(value_401)
                                                            _stmt_stack[-1].append(value_402)
                                                            value_403 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_400, value_402)
                                                        value_404 = local_t2p_l1331_4485f46601_392
                                                        value_405 = value_404
                                            value_383()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                else:
                    pass
            with _roots.heap.statement_context:
                value_406 = local_t2p_l1300_e1827f414e_0.get()
                _stmt_stack[-1].append(value_406)
                value_407 = _Cell(value_406)
                _stmt_stack[-1].append(value_407)
                value_408 = _Cell("containsSchema")
                _stmt_stack[-1].append(value_408)
                value_409 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_407, value_408)
                _stmt_stack[-1].append(value_409)
                value_410 = _Cell(value_409)
                _stmt_stack[-1].append(value_410)
                value_411 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_410)
                if value_411:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_412 = _Cell("minContains")
                            _stmt_stack[-1].append(value_412)
                            value_413 = _Cell(False)
                            _stmt_stack[-1].append(value_413)
                            value_414 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_412, value_413)
                            _stmt_stack[-1].append(value_414)
                            local_t2p_l1333_9295fcca58_414 = _roots.bind(_Cell(value_414))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_416 = _Cell("ceiling")
                            _stmt_stack[-1].append(value_416)
                            value_417 = _Cell(False)
                            _stmt_stack[-1].append(value_417)
                            value_418 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_416, value_417)
                            _stmt_stack[-1].append(value_418)
                            local_t2p_l1334_c303ee934b_418 = _roots.bind(_Cell(value_418))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_420 = _Cell("matches")
                            _stmt_stack[-1].append(value_420)
                            value_421 = _Cell(True)
                            _stmt_stack[-1].append(value_421)
                            value_422 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_420, value_421)
                            _stmt_stack[-1].append(value_422)
                            local_t2p_l1335_3202cb875a_422 = _roots.bind(_Cell(value_422))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_424 = local_t2p_l1333_9295fcca58_414.get()
                            _stmt_stack[-1].append(value_424)
                            value_425 = _Cell(value_424)
                            _stmt_stack[-1].append(value_425)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_426 = local_t2p_l1300_e1827f414e_0.get()
                                    _stmt_stack[-1].append(value_426)
                                    value_427 = _Cell(value_426)
                                    _stmt_stack[-1].append(value_427)
                                    value_428 = _Cell("minContains")
                                    _stmt_stack[-1].append(value_428)
                                    value_429 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_427, value_428)
                                    _stmt_stack[-1].append(value_429)
                                    local_t2p_l1336_2c2947d66e_429 = value_429
                                    _roots.scopes[-1].append(local_t2p_l1336_2c2947d66e_429)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_431 = local_t2p_l1336_2c2947d66e_429
                                value_432 = value_431.tag
                                value_433 = value_432 == 0
                                value_434 = value_433
                                if not value_433:
                                    value_435 = local_t2p_l1336_2c2947d66e_429
                                    value_436 = value_435.tag
                                    value_437 = value_436 == 1
                                    value_434 = value_437
                                if value_434:
                                    value_439 = 1.0
                                    value_440 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_439,))
                                    _stmt_stack[-1].append(value_440)
                                    value_438 = value_440
                                else:
                                    value_441 = local_t2p_l1336_2c2947d66e_429
                                    value_438 = value_441
                                value_442 = _roots.keep(value_438)
                            value_443 = _Cell(value_442)
                            _stmt_stack[-1].append(value_443)
                            value_444 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_425, value_443)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_445 = local_t2p_l1334_c303ee934b_418.get()
                            _stmt_stack[-1].append(value_445)
                            value_446 = _Cell(value_445)
                            _stmt_stack[-1].append(value_446)
                            value_447 = local_t2p_l1300_e1827f414e_0.get()
                            _stmt_stack[-1].append(value_447)
                            value_448 = _Cell(value_447)
                            _stmt_stack[-1].append(value_448)
                            value_449 = _Cell("maxContains")
                            _stmt_stack[-1].append(value_449)
                            value_450 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_448, value_449)
                            _stmt_stack[-1].append(value_450)
                            value_451 = _Cell(value_450)
                            _stmt_stack[-1].append(value_451)
                            value_452 = _Cell("undefined")
                            _stmt_stack[-1].append(value_452)
                            value_453 = _Cell(True)
                            _stmt_stack[-1].append(value_453)
                            value_454 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_452, value_453)
                            _stmt_stack[-1].append(value_454)
                            value_455 = _Cell(value_454)
                            _stmt_stack[-1].append(value_455)
                            value_456 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_451, value_455)
                            value_457 = not (value_456)
                            value_458 = value_457
                            value_459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_458,))
                            _stmt_stack[-1].append(value_459)
                            value_460 = _Cell(value_459)
                            _stmt_stack[-1].append(value_460)
                            value_461 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_460)
                            if value_461:
                                value_463 = local_t2p_l1300_e1827f414e_0.get()
                                _stmt_stack[-1].append(value_463)
                                value_464 = _Cell(value_463)
                                _stmt_stack[-1].append(value_464)
                                value_465 = _Cell("maxContains")
                                _stmt_stack[-1].append(value_465)
                                value_466 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_464, value_465)
                                _stmt_stack[-1].append(value_466)
                                value_467 = _Cell(value_466)
                                _stmt_stack[-1].append(value_467)
                                value_468 = 1.0
                                value_469 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_468,))
                                _stmt_stack[-1].append(value_469)
                                value_470 = _Cell(value_469)
                                _stmt_stack[-1].append(value_470)
                                value_471 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_467, value_470)
                                _stmt_stack[-1].append(value_471)
                                value_462 = value_471
                            else:
                                value_472 = _Cell("Number")
                                _stmt_stack[-1].append(value_472)
                                value_473 = _Cell(True)
                                _stmt_stack[-1].append(value_473)
                                value_474 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_472, value_473)
                                _stmt_stack[-1].append(value_474)
                                value_475 = _Cell(value_474)
                                _stmt_stack[-1].append(value_475)
                                value_476 = _Cell("POSITIVE_INFINITY")
                                _stmt_stack[-1].append(value_476)
                                value_477 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_475, value_476)
                                _stmt_stack[-1].append(value_477)
                                value_462 = value_477
                            value_478 = _Cell(value_462)
                            _stmt_stack[-1].append(value_478)
                            value_479 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_446, value_478)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_480 = local_t2p_l1335_3202cb875a_422.get()
                            _stmt_stack[-1].append(value_480)
                            value_481 = _Cell(value_480)
                            _stmt_stack[-1].append(value_481)
                            value_482 = 0.0
                            value_483 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_482,))
                            _stmt_stack[-1].append(value_483)
                            value_484 = _Cell(value_483)
                            _stmt_stack[-1].append(value_484)
                            value_485 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_481, value_484)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_486 = local_t2p_l1305_e2e8581b30_8.get()
                                    _stmt_stack[-1].append(value_486)
                                    value_487 = _Cell(value_486)
                                    _stmt_stack[-1].append(value_487)
                                    value_488 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_487)
                                    _stmt_stack[-1].append(value_488)
                                    value_489 = _Cell(value_488)
                                    _stmt_stack[-1].append(value_489)
                                    value_490 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_489)
                                    _stmt_stack[-1].append(value_490)
                                    local_t2p_l1337_2c99b6794c_490 = _roots.bind(_Cell(value_490))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_492 = local_t2p_l1337_2c99b6794c_490.get()
                                    _stmt_stack[-1].append(value_492)
                                    value_493 = _Cell(value_492)
                                    _stmt_stack[-1].append(value_493)
                                    value_494 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_494)
                                    value_495 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_493, value_494)
                                    local_t2p_l1338_7ba322e636_495 = value_495
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_497 = None
                                    try:
                                        try:
                                            def value_499():
                                                nonlocal local_t2p_l1338_7ba322e636_495
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_500 = local_t2p_l1338_7ba322e636_495
                                                            value_501 = value_500 >= 0.0
                                                            value_502 = value_501
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_502:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_503 = local_t2p_l1337_2c99b6794c_490.get()
                                                                    _stmt_stack[-1].append(value_503)
                                                                    value_504 = _Cell(value_503)
                                                                    _stmt_stack[-1].append(value_504)
                                                                    value_505 = local_t2p_l1338_7ba322e636_495
                                                                    value_506 = _Cell(value_505)
                                                                    _stmt_stack[-1].append(value_506)
                                                                    value_507 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_504, value_506)
                                                                    _stmt_stack[-1].append(value_507)
                                                                    local_t2p_l1339_d829d05837_507 = value_507
                                                                    _roots.scopes[-1].append(local_t2p_l1339_d829d05837_507)
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_509 = local_t2p_l1300_e1827f414e_0.get()
                                                                                    _stmt_stack[-1].append(value_509)
                                                                                    value_510 = _Cell(value_509)
                                                                                    _stmt_stack[-1].append(value_510)
                                                                                    value_511 = _Cell("containsSchema")
                                                                                    _stmt_stack[-1].append(value_511)
                                                                                    value_512 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_510, value_511)
                                                                                    _stmt_stack[-1].append(value_512)
                                                                                    local_t2p_l1340_856eb1152f_512 = value_512
                                                                                    _roots.scopes[-1].append(local_t2p_l1340_856eb1152f_512)
                                                                                with _roots.heap.statement_context:
                                                                                    value_514 = local_t2p_l1340_856eb1152f_512
                                                                                    value_515 = _Cell(value_514)
                                                                                    _stmt_stack[-1].append(value_515)
                                                                                    value_516 = "safeParse"
                                                                                    value_517 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_516,))
                                                                                    _stmt_stack[-1].append(value_517)
                                                                                    value_518 = _Cell(value_517)
                                                                                    _stmt_stack[-1].append(value_518)
                                                                                    value_519 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_515, value_518)
                                                                                    _stmt_stack[-1].append(value_519)
                                                                                    local_t2p_l1341_bd7abc058d_519 = value_519
                                                                                    _roots.scopes[-1].append(local_t2p_l1341_bd7abc058d_519)
                                                                                with _roots.heap.statement_context:
                                                                                    value_521 = local_t2p_l1340_856eb1152f_512
                                                                                    value_522 = _Cell(value_521)
                                                                                    _stmt_stack[-1].append(value_522)
                                                                                    value_523 = local_t2p_l1341_bd7abc058d_519
                                                                                    value_524 = _Cell(value_523)
                                                                                    _stmt_stack[-1].append(value_524)
                                                                                    value_525 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_522, value_524)
                                                                                    _stmt_stack[-1].append(value_525)
                                                                                    local_t2p_l1342_ce08cb95c6_525 = value_525
                                                                                    _roots.scopes[-1].append(local_t2p_l1342_ce08cb95c6_525)
                                                                                value_527 = local_t2p_l1342_ce08cb95c6_525
                                                                                value_528 = _Cell(value_527)
                                                                                _stmt_stack[-1].append(value_528)
                                                                                value_529 = local_t2p_l1340_856eb1152f_512
                                                                                value_530 = _Cell(value_529)
                                                                                _stmt_stack[-1].append(value_530)
                                                                                value_531 = local_t2p_l1341_bd7abc058d_519
                                                                                value_532 = _Cell(value_531)
                                                                                _stmt_stack[-1].append(value_532)
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_533 = local_t2p_l1339_d829d05837_507
                                                                                        value_534 = _Cell(value_533)
                                                                                        value_535 = _Vector([value_534], 1)
                                                                                        local_t2p_l1343_5f626a2bcc_535 = _roots.bind(_Cell(value_535))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_537 = _roots.keep(local_t2p_l1343_5f626a2bcc_535)
                                                                                    value_538 = value_537
                                                                                value_539 = _Cell(value_538)
                                                                                _stmt_stack[-1].append(value_539)
                                                                                value_540 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_528, value_530, value_532, value_539)
                                                                                _stmt_stack[-1].append(value_540)
                                                                                value_541 = value_540
                                                                            value_542 = _Cell(value_541)
                                                                            _stmt_stack[-1].append(value_542)
                                                                            value_543 = _Cell("success")
                                                                            _stmt_stack[-1].append(value_543)
                                                                            value_544 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_542, value_543)
                                                                            _stmt_stack[-1].append(value_544)
                                                                            local_t2p_l1344_a1f778db97_544 = value_544
                                                                            _roots.scopes[-1].append(local_t2p_l1344_a1f778db97_544)
                                                                        value_546 = local_t2p_l1344_a1f778db97_544
                                                                        value_547 = _Cell(value_546)
                                                                        _stmt_stack[-1].append(value_547)
                                                                        value_548 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_547)
                                                                        if value_548:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_550 = local_t2p_l1335_3202cb875a_422.get()
                                                                                    _stmt_stack[-1].append(value_550)
                                                                                    value_551 = _Cell(value_550)
                                                                                    _stmt_stack[-1].append(value_551)
                                                                                    value_552 = _Cell("matches")
                                                                                    _stmt_stack[-1].append(value_552)
                                                                                    value_553 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_551, value_552)
                                                                                    _stmt_stack[-1].append(value_553)
                                                                                    value_554 = _Cell(value_553)
                                                                                    _stmt_stack[-1].append(value_554)
                                                                                    value_555 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_554)
                                                                                    _stmt_stack[-1].append(value_555)
                                                                                    local_t2p_l1345_5857ac74f1_555 = value_555
                                                                                    _roots.scopes[-1].append(local_t2p_l1345_5857ac74f1_555)
                                                                                with _roots.heap.statement_context:
                                                                                    value_557 = local_t2p_l1345_5857ac74f1_555
                                                                                    value_558 = _Cell(value_557)
                                                                                    _stmt_stack[-1].append(value_558)
                                                                                    value_559 = _Cell(1.0)
                                                                                    _stmt_stack[-1].append(value_559)
                                                                                    value_560 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_558, value_559)
                                                                                    _stmt_stack[-1].append(value_560)
                                                                                    local_t2p_l1346_ad29a86e6d_560 = value_560
                                                                                    _roots.scopes[-1].append(local_t2p_l1346_ad29a86e6d_560)
                                                                                with _roots.heap.statement_context:
                                                                                    value_562 = local_t2p_l1335_3202cb875a_422.get()
                                                                                    _stmt_stack[-1].append(value_562)
                                                                                    value_563 = _Cell(value_562)
                                                                                    _stmt_stack[-1].append(value_563)
                                                                                    value_564 = local_t2p_l1346_ad29a86e6d_560
                                                                                    value_565 = _Cell(value_564)
                                                                                    _stmt_stack[-1].append(value_565)
                                                                                    value_566 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_563, value_565)
                                                                                value_567 = local_t2p_l1346_ad29a86e6d_560
                                                                                value_568 = value_567
                                                                            value_569 = _Cell(value_568)
                                                                            _stmt_stack[-1].append(value_569)
                                                                            value_570 = local_t2p_l1334_c303ee934b_418.get()
                                                                            _stmt_stack[-1].append(value_570)
                                                                            value_571 = _Cell(value_570)
                                                                            _stmt_stack[-1].append(value_571)
                                                                            value_572 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_571)
                                                                            _stmt_stack[-1].append(value_572)
                                                                            value_573 = _Cell(value_572)
                                                                            _stmt_stack[-1].append(value_573)
                                                                            value_574 = _Cell("Ge")
                                                                            _stmt_stack[-1].append(value_574)
                                                                            value_575 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_569, value_573, value_574)
                                                                            value_576 = value_575
                                                                            value_577 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_576,))
                                                                            _stmt_stack[-1].append(value_577)
                                                                            value_549 = value_577
                                                                        else:
                                                                            value_578 = local_t2p_l1344_a1f778db97_544
                                                                            value_549 = value_578
                                                                        value_579 = _roots.keep(value_549)
                                                                    value_580 = _Cell(value_579)
                                                                    _stmt_stack[-1].append(value_580)
                                                                    value_581 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_580)
                                                                    if value_581:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                    else:
                                                                        pass
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_582 = local_t2p_l1337_2c99b6794c_490.get()
                                                                _stmt_stack[-1].append(value_582)
                                                                value_583 = _Cell(value_582)
                                                                _stmt_stack[-1].append(value_583)
                                                                value_584 = local_t2p_l1338_7ba322e636_495
                                                                value_585 = value_584 + 1.0
                                                                value_586 = _Cell(value_585)
                                                                _stmt_stack[-1].append(value_586)
                                                                value_587 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_583, value_586)
                                                                local_t2p_l1338_7ba322e636_495 = value_587
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_499()
                                        except _Thrown as value_498:
                                            if value_498.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l1347_9a48aa4f2f_587 = _roots.bind(_Cell(value_498.value))
                                                    with _roots.heap.statement_context:
                                                        value_589 = None
                                                        try:
                                                            try:
                                                                def value_591():
                                                                    nonlocal local_t2p_l1338_7ba322e636_495
                                                                    with _roots.heap.statement_context:
                                                                        value_592 = local_t2p_l1337_2c99b6794c_490.get()
                                                                        _stmt_stack[-1].append(value_592)
                                                                        value_593 = _Cell(value_592)
                                                                        _stmt_stack[-1].append(value_593)
                                                                        value_594 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_593)
                                                                value_591()
                                                            except _Thrown as value_590:
                                                                if value_590.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l1348_742556e8e3_594 = _roots.bind(_Cell(value_590.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_590:
                                                            value_589 = value_590
                                                        if not isinstance(value_589, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_589):
                                                                    pass
                                                            except BaseException as value_590:
                                                                value_589 = value_590
                                                        if value_589 is not None:
                                                            raise value_589
                                                    with _roots.heap.statement_context:
                                                        value_596 = local_t2p_l1347_9a48aa4f2f_587.get()
                                                        _stmt_stack[-1].append(value_596)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_596, True)
                                            else:
                                                raise
                                    except BaseException as value_498:
                                        value_497 = value_498
                                    if not isinstance(value_497, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_497):
                                                def value_597():
                                                    nonlocal local_t2p_l1338_7ba322e636_495
                                                    with _roots.heap.statement_context:
                                                        value_598 = local_t2p_l1337_2c99b6794c_490.get()
                                                        _stmt_stack[-1].append(value_598)
                                                        value_599 = _Cell(value_598)
                                                        _stmt_stack[-1].append(value_599)
                                                        value_600 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_599)
                                                value_597()
                                        except BaseException as value_498:
                                            value_497 = value_498
                                    if value_497 is not None:
                                        raise value_497
                        with _roots.heap.statement_context:
                            value_601 = local_t2p_l1335_3202cb875a_422.get()
                            _stmt_stack[-1].append(value_601)
                            value_602 = _Cell(value_601)
                            _stmt_stack[-1].append(value_602)
                            value_603 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_602)
                            _stmt_stack[-1].append(value_603)
                            value_604 = _Cell(value_603)
                            _stmt_stack[-1].append(value_604)
                            value_605 = local_t2p_l1333_9295fcca58_414.get()
                            _stmt_stack[-1].append(value_605)
                            value_606 = _Cell(value_605)
                            _stmt_stack[-1].append(value_606)
                            value_607 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_606)
                            _stmt_stack[-1].append(value_607)
                            value_608 = _Cell(value_607)
                            _stmt_stack[-1].append(value_608)
                            value_609 = _Cell("Lt")
                            _stmt_stack[-1].append(value_609)
                            value_610 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_604, value_608, value_609)
                            value_611 = value_610
                            value_612 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_611,))
                            _stmt_stack[-1].append(value_612)
                            value_613 = _Cell(value_612)
                            _stmt_stack[-1].append(value_613)
                            value_614 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_613)
                            if value_614:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_615 = local_t2p_l1304_72c49bd72d_4.get()
                                            _stmt_stack[-1].append(value_615)
                                            value_616 = _Cell(value_615)
                                            _stmt_stack[-1].append(value_616)
                                            value_617 = _Cell("issues")
                                            _stmt_stack[-1].append(value_617)
                                            value_618 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_616, value_617)
                                            _stmt_stack[-1].append(value_618)
                                            local_t2p_l1349_ff749b0420_618 = value_618
                                            _roots.scopes[-1].append(local_t2p_l1349_ff749b0420_618)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_620 = local_t2p_l1349_ff749b0420_618
                                            value_621 = _Cell(value_620)
                                            _stmt_stack[-1].append(value_621)
                                            value_622 = "push"
                                            value_623 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_622,))
                                            _stmt_stack[-1].append(value_623)
                                            value_624 = _Cell(value_623)
                                            _stmt_stack[-1].append(value_624)
                                            value_625 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_621, value_624)
                                            _stmt_stack[-1].append(value_625)
                                            local_t2p_l1350_ddfdc68450_625 = value_625
                                            _roots.scopes[-1].append(local_t2p_l1350_ddfdc68450_625)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_627 = local_t2p_l1349_ff749b0420_618
                                            value_628 = _Cell(value_627)
                                            _stmt_stack[-1].append(value_628)
                                            value_629 = local_t2p_l1350_ddfdc68450_625
                                            value_630 = _Cell(value_629)
                                            _stmt_stack[-1].append(value_630)
                                            value_631 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_628, value_630)
                                            _stmt_stack[-1].append(value_631)
                                            local_t2p_l1351_23c3010850_631 = value_631
                                            _roots.scopes[-1].append(local_t2p_l1351_23c3010850_631)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_633 = local_t2p_l1351_23c3010850_631
                                        value_634 = _Cell(value_633)
                                        _stmt_stack[-1].append(value_634)
                                        value_635 = local_t2p_l1349_ff749b0420_618
                                        value_636 = _Cell(value_635)
                                        _stmt_stack[-1].append(value_636)
                                        value_637 = local_t2p_l1350_ddfdc68450_625
                                        value_638 = _Cell(value_637)
                                        _stmt_stack[-1].append(value_638)
                                        def value_639():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_640 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                            _stmt_stack[-1].append(value_640)
                                                            local_t2p_l1352_e7558644dc_640 = value_640
                                                            _roots.scopes[-1].append(local_t2p_l1352_e7558644dc_640)
                                                        with _roots.heap.statement_context:
                                                            value_642 = local_t2p_l1352_e7558644dc_640
                                                            value_643 = _Cell(value_642)
                                                            _stmt_stack[-1].append(value_643)
                                                            value_644 = _Cell("code")
                                                            _stmt_stack[-1].append(value_644)
                                                            value_645 = "custom"
                                                            value_646 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_645,))
                                                            _stmt_stack[-1].append(value_646)
                                                            value_647 = _Cell(value_646)
                                                            _stmt_stack[-1].append(value_647)
                                                            value_648 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_643, value_644, value_647)
                                                        with _roots.heap.statement_context:
                                                            value_649 = local_t2p_l1352_e7558644dc_640
                                                            value_650 = _Cell(value_649)
                                                            _stmt_stack[-1].append(value_650)
                                                            value_651 = _Cell("message")
                                                            _stmt_stack[-1].append(value_651)
                                                            value_652 = "Array must contain at least "
                                                            value_653 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_652,))
                                                            _stmt_stack[-1].append(value_653)
                                                            value_654 = _Cell(value_653)
                                                            _stmt_stack[-1].append(value_654)
                                                            value_655 = local_t2p_l1333_9295fcca58_414.get()
                                                            _stmt_stack[-1].append(value_655)
                                                            value_656 = _Cell(value_655)
                                                            _stmt_stack[-1].append(value_656)
                                                            value_657 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_656)
                                                            _stmt_stack[-1].append(value_657)
                                                            value_658 = _Cell(value_657)
                                                            _stmt_stack[-1].append(value_658)
                                                            value_659 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_658)
                                                            _stmt_stack[-1].append(value_659)
                                                            value_660 = _Cell(value_659)
                                                            _stmt_stack[-1].append(value_660)
                                                            value_661 = " matching "
                                                            value_662 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_661,))
                                                            _stmt_stack[-1].append(value_662)
                                                            value_663 = _Cell(value_662)
                                                            _stmt_stack[-1].append(value_663)
                                                            value_664 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_660, value_663)
                                                            _stmt_stack[-1].append(value_664)
                                                            value_665 = _Cell(value_664)
                                                            _stmt_stack[-1].append(value_665)
                                                            value_666 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_654, value_665)
                                                            _stmt_stack[-1].append(value_666)
                                                            value_667 = _Cell(value_666)
                                                            _stmt_stack[-1].append(value_667)
                                                            value_668 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:8789")
                                                            _stmt_stack[-1].append(value_668)
                                                            value_669 = _Cell("plural")
                                                            _stmt_stack[-1].append(value_669)
                                                            value_670 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_670)
                                                            value_671 = _Cell("function plural(n) {\n    return n === 1 ? \"element\" : \"elements\";\n}")
                                                            _stmt_stack[-1].append(value_671)
                                                            value_672 = _Cell(True)
                                                            _stmt_stack[-1].append(value_672)
                                                            value_673 = _Cell(True)
                                                            _stmt_stack[-1].append(value_673)
                                                            def value_674():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_1bf7917af486.fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_674()
                                                                return _Function(unit_1bf7917af486.fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3, invoke, clone, state._function_code(unit_1bf7917af486.fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3), (state, ))
                                                            value_675 = _roots.keep(value_674())
                                                            value_676 = _Cell(value_675)
                                                            _stmt_stack[-1].append(value_676)
                                                            value_677 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_668, value_669, value_670, value_671, value_672, value_673, value_676)
                                                            _stmt_stack[-1].append(value_677)
                                                            value_678 = _Cell(value_677)
                                                            _stmt_stack[-1].append(value_678)
                                                            value_679 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_679)
                                                            value_680 = _Cell(value_679)
                                                            _stmt_stack[-1].append(value_680)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_681 = local_t2p_l1333_9295fcca58_414.get()
                                                                    _stmt_stack[-1].append(value_681)
                                                                    value_682 = _Cell(value_681)
                                                                    _stmt_stack[-1].append(value_682)
                                                                    value_683 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_682)
                                                                    _stmt_stack[-1].append(value_683)
                                                                    value_684 = _Cell(value_683)
                                                                    _stmt_stack[-1].append(value_684)
                                                                    value_685 = _roots.keep(_Vector([value_684], 1))
                                                                    local_t2p_l1353_bd557e7b70_685 = _roots.bind(_Cell(value_685))
                                                                value_687 = _roots.keep(local_t2p_l1353_bd557e7b70_685)
                                                                value_688 = value_687
                                                            value_689 = _Cell(value_688)
                                                            _stmt_stack[-1].append(value_689)
                                                            value_690 = _Cell("plural")
                                                            _stmt_stack[-1].append(value_690)
                                                            value_691 = _Cell(True)
                                                            _stmt_stack[-1].append(value_691)
                                                            value_692 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_678, value_680, value_689, value_690, value_691)
                                                            _stmt_stack[-1].append(value_692)
                                                            value_693 = _Cell(value_692)
                                                            _stmt_stack[-1].append(value_693)
                                                            value_694 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_693)
                                                            _stmt_stack[-1].append(value_694)
                                                            value_695 = _Cell(value_694)
                                                            _stmt_stack[-1].append(value_695)
                                                            value_696 = "; found "
                                                            value_697 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_696,))
                                                            _stmt_stack[-1].append(value_697)
                                                            value_698 = _Cell(value_697)
                                                            _stmt_stack[-1].append(value_698)
                                                            value_699 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_695, value_698)
                                                            _stmt_stack[-1].append(value_699)
                                                            value_700 = _Cell(value_699)
                                                            _stmt_stack[-1].append(value_700)
                                                            value_701 = local_t2p_l1335_3202cb875a_422.get()
                                                            _stmt_stack[-1].append(value_701)
                                                            value_702 = _Cell(value_701)
                                                            _stmt_stack[-1].append(value_702)
                                                            value_703 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_702)
                                                            _stmt_stack[-1].append(value_703)
                                                            value_704 = _Cell(value_703)
                                                            _stmt_stack[-1].append(value_704)
                                                            value_705 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_704)
                                                            _stmt_stack[-1].append(value_705)
                                                            value_706 = _Cell(value_705)
                                                            _stmt_stack[-1].append(value_706)
                                                            value_707 = ""
                                                            value_708 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_707,))
                                                            _stmt_stack[-1].append(value_708)
                                                            value_709 = _Cell(value_708)
                                                            _stmt_stack[-1].append(value_709)
                                                            value_710 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_706, value_709)
                                                            _stmt_stack[-1].append(value_710)
                                                            value_711 = _Cell(value_710)
                                                            _stmt_stack[-1].append(value_711)
                                                            value_712 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_700, value_711)
                                                            _stmt_stack[-1].append(value_712)
                                                            value_713 = _Cell(value_712)
                                                            _stmt_stack[-1].append(value_713)
                                                            value_714 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_667, value_713)
                                                            _stmt_stack[-1].append(value_714)
                                                            value_715 = _Cell(value_714)
                                                            _stmt_stack[-1].append(value_715)
                                                            value_716 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_650, value_651, value_715)
                                                        with _roots.heap.statement_context:
                                                            value_717 = local_t2p_l1352_e7558644dc_640
                                                            value_718 = _Cell(value_717)
                                                            _stmt_stack[-1].append(value_718)
                                                            value_719 = _Cell("input")
                                                            _stmt_stack[-1].append(value_719)
                                                            value_720 = local_t2p_l1305_e2e8581b30_8.get()
                                                            _stmt_stack[-1].append(value_720)
                                                            value_721 = _Cell(value_720)
                                                            _stmt_stack[-1].append(value_721)
                                                            value_722 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_721)
                                                            _stmt_stack[-1].append(value_722)
                                                            value_723 = _Cell(value_722)
                                                            _stmt_stack[-1].append(value_723)
                                                            value_724 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_718, value_719, value_723)
                                                        with _roots.heap.statement_context:
                                                            value_725 = local_t2p_l1352_e7558644dc_640
                                                            value_726 = _Cell(value_725)
                                                            _stmt_stack[-1].append(value_726)
                                                            value_727 = _Cell("continue")
                                                            _stmt_stack[-1].append(value_727)
                                                            value_728 = True
                                                            value_729 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_728,))
                                                            _stmt_stack[-1].append(value_729)
                                                            value_730 = _Cell(value_729)
                                                            _stmt_stack[-1].append(value_730)
                                                            value_731 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_726, value_727, value_730)
                                                        value_732 = local_t2p_l1352_e7558644dc_640
                                                        value_733 = value_732
                                                    value_734 = _Cell(value_733)
                                                    _stmt_stack[-1].append(value_734)
                                                    value_735 = _roots.keep(_Vector([value_734], 1))
                                                    local_t2p_l1354_a2d2b0bb8e_735 = _roots.bind(_Cell(value_735))
                                                value_737 = _roots.keep(local_t2p_l1354_a2d2b0bb8e_735)
                                                value_738 = value_737
                                            return value_738
                                        value_739 = _roots.keep(value_639())
                                        value_740 = _Cell(value_739)
                                        _stmt_stack[-1].append(value_740)
                                        value_741 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_634, value_636, value_638, value_740)
                                        _stmt_stack[-1].append(value_741)
                                        value_742 = value_741
                            else:
                                pass
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_743 = local_t2p_l1300_e1827f414e_0.get()
                                    _stmt_stack[-1].append(value_743)
                                    value_744 = _Cell(value_743)
                                    _stmt_stack[-1].append(value_744)
                                    value_745 = _Cell("maxContains")
                                    _stmt_stack[-1].append(value_745)
                                    value_746 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_744, value_745)
                                    _stmt_stack[-1].append(value_746)
                                    value_747 = _Cell(value_746)
                                    _stmt_stack[-1].append(value_747)
                                    value_748 = _Cell("undefined")
                                    _stmt_stack[-1].append(value_748)
                                    value_749 = _Cell(True)
                                    _stmt_stack[-1].append(value_749)
                                    value_750 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_748, value_749)
                                    _stmt_stack[-1].append(value_750)
                                    value_751 = _Cell(value_750)
                                    _stmt_stack[-1].append(value_751)
                                    value_752 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_747, value_751)
                                    value_753 = not (value_752)
                                    value_754 = value_753
                                    value_755 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_754,))
                                    _stmt_stack[-1].append(value_755)
                                    local_t2p_l1355_cc238665f7_755 = value_755
                                    _roots.scopes[-1].append(local_t2p_l1355_cc238665f7_755)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_757 = local_t2p_l1355_cc238665f7_755
                                value_758 = _Cell(value_757)
                                _stmt_stack[-1].append(value_758)
                                value_759 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_758)
                                if value_759:
                                    value_761 = local_t2p_l1335_3202cb875a_422.get()
                                    _stmt_stack[-1].append(value_761)
                                    value_762 = _Cell(value_761)
                                    _stmt_stack[-1].append(value_762)
                                    value_763 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_762)
                                    _stmt_stack[-1].append(value_763)
                                    value_764 = _Cell(value_763)
                                    _stmt_stack[-1].append(value_764)
                                    value_765 = local_t2p_l1300_e1827f414e_0.get()
                                    _stmt_stack[-1].append(value_765)
                                    value_766 = _Cell(value_765)
                                    _stmt_stack[-1].append(value_766)
                                    value_767 = _Cell("maxContains")
                                    _stmt_stack[-1].append(value_767)
                                    value_768 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_766, value_767)
                                    _stmt_stack[-1].append(value_768)
                                    value_769 = _Cell(value_768)
                                    _stmt_stack[-1].append(value_769)
                                    value_770 = _Cell("Gt")
                                    _stmt_stack[-1].append(value_770)
                                    value_771 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_764, value_769, value_770)
                                    value_772 = value_771
                                    value_773 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_772,))
                                    _stmt_stack[-1].append(value_773)
                                    value_760 = value_773
                                else:
                                    value_774 = local_t2p_l1355_cc238665f7_755
                                    value_760 = value_774
                                value_775 = _roots.keep(value_760)
                            value_776 = _Cell(value_775)
                            _stmt_stack[-1].append(value_776)
                            value_777 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_776)
                            if value_777:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_778 = local_t2p_l1304_72c49bd72d_4.get()
                                            _stmt_stack[-1].append(value_778)
                                            value_779 = _Cell(value_778)
                                            _stmt_stack[-1].append(value_779)
                                            value_780 = _Cell("issues")
                                            _stmt_stack[-1].append(value_780)
                                            value_781 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_779, value_780)
                                            _stmt_stack[-1].append(value_781)
                                            local_t2p_l1356_f950d85c5f_781 = value_781
                                            _roots.scopes[-1].append(local_t2p_l1356_f950d85c5f_781)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_783 = local_t2p_l1356_f950d85c5f_781
                                            value_784 = _Cell(value_783)
                                            _stmt_stack[-1].append(value_784)
                                            value_785 = "push"
                                            value_786 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_785,))
                                            _stmt_stack[-1].append(value_786)
                                            value_787 = _Cell(value_786)
                                            _stmt_stack[-1].append(value_787)
                                            value_788 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_784, value_787)
                                            _stmt_stack[-1].append(value_788)
                                            local_t2p_l1357_64ca0be185_788 = value_788
                                            _roots.scopes[-1].append(local_t2p_l1357_64ca0be185_788)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_790 = local_t2p_l1356_f950d85c5f_781
                                            value_791 = _Cell(value_790)
                                            _stmt_stack[-1].append(value_791)
                                            value_792 = local_t2p_l1357_64ca0be185_788
                                            value_793 = _Cell(value_792)
                                            _stmt_stack[-1].append(value_793)
                                            value_794 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_791, value_793)
                                            _stmt_stack[-1].append(value_794)
                                            local_t2p_l1358_38189c236d_794 = value_794
                                            _roots.scopes[-1].append(local_t2p_l1358_38189c236d_794)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_796 = local_t2p_l1358_38189c236d_794
                                        value_797 = _Cell(value_796)
                                        _stmt_stack[-1].append(value_797)
                                        value_798 = local_t2p_l1356_f950d85c5f_781
                                        value_799 = _Cell(value_798)
                                        _stmt_stack[-1].append(value_799)
                                        value_800 = local_t2p_l1357_64ca0be185_788
                                        value_801 = _Cell(value_800)
                                        _stmt_stack[-1].append(value_801)
                                        def value_802():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_803 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                            _stmt_stack[-1].append(value_803)
                                                            local_t2p_l1359_dba9e304f4_803 = value_803
                                                            _roots.scopes[-1].append(local_t2p_l1359_dba9e304f4_803)
                                                        with _roots.heap.statement_context:
                                                            value_805 = local_t2p_l1359_dba9e304f4_803
                                                            value_806 = _Cell(value_805)
                                                            _stmt_stack[-1].append(value_806)
                                                            value_807 = _Cell("code")
                                                            _stmt_stack[-1].append(value_807)
                                                            value_808 = "custom"
                                                            value_809 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_808,))
                                                            _stmt_stack[-1].append(value_809)
                                                            value_810 = _Cell(value_809)
                                                            _stmt_stack[-1].append(value_810)
                                                            value_811 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_806, value_807, value_810)
                                                        with _roots.heap.statement_context:
                                                            value_812 = local_t2p_l1359_dba9e304f4_803
                                                            value_813 = _Cell(value_812)
                                                            _stmt_stack[-1].append(value_813)
                                                            value_814 = _Cell("message")
                                                            _stmt_stack[-1].append(value_814)
                                                            value_815 = "Array must contain at most "
                                                            value_816 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_815,))
                                                            _stmt_stack[-1].append(value_816)
                                                            value_817 = _Cell(value_816)
                                                            _stmt_stack[-1].append(value_817)
                                                            value_818 = local_t2p_l1300_e1827f414e_0.get()
                                                            _stmt_stack[-1].append(value_818)
                                                            value_819 = _Cell(value_818)
                                                            _stmt_stack[-1].append(value_819)
                                                            value_820 = _Cell("maxContains")
                                                            _stmt_stack[-1].append(value_820)
                                                            value_821 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_819, value_820)
                                                            _stmt_stack[-1].append(value_821)
                                                            value_822 = _Cell(value_821)
                                                            _stmt_stack[-1].append(value_822)
                                                            value_823 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_822)
                                                            _stmt_stack[-1].append(value_823)
                                                            value_824 = _Cell(value_823)
                                                            _stmt_stack[-1].append(value_824)
                                                            value_825 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_817, value_824)
                                                            _stmt_stack[-1].append(value_825)
                                                            value_826 = _Cell(value_825)
                                                            _stmt_stack[-1].append(value_826)
                                                            value_827 = " matching "
                                                            value_828 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_827,))
                                                            _stmt_stack[-1].append(value_828)
                                                            value_829 = _Cell(value_828)
                                                            _stmt_stack[-1].append(value_829)
                                                            value_830 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:8789")
                                                            _stmt_stack[-1].append(value_830)
                                                            value_831 = _Cell("plural")
                                                            _stmt_stack[-1].append(value_831)
                                                            value_832 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_832)
                                                            value_833 = _Cell("function plural(n) {\n    return n === 1 ? \"element\" : \"elements\";\n}")
                                                            _stmt_stack[-1].append(value_833)
                                                            value_834 = _Cell(True)
                                                            _stmt_stack[-1].append(value_834)
                                                            value_835 = _Cell(True)
                                                            _stmt_stack[-1].append(value_835)
                                                            def value_836():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_1bf7917af486.fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_836()
                                                                return _Function(unit_1bf7917af486.fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3, invoke, clone, state._function_code(unit_1bf7917af486.fn____npm_cache_packages_e149b34141797f1bdf_f52c7524e3), (state, ))
                                                            value_837 = _roots.keep(value_836())
                                                            value_838 = _Cell(value_837)
                                                            _stmt_stack[-1].append(value_838)
                                                            value_839 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_830, value_831, value_832, value_833, value_834, value_835, value_838)
                                                            _stmt_stack[-1].append(value_839)
                                                            value_840 = _Cell(value_839)
                                                            _stmt_stack[-1].append(value_840)
                                                            value_841 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_841)
                                                            value_842 = _Cell(value_841)
                                                            _stmt_stack[-1].append(value_842)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_843 = local_t2p_l1300_e1827f414e_0.get()
                                                                    _stmt_stack[-1].append(value_843)
                                                                    value_844 = _Cell(value_843)
                                                                    _stmt_stack[-1].append(value_844)
                                                                    value_845 = _Cell("maxContains")
                                                                    _stmt_stack[-1].append(value_845)
                                                                    value_846 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_844, value_845)
                                                                    _stmt_stack[-1].append(value_846)
                                                                    value_847 = _Cell(value_846)
                                                                    _stmt_stack[-1].append(value_847)
                                                                    value_848 = _roots.keep(_Vector([value_847], 1))
                                                                    local_t2p_l1360_d60e91241d_848 = _roots.bind(_Cell(value_848))
                                                                value_850 = _roots.keep(local_t2p_l1360_d60e91241d_848)
                                                                value_851 = value_850
                                                            value_852 = _Cell(value_851)
                                                            _stmt_stack[-1].append(value_852)
                                                            value_853 = _Cell("plural")
                                                            _stmt_stack[-1].append(value_853)
                                                            value_854 = _Cell(True)
                                                            _stmt_stack[-1].append(value_854)
                                                            value_855 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_840, value_842, value_852, value_853, value_854)
                                                            _stmt_stack[-1].append(value_855)
                                                            value_856 = _Cell(value_855)
                                                            _stmt_stack[-1].append(value_856)
                                                            value_857 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_856)
                                                            _stmt_stack[-1].append(value_857)
                                                            value_858 = _Cell(value_857)
                                                            _stmt_stack[-1].append(value_858)
                                                            value_859 = ""
                                                            value_860 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_859,))
                                                            _stmt_stack[-1].append(value_860)
                                                            value_861 = _Cell(value_860)
                                                            _stmt_stack[-1].append(value_861)
                                                            value_862 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_858, value_861)
                                                            _stmt_stack[-1].append(value_862)
                                                            value_863 = _Cell(value_862)
                                                            _stmt_stack[-1].append(value_863)
                                                            value_864 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_829, value_863)
                                                            _stmt_stack[-1].append(value_864)
                                                            value_865 = _Cell(value_864)
                                                            _stmt_stack[-1].append(value_865)
                                                            value_866 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_826, value_865)
                                                            _stmt_stack[-1].append(value_866)
                                                            value_867 = _Cell(value_866)
                                                            _stmt_stack[-1].append(value_867)
                                                            value_868 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_813, value_814, value_867)
                                                        with _roots.heap.statement_context:
                                                            value_869 = local_t2p_l1359_dba9e304f4_803
                                                            value_870 = _Cell(value_869)
                                                            _stmt_stack[-1].append(value_870)
                                                            value_871 = _Cell("input")
                                                            _stmt_stack[-1].append(value_871)
                                                            value_872 = local_t2p_l1305_e2e8581b30_8.get()
                                                            _stmt_stack[-1].append(value_872)
                                                            value_873 = _Cell(value_872)
                                                            _stmt_stack[-1].append(value_873)
                                                            value_874 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_873)
                                                            _stmt_stack[-1].append(value_874)
                                                            value_875 = _Cell(value_874)
                                                            _stmt_stack[-1].append(value_875)
                                                            value_876 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_870, value_871, value_875)
                                                        with _roots.heap.statement_context:
                                                            value_877 = local_t2p_l1359_dba9e304f4_803
                                                            value_878 = _Cell(value_877)
                                                            _stmt_stack[-1].append(value_878)
                                                            value_879 = _Cell("continue")
                                                            _stmt_stack[-1].append(value_879)
                                                            value_880 = True
                                                            value_881 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_880,))
                                                            _stmt_stack[-1].append(value_881)
                                                            value_882 = _Cell(value_881)
                                                            _stmt_stack[-1].append(value_882)
                                                            value_883 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_878, value_879, value_882)
                                                        value_884 = local_t2p_l1359_dba9e304f4_803
                                                        value_885 = value_884
                                                    value_886 = _Cell(value_885)
                                                    _stmt_stack[-1].append(value_886)
                                                    value_887 = _roots.keep(_Vector([value_886], 1))
                                                    local_t2p_l1361_81e2d0bbaa_887 = _roots.bind(_Cell(value_887))
                                                value_889 = _roots.keep(local_t2p_l1361_81e2d0bbaa_887)
                                                value_890 = value_889
                                            return value_890
                                        value_891 = _roots.keep(value_802())
                                        value_892 = _Cell(value_891)
                                        _stmt_stack[-1].append(value_892)
                                        value_893 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_797, value_799, value_801, value_892)
                                        _stmt_stack[-1].append(value_893)
                                        value_894 = value_893
                            else:
                                pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_895 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_895)
                raise _Return(value_895)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee = False
def fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee(state, local_t2p_l1367_ce48224e42_0, local_t2p_l1368_9f37d3b063_1, local_t2p_l1369_e6ab000651_2, local_t2p_l1370_e51ccdc48c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee, unit_c5fed1039dd5, unit_c6e5a6d30bd6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_c as unit_c6e5a6d30bd6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee = True
    with state._heap.frame(state, (local_t2p_l1367_ce48224e42_0, local_t2p_l1368_9f37d3b063_1, local_t2p_l1369_e6ab000651_2, local_t2p_l1370_e51ccdc48c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1368_9f37d3b063_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1370_e51ccdc48c_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1367_ce48224e42_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1370_e51ccdc48c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1370_e51ccdc48c_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c6e5a6d30bd6.fn____npm_cache_packages_e149b34141797f1bdf_bf24811ae5(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fa3620bc4c = False
def fn____npm_cache_packages_e149b34141797f1bdf_fa3620bc4c(state, local_t2p_l1564_e5776ec7dd_0, local_t2p_l1565_1c867710b4_1, local_t2p_l1566_95039040d1_2, local_t2p_l1567_78e24b75a8_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fa3620bc4c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa3620bc4c, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa3620bc4c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa3620bc4c = True
    with state._heap.frame(state, (local_t2p_l1564_e5776ec7dd_0, local_t2p_l1565_1c867710b4_1, local_t2p_l1566_95039040d1_2, local_t2p_l1567_78e24b75a8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1565_1c867710b4_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1567_78e24b75a8_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1564_e5776ec7dd_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1567_78e24b75a8_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1567_78e24b75a8_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn____npm_cache_packages_e149b34141797f1bdf_9cc30317e4(state, value_6, value_8, value_10, value_15, value_20)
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
