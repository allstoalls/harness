# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_8d9337f5fe = False
def fn____npm_cache_packages_e149b34141797f1bdf_8d9337f5fe(state, local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2, local_t2p_l68_7c1e8a52bd_3, local_t2p_l69_b7c6e616fa_4, local_t2p_l70_df915044d4_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8d9337f5fe"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d9337f5fe, unit_0fd696333616, unit_232313f05355, unit_3608efc98909, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_4e5bc0a3c5c9, unit_5f1acd6a945c, unit_717b5e283005, unit_73e301235121, unit_78b5434cbb1f, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_d7b99a5941fd, unit_de618a50001c, unit_eb829ee37b31, unit_f0724bffc3ee, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d9337f5fe:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_e as unit_3608efc98909
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_2 as unit_4e5bc0a3c5c9
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_9 as unit_717b5e283005
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_7 as unit_78b5434cbb1f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_d as unit_d7b99a5941fd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_a as unit_f0724bffc3ee
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d9337f5fe = True
    with state._heap.frame(state, (local_t2p_l65_f9c133897b_0, local_t2p_l66_5e235f308e_1, local_t2p_l67_c324e1f797_2, local_t2p_l68_7c1e8a52bd_3, local_t2p_l69_b7c6e616fa_4, local_t2p_l70_df915044d4_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("types")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l71_410ee583b3_9 = value_9
                _roots.scopes[-1].append(local_t2p_l71_410ee583b3_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("numericType")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l72_8a8b358134_13 = value_13
                _roots.scopes[-1].append(local_t2p_l72_8a8b358134_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("values")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l73_0c46b7f83c_17 = value_17
                _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = _Cell("minimum")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l74_dfd2936577_21 = value_21
                _roots.scopes[-1].append(local_t2p_l74_dfd2936577_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = _Cell("maximum")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l75_8904cfc5f1_25 = value_25
                _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = _Cell("exclusiveMinimum")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(False)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l76_7abea40ec6_29 = value_29
                _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = _Cell("exclusiveMaximum")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(False)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                local_t2p_l77_93acd82ba8_33 = value_33
                _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = _Cell("multipleOf")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(False)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l78_74f2c69a00_37 = value_37
                _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = _Cell("format")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(False)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                local_t2p_l79_e582939d8a_41 = value_41
                _roots.scopes[-1].append(local_t2p_l79_e582939d8a_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = _Cell("id")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(False)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_43, value_44)
                _stmt_stack[-1].append(value_45)
                local_t2p_l80_57d75c6e32_45 = value_45
                _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = _Cell("rest")
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(False)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                local_t2p_l81_ac80d6242e_49 = _roots.bind(_Cell(value_49))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l69_b7c6e616fa_4.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("$ref")
                _stmt_stack[-1].append(value_53)
                value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_55)
                if value_56:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_57 = _Cell("def")
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(False)
                            _stmt_stack[-1].append(value_58)
                            value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_57, value_58)
                            _stmt_stack[-1].append(value_59)
                            local_t2p_l82_620cd159b2_59 = value_59
                            _roots.scopes[-1].append(local_t2p_l82_620cd159b2_59)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_61 = _Cell("inlined")
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(False)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_61, value_62)
                            _stmt_stack[-1].append(value_63)
                            local_t2p_l83_8862fa430a_63 = value_63
                            _roots.scopes[-1].append(local_t2p_l83_8862fa430a_63)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_65 = local_t2p_l70_df915044d4_5.get()
                                    local_t2p_l84_b80febd6a6_65 = value_65
                                    _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_65)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_67 = local_t2p_l84_b80febd6a6_65
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = "has"
                                    value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_68, value_71)
                                    _stmt_stack[-1].append(value_72)
                                    local_t2p_l85_d19e62c43f_72 = value_72
                                    _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_72)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_74 = local_t2p_l84_b80febd6a6_65
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = local_t2p_l85_d19e62c43f_72
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_75, value_77)
                                    _stmt_stack[-1].append(value_78)
                                    local_t2p_l86_e42fdd540d_78 = value_78
                                    _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_78)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_80 = local_t2p_l86_e42fdd540d_78
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = local_t2p_l84_b80febd6a6_65
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = local_t2p_l85_d19e62c43f_72
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                with _roots.heap.scope_context:
                                    try:
                                        value_86 = local_t2p_l69_b7c6e616fa_4.get()
                                        value_87 = _Cell(value_86)
                                        value_88 = _Vector([value_87], 1)
                                        local_t2p_l87_b8501ed3b0_88 = _roots.bind(_Cell(value_88))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_90 = _roots.keep(local_t2p_l87_b8501ed3b0_88)
                                    value_91 = value_90
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_81, value_83, value_85, value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = value_93
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_95)
                            if value_96:
                                _stmt_stack.append([])
                                try:
                                    value_97 = local_t2p_l69_b7c6e616fa_4.get()
                                    _stmt_stack[-1].append(value_97)
                                    raise _Return(value_97)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_98 = local_t2p_l70_df915044d4_5.get()
                                    local_t2p_l88_53a4f681e3_98 = value_98
                                    _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_98)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_100 = local_t2p_l88_53a4f681e3_98
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = "add"
                                    value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_101, value_104)
                                    _stmt_stack[-1].append(value_105)
                                    local_t2p_l89_8ab40717a2_105 = value_105
                                    _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_105)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_107 = local_t2p_l88_53a4f681e3_98
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = local_t2p_l89_8ab40717a2_105
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_108, value_110)
                                    _stmt_stack[-1].append(value_111)
                                    local_t2p_l90_7eadb0def4_111 = value_111
                                    _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_111)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_113 = local_t2p_l90_7eadb0def4_111
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = local_t2p_l88_53a4f681e3_98
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = local_t2p_l89_8ab40717a2_105
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                with _roots.heap.scope_context:
                                    try:
                                        value_119 = local_t2p_l69_b7c6e616fa_4.get()
                                        value_120 = _Cell(value_119)
                                        value_121 = _Vector([value_120], 1)
                                        local_t2p_l91_73f9084c56_121 = _roots.bind(_Cell(value_121))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_123 = _roots.keep(local_t2p_l91_73f9084c56_121)
                                    value_124 = value_123
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_114, value_116, value_118, value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = value_126
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_128 = local_t2p_l82_620cd159b2_59
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_130 = local_t2p_l68_7c1e8a52bd_3.get()
                                            local_t2p_l92_887e886a3b_130 = value_130
                                            _roots.scopes[-1].append(local_t2p_l92_887e886a3b_130)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_132 = local_t2p_l92_887e886a3b_130
                                            value_133 = _Cell(value_132)
                                            _stmt_stack[-1].append(value_133)
                                            value_134 = "get"
                                            value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = _Cell(value_135)
                                            _stmt_stack[-1].append(value_136)
                                            value_137 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_133, value_136)
                                            _stmt_stack[-1].append(value_137)
                                            local_t2p_l93_bae8f70828_137 = value_137
                                            _roots.scopes[-1].append(local_t2p_l93_bae8f70828_137)
                                        with _roots.heap.statement_context:
                                            value_139 = local_t2p_l92_887e886a3b_130
                                            value_140 = _Cell(value_139)
                                            _stmt_stack[-1].append(value_140)
                                            value_141 = local_t2p_l93_bae8f70828_137
                                            value_142 = _Cell(value_141)
                                            _stmt_stack[-1].append(value_142)
                                            value_143 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_140, value_142)
                                            _stmt_stack[-1].append(value_143)
                                            local_t2p_l94_457d2acd90_143 = value_143
                                            _roots.scopes[-1].append(local_t2p_l94_457d2acd90_143)
                                        value_145 = local_t2p_l94_457d2acd90_143
                                        value_146 = _Cell(value_145)
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = local_t2p_l92_887e886a3b_130
                                        value_148 = _Cell(value_147)
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = local_t2p_l93_bae8f70828_137
                                        value_150 = _Cell(value_149)
                                        _stmt_stack[-1].append(value_150)
                                        def value_151():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_152 = local_t2p_l69_b7c6e616fa_4.get()
                                                    value_153 = _Cell(value_152)
                                                    value_154 = _Vector([value_153], 1)
                                                    local_t2p_l95_83189293b8_154 = _roots.bind(_Cell(value_154))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_156 = _roots.keep(local_t2p_l95_83189293b8_154)
                                                value_157 = value_156
                                            return value_157
                                        value_158 = _roots.keep(value_151())
                                        value_159 = _Cell(value_158)
                                        _stmt_stack[-1].append(value_159)
                                        value_160 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_146, value_148, value_150, value_159)
                                        _stmt_stack[-1].append(value_160)
                                        value_161 = value_160
                                    local_t2p_l96_15cb31a92e_161 = value_161
                                    _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_161)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_163 = local_t2p_l96_15cb31a92e_161
                                value_164 = value_163.tag
                                value_165 = value_164 == 0
                                value_166 = value_165
                                if not value_165:
                                    value_167 = local_t2p_l96_15cb31a92e_161
                                    value_168 = value_167.tag
                                    value_169 = value_168 == 1
                                    value_166 = value_169
                                if value_166:
                                    value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_171)
                                    value_170 = value_171
                                else:
                                    value_172 = local_t2p_l96_15cb31a92e_161
                                    value_173 = _Cell(value_172)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = _Cell("def")
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_173, value_174)
                                    _stmt_stack[-1].append(value_175)
                                    value_170 = value_175
                                value_176 = _roots.keep(value_170)
                            value_177 = _Cell(value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_129, value_177)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_179 = local_t2p_l82_620cd159b2_59
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_182)
                            value_184 = not (value_183)
                            value_185 = value_184
                            value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_185,))
                            _stmt_stack[-1].append(value_186)
                            value_187 = _Cell(value_186)
                            _stmt_stack[-1].append(value_187)
                            value_188 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_187)
                            if value_188:
                                _stmt_stack.append([])
                                try:
                                    value_189 = local_t2p_l69_b7c6e616fa_4.get()
                                    _stmt_stack[-1].append(value_189)
                                    raise _Return(value_189)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_190 = local_t2p_l83_8862fa430a_63
                            value_191 = _Cell(value_190)
                            _stmt_stack[-1].append(value_191)
                            value_192 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:21968")
                            _stmt_stack[-1].append(value_192)
                            value_193 = _Cell("stringifyKeyNames")
                            _stmt_stack[-1].append(value_193)
                            value_194 = _Cell(3.0)
                            _stmt_stack[-1].append(value_194)
                            value_195 = _Cell("function stringifyKeyNames(bySchema, json, visited) {\n    // an extracted key that rewrites cannot go on sharing its definition — the string form a key position needs is not the number form every other reference wants — so it inlines. One that does not rewrite keeps the `$ref`.\n    if (json.$ref) {\n        // a recursive key holds its own reference inside its definition, so a node already on the path is left alone rather than resolved again\n        if (visited.has(json))\n            return json;\n        visited.add(json);\n        const def = bySchema.get(json)?.def;\n        if (!def)\n            return json;\n        const inlined = stringifyKeyNames(bySchema, def, visited);\n        return inlined === def ? json : inlined;\n    }\n    for (const keyword of [\"anyOf\", \"oneOf\"]) {\n        const branches = json[keyword];\n        if (!Array.isArray(branches))\n            continue;\n        const mapped = branches.map((branch) => stringifyKeyNames(bySchema, branch, visited));\n        // rebuilding regardless would detach a key that had nothing to re-express, dropping its `$ref` and leaking the internal `id`\n        if (mapped.some((branch, i) => branch !== branches[i]))\n            json = { ...json, [keyword]: mapped };\n    }\n    // a member that already admits a string leaves the key unconstrained, so the node's own type re-expresses only when every member is numeric\n    const types = Array.isArray(json.type) ? json.type : [json.type];\n    const numericType = !types.includes(\"string\") && types.some((t) => t === \"number\" || t === \"integer\");\n    // a heterogeneous key carries no type at all, so its numeric members are caught here instead\n    const values = json.enum ?? (json.const !== undefined ? [json.const] : undefined);\n    if (!numericType && !values?.some((v) => typeof v === \"number\"))\n        return json;\n    const { minimum, maximum, exclusiveMinimum, exclusiveMaximum, multipleOf, format, id, ...rest } = json;\n    if (rest.enum)\n        rest.enum = rest.enum.map((v) => (typeof v === \"number\" ? String(v) : v));\n    else if (typeof rest.const === \"number\")\n        rest.const = String(rest.const);\n    // a heterogeneous key keeps its absent type: the stringified members already say what a key may be\n    if (!numericType)\n        return rest;\n    rest.type = \"string\";\n    if (!values)\n        rest.pattern = (types.includes(\"number\") ? regexes.number : regexes.integer).source;\n    return rest;\n}")
                            _stmt_stack[-1].append(value_195)
                            value_196 = _Cell(True)
                            _stmt_stack[-1].append(value_196)
                            value_197 = _Cell(True)
                            _stmt_stack[-1].append(value_197)
                            def value_198():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_198()
                                return _Function(unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34, invoke, clone, state._function_code(unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34), (state, ))
                            value_199 = _roots.keep(value_198())
                            value_200 = _Cell(value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_192, value_193, value_194, value_195, value_196, value_197, value_200)
                            _stmt_stack[-1].append(value_201)
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_203)
                            value_204 = _Cell(value_203)
                            _stmt_stack[-1].append(value_204)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_205 = local_t2p_l68_7c1e8a52bd_3.get()
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = _Cell(value_205)
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = local_t2p_l82_620cd159b2_59
                                    value_208 = _Cell(value_207)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_208)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = _Cell(value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = local_t2p_l70_df915044d4_5.get()
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _Cell(value_211)
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = _roots.keep(_Vector([value_206, value_210, value_212], 3))
                                    local_t2p_l97_710aa6b62f_213 = _roots.bind(_Cell(value_213))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_215 = _roots.keep(local_t2p_l97_710aa6b62f_213)
                                value_216 = value_215
                            value_217 = _Cell(value_216)
                            _stmt_stack[-1].append(value_217)
                            value_218 = _Cell("stringifyKeyNames")
                            _stmt_stack[-1].append(value_218)
                            value_219 = _Cell(True)
                            _stmt_stack[-1].append(value_219)
                            value_220 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_202, value_204, value_217, value_218, value_219)
                            _stmt_stack[-1].append(value_220)
                            value_221 = _Cell(value_220)
                            _stmt_stack[-1].append(value_221)
                            value_222 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_191, value_221)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_223 = local_t2p_l83_8862fa430a_63
                            value_224 = _Cell(value_223)
                            _stmt_stack[-1].append(value_224)
                            value_225 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_224)
                            _stmt_stack[-1].append(value_225)
                            value_226 = _Cell(value_225)
                            _stmt_stack[-1].append(value_226)
                            value_227 = local_t2p_l82_620cd159b2_59
                            value_228 = _Cell(value_227)
                            _stmt_stack[-1].append(value_228)
                            value_229 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_228)
                            _stmt_stack[-1].append(value_229)
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_226, value_230)
                            value_232 = value_231
                            value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_232,))
                            _stmt_stack[-1].append(value_233)
                            value_234 = _Cell(value_233)
                            _stmt_stack[-1].append(value_234)
                            value_235 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_234)
                            if value_235:
                                value_237 = local_t2p_l69_b7c6e616fa_4.get()
                                _stmt_stack[-1].append(value_237)
                                value_236 = value_237
                            else:
                                value_238 = local_t2p_l83_8862fa430a_63
                                value_239 = _Cell(value_238)
                                _stmt_stack[-1].append(value_239)
                                value_240 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_239)
                                _stmt_stack[-1].append(value_240)
                                value_236 = value_240
                            raise _Return(value_236)
                        except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_241 = "anyOf"
                                value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_241,))
                                value_243 = _Cell(value_242)
                                value_244 = "oneOf"
                                value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_244,))
                                value_246 = _Cell(value_245)
                                value_247 = _Vector([value_243, value_246], 2)
                                local_t2p_l98_fb80d8a83a_247 = _roots.bind(_Cell(value_247))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_249 = _roots.keep(local_t2p_l98_fb80d8a83a_247)
                            value_250 = value_249
                        value_251 = _Cell(value_250)
                        _stmt_stack[-1].append(value_251)
                        value_252 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = _Cell(value_252)
                        _stmt_stack[-1].append(value_253)
                        value_254 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_253)
                        _stmt_stack[-1].append(value_254)
                        local_t2p_l99_92f082e013_254 = _roots.bind(_Cell(value_254))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_256 = local_t2p_l99_92f082e013_254.get()
                        _stmt_stack[-1].append(value_256)
                        value_257 = _Cell(value_256)
                        _stmt_stack[-1].append(value_257)
                        value_258 = _Cell(0.0)
                        _stmt_stack[-1].append(value_258)
                        value_259 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_257, value_258)
                        local_t2p_l100_b145b592de_259 = value_259
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_261 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_263 = local_t2p_l100_b145b592de_259
                                            value_264 = value_263 >= 0.0
                                            value_265 = value_264
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_265:
                                            break
                                        try:
                                            def value_266():
                                                nonlocal local_t2p_l100_b145b592de_259
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_267 = local_t2p_l99_92f082e013_254.get()
                                                        _stmt_stack[-1].append(value_267)
                                                        value_268 = _Cell(value_267)
                                                        _stmt_stack[-1].append(value_268)
                                                        value_269 = local_t2p_l100_b145b592de_259
                                                        value_270 = _Cell(value_269)
                                                        _stmt_stack[-1].append(value_270)
                                                        value_271 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_268, value_270)
                                                        _stmt_stack[-1].append(value_271)
                                                        value_272 = _Cell(value_271)
                                                        _stmt_stack[-1].append(value_272)
                                                        value_273 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_272)
                                                        local_t2p_l101_11840e347f_273 = value_273
                                                    with _roots.heap.statement_context:
                                                        value_275 = _Cell("branches")
                                                        _stmt_stack[-1].append(value_275)
                                                        value_276 = _Cell(False)
                                                        _stmt_stack[-1].append(value_276)
                                                        value_277 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_275, value_276)
                                                        _stmt_stack[-1].append(value_277)
                                                        local_t2p_l102_cfdbf1cea5_277 = value_277
                                                        _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_277)
                                                    with _roots.heap.statement_context:
                                                        value_279 = _Cell("mapped")
                                                        _stmt_stack[-1].append(value_279)
                                                        value_280 = _Cell(False)
                                                        _stmt_stack[-1].append(value_280)
                                                        value_281 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_279, value_280)
                                                        _stmt_stack[-1].append(value_281)
                                                        local_t2p_l103_c6600a5705_281 = value_281
                                                        _roots.scopes[-1].append(local_t2p_l103_c6600a5705_281)
                                                    with _roots.heap.statement_context:
                                                        value_283 = local_t2p_l102_cfdbf1cea5_277
                                                        value_284 = _Cell(value_283)
                                                        _stmt_stack[-1].append(value_284)
                                                        value_285 = local_t2p_l69_b7c6e616fa_4.get()
                                                        _stmt_stack[-1].append(value_285)
                                                        value_286 = _Cell(value_285)
                                                        _stmt_stack[-1].append(value_286)
                                                        value_287 = local_t2p_l101_11840e347f_273
                                                        value_288 = value_287
                                                        value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_288,))
                                                        _stmt_stack[-1].append(value_289)
                                                        value_290 = _Cell(value_289)
                                                        _stmt_stack[-1].append(value_290)
                                                        value_291 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_286, value_290)
                                                        _stmt_stack[-1].append(value_291)
                                                        value_292 = _Cell(value_291)
                                                        _stmt_stack[-1].append(value_292)
                                                        value_293 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_284, value_292)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_294 = _Cell("Array")
                                                                _stmt_stack[-1].append(value_294)
                                                                value_295 = _Cell(True)
                                                                _stmt_stack[-1].append(value_295)
                                                                value_296 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_294, value_295)
                                                                _stmt_stack[-1].append(value_296)
                                                                local_t2p_l104_7e36effbcb_296 = value_296
                                                                _roots.scopes[-1].append(local_t2p_l104_7e36effbcb_296)
                                                            with _roots.heap.statement_context:
                                                                value_298 = local_t2p_l104_7e36effbcb_296
                                                                value_299 = _Cell(value_298)
                                                                _stmt_stack[-1].append(value_299)
                                                                value_300 = "isArray"
                                                                value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_300,))
                                                                _stmt_stack[-1].append(value_301)
                                                                value_302 = _Cell(value_301)
                                                                _stmt_stack[-1].append(value_302)
                                                                value_303 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_299, value_302)
                                                                _stmt_stack[-1].append(value_303)
                                                                local_t2p_l105_94afa48e74_303 = value_303
                                                                _roots.scopes[-1].append(local_t2p_l105_94afa48e74_303)
                                                            with _roots.heap.statement_context:
                                                                value_305 = local_t2p_l104_7e36effbcb_296
                                                                value_306 = _Cell(value_305)
                                                                _stmt_stack[-1].append(value_306)
                                                                value_307 = local_t2p_l105_94afa48e74_303
                                                                value_308 = _Cell(value_307)
                                                                _stmt_stack[-1].append(value_308)
                                                                value_309 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_306, value_308)
                                                                _stmt_stack[-1].append(value_309)
                                                                local_t2p_l106_ce297db04e_309 = value_309
                                                                _roots.scopes[-1].append(local_t2p_l106_ce297db04e_309)
                                                            value_311 = local_t2p_l106_ce297db04e_309
                                                            value_312 = _Cell(value_311)
                                                            _stmt_stack[-1].append(value_312)
                                                            value_313 = local_t2p_l104_7e36effbcb_296
                                                            value_314 = _Cell(value_313)
                                                            _stmt_stack[-1].append(value_314)
                                                            value_315 = local_t2p_l105_94afa48e74_303
                                                            value_316 = _Cell(value_315)
                                                            _stmt_stack[-1].append(value_316)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_317 = local_t2p_l102_cfdbf1cea5_277
                                                                    value_318 = _Cell(value_317)
                                                                    _stmt_stack[-1].append(value_318)
                                                                    value_319 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_318)
                                                                    _stmt_stack[-1].append(value_319)
                                                                    value_320 = _Cell(value_319)
                                                                    _stmt_stack[-1].append(value_320)
                                                                    value_321 = _roots.keep(_Vector([value_320], 1))
                                                                    local_t2p_l107_4e12ac27c8_321 = _roots.bind(_Cell(value_321))
                                                                value_323 = _roots.keep(local_t2p_l107_4e12ac27c8_321)
                                                                value_324 = value_323
                                                            value_325 = _Cell(value_324)
                                                            _stmt_stack[-1].append(value_325)
                                                            value_326 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_312, value_314, value_316, value_325)
                                                            _stmt_stack[-1].append(value_326)
                                                            value_327 = value_326
                                                        value_328 = _Cell(value_327)
                                                        _stmt_stack[-1].append(value_328)
                                                        value_329 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_328)
                                                        value_330 = not (value_329)
                                                        value_331 = value_330
                                                        value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_331,))
                                                        _stmt_stack[-1].append(value_332)
                                                        value_333 = _Cell(value_332)
                                                        _stmt_stack[-1].append(value_333)
                                                        value_334 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_333)
                                                        if value_334:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_335 = local_t2p_l103_c6600a5705_281
                                                        value_336 = _Cell(value_335)
                                                        _stmt_stack[-1].append(value_336)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_337 = local_t2p_l102_cfdbf1cea5_277
                                                                value_338 = _Cell(value_337)
                                                                _stmt_stack[-1].append(value_338)
                                                                value_339 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_338)
                                                                _stmt_stack[-1].append(value_339)
                                                                local_t2p_l108_d9cd7b3475_339 = value_339
                                                                _roots.scopes[-1].append(local_t2p_l108_d9cd7b3475_339)
                                                            with _roots.heap.statement_context:
                                                                value_341 = local_t2p_l108_d9cd7b3475_339
                                                                value_342 = _Cell(value_341)
                                                                _stmt_stack[-1].append(value_342)
                                                                value_343 = "map"
                                                                value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_343,))
                                                                _stmt_stack[-1].append(value_344)
                                                                value_345 = _Cell(value_344)
                                                                _stmt_stack[-1].append(value_345)
                                                                value_346 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_342, value_345)
                                                                _stmt_stack[-1].append(value_346)
                                                                local_t2p_l109_9cb708f1bd_346 = value_346
                                                                _roots.scopes[-1].append(local_t2p_l109_9cb708f1bd_346)
                                                            with _roots.heap.statement_context:
                                                                value_348 = local_t2p_l108_d9cd7b3475_339
                                                                value_349 = _Cell(value_348)
                                                                _stmt_stack[-1].append(value_349)
                                                                value_350 = local_t2p_l109_9cb708f1bd_346
                                                                value_351 = _Cell(value_350)
                                                                _stmt_stack[-1].append(value_351)
                                                                value_352 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_349, value_351)
                                                                _stmt_stack[-1].append(value_352)
                                                                local_t2p_l110_ea352cdc7a_352 = value_352
                                                                _roots.scopes[-1].append(local_t2p_l110_ea352cdc7a_352)
                                                            value_354 = local_t2p_l110_ea352cdc7a_352
                                                            value_355 = _Cell(value_354)
                                                            _stmt_stack[-1].append(value_355)
                                                            value_356 = local_t2p_l108_d9cd7b3475_339
                                                            value_357 = _Cell(value_356)
                                                            _stmt_stack[-1].append(value_357)
                                                            value_358 = local_t2p_l109_9cb708f1bd_346
                                                            value_359 = _Cell(value_358)
                                                            _stmt_stack[-1].append(value_359)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_360 = _Cell("")
                                                                    _stmt_stack[-1].append(value_360)
                                                                    value_361 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_361)
                                                                    value_362 = _Cell("(branch) => stringifyKeyNames(bySchema, branch, visited)")
                                                                    _stmt_stack[-1].append(value_362)
                                                                    value_363 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_363)
                                                                    value_364 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_364)
                                                                    value_365 = local_t2p_l68_7c1e8a52bd_3.get()
                                                                    _stmt_stack[-1].append(value_365)
                                                                    value_366 = _Cell(value_365)
                                                                    _stmt_stack[-1].append(value_366)
                                                                    value_367 = local_t2p_l70_df915044d4_5.get()
                                                                    _stmt_stack[-1].append(value_367)
                                                                    value_368 = _Cell(value_367)
                                                                    _stmt_stack[-1].append(value_368)
                                                                    def value_369(capture0, capture1):
                                                                        def invoke(argument2, argument3, argument4, argument5):
                                                                            return unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_60cc32801a(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                        def clone():
                                                                            value_370 = capture0.get()
                                                                            value_371 = _storage._copy_e18b50ad06c684(value_370, True)
                                                                            value_372 = _Cell(value_371)
                                                                            value_373 = capture1.get()
                                                                            value_374 = _storage._copy_e18b50ad06c684(value_373, True)
                                                                            value_375 = _Cell(value_374)
                                                                            return value_369(value_372, value_375)
                                                                        return _Function(unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_60cc32801a, invoke, clone, state._function_code(unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_60cc32801a), (state, capture0, capture1,))
                                                                    value_376 = _roots.keep(value_369(value_366, value_368))
                                                                    value_377 = _Cell(value_376)
                                                                    _stmt_stack[-1].append(value_377)
                                                                    value_378 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_360, value_361, value_362, value_363, value_364, value_377)
                                                                    _stmt_stack[-1].append(value_378)
                                                                    value_379 = _Cell(value_378)
                                                                    _stmt_stack[-1].append(value_379)
                                                                    value_380 = _roots.keep(_Vector([value_379], 1))
                                                                    local_t2p_l111_90fcc95819_380 = _roots.bind(_Cell(value_380))
                                                                value_382 = _roots.keep(local_t2p_l111_90fcc95819_380)
                                                                value_383 = value_382
                                                            value_384 = _Cell(value_383)
                                                            _stmt_stack[-1].append(value_384)
                                                            value_385 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_355, value_357, value_359, value_384)
                                                            _stmt_stack[-1].append(value_385)
                                                            value_386 = value_385
                                                        value_387 = _Cell(value_386)
                                                        _stmt_stack[-1].append(value_387)
                                                        value_388 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_336, value_387)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_389 = local_t2p_l103_c6600a5705_281
                                                                value_390 = _Cell(value_389)
                                                                _stmt_stack[-1].append(value_390)
                                                                value_391 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_390)
                                                                _stmt_stack[-1].append(value_391)
                                                                local_t2p_l112_d2555c70f0_391 = value_391
                                                                _roots.scopes[-1].append(local_t2p_l112_d2555c70f0_391)
                                                            with _roots.heap.statement_context:
                                                                value_393 = local_t2p_l112_d2555c70f0_391
                                                                value_394 = _Cell(value_393)
                                                                _stmt_stack[-1].append(value_394)
                                                                value_395 = "some"
                                                                value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_395,))
                                                                _stmt_stack[-1].append(value_396)
                                                                value_397 = _Cell(value_396)
                                                                _stmt_stack[-1].append(value_397)
                                                                value_398 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_394, value_397)
                                                                _stmt_stack[-1].append(value_398)
                                                                local_t2p_l113_2af19f2002_398 = value_398
                                                                _roots.scopes[-1].append(local_t2p_l113_2af19f2002_398)
                                                            with _roots.heap.statement_context:
                                                                value_400 = local_t2p_l112_d2555c70f0_391
                                                                value_401 = _Cell(value_400)
                                                                _stmt_stack[-1].append(value_401)
                                                                value_402 = local_t2p_l113_2af19f2002_398
                                                                value_403 = _Cell(value_402)
                                                                _stmt_stack[-1].append(value_403)
                                                                value_404 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_401, value_403)
                                                                _stmt_stack[-1].append(value_404)
                                                                local_t2p_l114_c1b047f1d0_404 = value_404
                                                                _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_404)
                                                            value_406 = local_t2p_l114_c1b047f1d0_404
                                                            value_407 = _Cell(value_406)
                                                            _stmt_stack[-1].append(value_407)
                                                            value_408 = local_t2p_l112_d2555c70f0_391
                                                            value_409 = _Cell(value_408)
                                                            _stmt_stack[-1].append(value_409)
                                                            value_410 = local_t2p_l113_2af19f2002_398
                                                            value_411 = _Cell(value_410)
                                                            _stmt_stack[-1].append(value_411)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_412 = _Cell("")
                                                                    _stmt_stack[-1].append(value_412)
                                                                    value_413 = _Cell(2.0)
                                                                    _stmt_stack[-1].append(value_413)
                                                                    value_414 = _Cell("(branch, i) => branch !== branches[i]")
                                                                    _stmt_stack[-1].append(value_414)
                                                                    value_415 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_415)
                                                                    value_416 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_416)
                                                                    value_417 = local_t2p_l102_cfdbf1cea5_277
                                                                    value_418 = _Cell(value_417)
                                                                    _stmt_stack[-1].append(value_418)
                                                                    def value_419(capture0):
                                                                        def invoke(argument1, argument2, argument3, argument4):
                                                                            return unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_430fffe22c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                        def clone():
                                                                            value_420 = capture0.get()
                                                                            value_421 = _Cell(value_420)
                                                                            return value_419(value_421)
                                                                        return _Function(unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_430fffe22c, invoke, clone, state._function_code(unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_430fffe22c), (state, capture0,))
                                                                    value_422 = _roots.keep(value_419(value_418))
                                                                    value_423 = _Cell(value_422)
                                                                    _stmt_stack[-1].append(value_423)
                                                                    value_424 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_412, value_413, value_414, value_415, value_416, value_423)
                                                                    _stmt_stack[-1].append(value_424)
                                                                    value_425 = _Cell(value_424)
                                                                    _stmt_stack[-1].append(value_425)
                                                                    value_426 = _roots.keep(_Vector([value_425], 1))
                                                                    local_t2p_l115_7d3eede67d_426 = _roots.bind(_Cell(value_426))
                                                                value_428 = _roots.keep(local_t2p_l115_7d3eede67d_426)
                                                                value_429 = value_428
                                                            value_430 = _Cell(value_429)
                                                            _stmt_stack[-1].append(value_430)
                                                            value_431 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_407, value_409, value_411, value_430)
                                                            _stmt_stack[-1].append(value_431)
                                                            value_432 = value_431
                                                        value_433 = _Cell(value_432)
                                                        _stmt_stack[-1].append(value_433)
                                                        value_434 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_433)
                                                        if value_434:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_435 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                                    _stmt_stack[-1].append(value_435)
                                                                                    local_t2p_l116_1b5eaeac14_435 = value_435
                                                                                    _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_435)
                                                                                with _roots.heap.statement_context:
                                                                                    value_437 = local_t2p_l116_1b5eaeac14_435
                                                                                    value_438 = _Cell(value_437)
                                                                                    _stmt_stack[-1].append(value_438)
                                                                                    value_439 = local_t2p_l69_b7c6e616fa_4.get()
                                                                                    _stmt_stack[-1].append(value_439)
                                                                                    value_440 = _Cell(value_439)
                                                                                    _stmt_stack[-1].append(value_440)
                                                                                    value_441 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_438, value_440)
                                                                                with _roots.heap.statement_context:
                                                                                    value_442 = local_t2p_l116_1b5eaeac14_435
                                                                                    value_443 = _Cell(value_442)
                                                                                    _stmt_stack[-1].append(value_443)
                                                                                    value_444 = local_t2p_l101_11840e347f_273
                                                                                    value_445 = value_444
                                                                                    value_446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_445,))
                                                                                    _stmt_stack[-1].append(value_446)
                                                                                    value_447 = _Cell(value_446)
                                                                                    _stmt_stack[-1].append(value_447)
                                                                                    value_448 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_447)
                                                                                    _stmt_stack[-1].append(value_448)
                                                                                    value_449 = _Cell(value_448)
                                                                                    _stmt_stack[-1].append(value_449)
                                                                                    value_450 = local_t2p_l103_c6600a5705_281
                                                                                    value_451 = _Cell(value_450)
                                                                                    _stmt_stack[-1].append(value_451)
                                                                                    value_452 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_451)
                                                                                    _stmt_stack[-1].append(value_452)
                                                                                    value_453 = _Cell(value_452)
                                                                                    _stmt_stack[-1].append(value_453)
                                                                                    value_454 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_443, value_449, value_453)
                                                                                value_455 = local_t2p_l116_1b5eaeac14_435
                                                                                value_456 = value_455
                                                                            local_t2p_l117_eddef7ff3e_456 = value_456
                                                                            _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_456)
                                                                        try:
                                                                            value_458 = local_t2p_l117_eddef7ff3e_456
                                                                            local_t2p_l69_b7c6e616fa_4.value = value_458
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_459 = local_t2p_l117_eddef7ff3e_456
                                                                        value_460 = value_459
                                                                    value_461 = _roots.keep(value_460)
                                                        else:
                                                            pass
                                            value_266()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_462():
                                                nonlocal local_t2p_l100_b145b592de_259
                                                _stmt_stack.append([])
                                                try:
                                                    value_463 = local_t2p_l99_92f082e013_254.get()
                                                    _stmt_stack[-1].append(value_463)
                                                    value_464 = _Cell(value_463)
                                                    _stmt_stack[-1].append(value_464)
                                                    value_465 = local_t2p_l100_b145b592de_259
                                                    value_466 = value_465 + 1.0
                                                    value_467 = _Cell(value_466)
                                                    _stmt_stack[-1].append(value_467)
                                                    value_468 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_464, value_467)
                                                    local_t2p_l100_b145b592de_259 = value_468
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_462()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_262:
                                if value_262.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l118_0f6ac37989_468 = _roots.bind(_Cell(value_262.value))
                                        with _roots.heap.statement_context:
                                            value_470 = None
                                            try:
                                                try:
                                                    def value_472():
                                                        nonlocal local_t2p_l100_b145b592de_259
                                                        with _roots.heap.statement_context:
                                                            value_473 = local_t2p_l99_92f082e013_254.get()
                                                            _stmt_stack[-1].append(value_473)
                                                            value_474 = _Cell(value_473)
                                                            _stmt_stack[-1].append(value_474)
                                                            value_475 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_474)
                                                    value_472()
                                                except _Thrown as value_471:
                                                    if value_471.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l119_ee62bc8e3f_475 = _roots.bind(_Cell(value_471.value))
                                                    else:
                                                        raise
                                            except BaseException as value_471:
                                                value_470 = value_471
                                            if not isinstance(value_470, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_470):
                                                        pass
                                                except BaseException as value_471:
                                                    value_470 = value_471
                                            if value_470 is not None:
                                                raise value_470
                                        _stmt_stack.append([])
                                        try:
                                            value_477 = local_t2p_l118_0f6ac37989_468.get()
                                            _stmt_stack[-1].append(value_477)
                                            raise _Thrown("_exception_e18b50ad06c684", value_477, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_262:
                            value_261 = value_262
                        if not isinstance(value_261, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_261):
                                    _stmt_stack.append([])
                                    try:
                                        value_478 = local_t2p_l99_92f082e013_254.get()
                                        _stmt_stack[-1].append(value_478)
                                        value_479 = _Cell(value_478)
                                        _stmt_stack[-1].append(value_479)
                                        value_480 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_479)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_262:
                                value_261 = value_262
                        if value_261 is not None:
                            raise value_261
            _stmt_stack.append([])
            try:
                value_481 = local_t2p_l71_410ee583b3_9
                value_482 = _Cell(value_481)
                _stmt_stack[-1].append(value_482)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_483 = _Cell("Array")
                        _stmt_stack[-1].append(value_483)
                        value_484 = _Cell(True)
                        _stmt_stack[-1].append(value_484)
                        value_485 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_483, value_484)
                        _stmt_stack[-1].append(value_485)
                        local_t2p_l120_83e9545801_485 = value_485
                        _roots.scopes[-1].append(local_t2p_l120_83e9545801_485)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_487 = local_t2p_l120_83e9545801_485
                        value_488 = _Cell(value_487)
                        _stmt_stack[-1].append(value_488)
                        value_489 = "isArray"
                        value_490 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_489,))
                        _stmt_stack[-1].append(value_490)
                        value_491 = _Cell(value_490)
                        _stmt_stack[-1].append(value_491)
                        value_492 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_488, value_491)
                        _stmt_stack[-1].append(value_492)
                        local_t2p_l121_e79894b9e9_492 = value_492
                        _roots.scopes[-1].append(local_t2p_l121_e79894b9e9_492)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_494 = local_t2p_l120_83e9545801_485
                        value_495 = _Cell(value_494)
                        _stmt_stack[-1].append(value_495)
                        value_496 = local_t2p_l121_e79894b9e9_492
                        value_497 = _Cell(value_496)
                        _stmt_stack[-1].append(value_497)
                        value_498 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_495, value_497)
                        _stmt_stack[-1].append(value_498)
                        local_t2p_l122_6062ad4e09_498 = value_498
                        _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_498)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_500 = local_t2p_l122_6062ad4e09_498
                    value_501 = _Cell(value_500)
                    _stmt_stack[-1].append(value_501)
                    value_502 = local_t2p_l120_83e9545801_485
                    value_503 = _Cell(value_502)
                    _stmt_stack[-1].append(value_503)
                    value_504 = local_t2p_l121_e79894b9e9_492
                    value_505 = _Cell(value_504)
                    _stmt_stack[-1].append(value_505)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_506 = local_t2p_l69_b7c6e616fa_4.get()
                            _stmt_stack[-1].append(value_506)
                            value_507 = _Cell(value_506)
                            _stmt_stack[-1].append(value_507)
                            value_508 = _Cell("type")
                            _stmt_stack[-1].append(value_508)
                            value_509 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_507, value_508)
                            _stmt_stack[-1].append(value_509)
                            value_510 = _Cell(value_509)
                            _stmt_stack[-1].append(value_510)
                            value_511 = _roots.keep(_Vector([value_510], 1))
                            local_t2p_l123_b768544202_511 = _roots.bind(_Cell(value_511))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_513 = _roots.keep(local_t2p_l123_b768544202_511)
                        value_514 = value_513
                    value_515 = _Cell(value_514)
                    _stmt_stack[-1].append(value_515)
                    value_516 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_501, value_503, value_505, value_515)
                    _stmt_stack[-1].append(value_516)
                    value_517 = value_516
                value_518 = _Cell(value_517)
                _stmt_stack[-1].append(value_518)
                value_519 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_518)
                if value_519:
                    value_521 = local_t2p_l69_b7c6e616fa_4.get()
                    _stmt_stack[-1].append(value_521)
                    value_522 = _Cell(value_521)
                    _stmt_stack[-1].append(value_522)
                    value_523 = _Cell("type")
                    _stmt_stack[-1].append(value_523)
                    value_524 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_522, value_523)
                    _stmt_stack[-1].append(value_524)
                    value_520 = value_524
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_525 = local_t2p_l69_b7c6e616fa_4.get()
                            _stmt_stack[-1].append(value_525)
                            value_526 = _Cell(value_525)
                            _stmt_stack[-1].append(value_526)
                            value_527 = _Cell("type")
                            _stmt_stack[-1].append(value_527)
                            value_528 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_526, value_527)
                            _stmt_stack[-1].append(value_528)
                            value_529 = _Cell(value_528)
                            _stmt_stack[-1].append(value_529)
                            value_530 = _roots.keep(_Vector([value_529], 1))
                            local_t2p_l124_90f030d837_530 = _roots.bind(_Cell(value_530))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_532 = _roots.keep(local_t2p_l124_90f030d837_530)
                        value_533 = value_532
                    value_534 = _Cell(value_533)
                    _stmt_stack[-1].append(value_534)
                    value_535 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_534)
                    _stmt_stack[-1].append(value_535)
                    value_520 = value_535
                value_536 = _Cell(value_520)
                _stmt_stack[-1].append(value_536)
                value_537 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_482, value_536)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_538 = local_t2p_l72_8a8b358134_13
                value_539 = _Cell(value_538)
                _stmt_stack[-1].append(value_539)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_540 = local_t2p_l71_410ee583b3_9
                                value_541 = _Cell(value_540)
                                _stmt_stack[-1].append(value_541)
                                value_542 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_541)
                                _stmt_stack[-1].append(value_542)
                                local_t2p_l125_dfc203f750_542 = value_542
                                _roots.scopes[-1].append(local_t2p_l125_dfc203f750_542)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_544 = local_t2p_l125_dfc203f750_542
                                value_545 = _Cell(value_544)
                                _stmt_stack[-1].append(value_545)
                                value_546 = "includes"
                                value_547 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_546,))
                                _stmt_stack[-1].append(value_547)
                                value_548 = _Cell(value_547)
                                _stmt_stack[-1].append(value_548)
                                value_549 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_545, value_548)
                                _stmt_stack[-1].append(value_549)
                                local_t2p_l126_a538c967b7_549 = value_549
                                _roots.scopes[-1].append(local_t2p_l126_a538c967b7_549)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_551 = local_t2p_l125_dfc203f750_542
                                value_552 = _Cell(value_551)
                                _stmt_stack[-1].append(value_552)
                                value_553 = local_t2p_l126_a538c967b7_549
                                value_554 = _Cell(value_553)
                                _stmt_stack[-1].append(value_554)
                                value_555 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_552, value_554)
                                _stmt_stack[-1].append(value_555)
                                local_t2p_l127_ca7e0756c7_555 = value_555
                                _roots.scopes[-1].append(local_t2p_l127_ca7e0756c7_555)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_557 = local_t2p_l127_ca7e0756c7_555
                            value_558 = _Cell(value_557)
                            _stmt_stack[-1].append(value_558)
                            value_559 = local_t2p_l125_dfc203f750_542
                            value_560 = _Cell(value_559)
                            _stmt_stack[-1].append(value_560)
                            value_561 = local_t2p_l126_a538c967b7_549
                            value_562 = _Cell(value_561)
                            _stmt_stack[-1].append(value_562)
                            with _roots.heap.scope_context:
                                try:
                                    value_563 = "string"
                                    value_564 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_563,))
                                    value_565 = _Cell(value_564)
                                    value_566 = _Vector([value_565], 1)
                                    local_t2p_l128_3a025aedb1_566 = _roots.bind(_Cell(value_566))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_568 = _roots.keep(local_t2p_l128_3a025aedb1_566)
                                value_569 = value_568
                            value_570 = _Cell(value_569)
                            _stmt_stack[-1].append(value_570)
                            value_571 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_558, value_560, value_562, value_570)
                            _stmt_stack[-1].append(value_571)
                            value_572 = value_571
                        value_573 = _Cell(value_572)
                        _stmt_stack[-1].append(value_573)
                        value_574 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_573)
                        value_575 = not (value_574)
                        value_576 = value_575
                        value_577 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_576,))
                        _stmt_stack[-1].append(value_577)
                        local_t2p_l129_56603719a4_577 = value_577
                        _roots.scopes[-1].append(local_t2p_l129_56603719a4_577)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_579 = local_t2p_l129_56603719a4_577
                    value_580 = _Cell(value_579)
                    _stmt_stack[-1].append(value_580)
                    value_581 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_580)
                    if value_581:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_583 = local_t2p_l71_410ee583b3_9
                                value_584 = _Cell(value_583)
                                _stmt_stack[-1].append(value_584)
                                value_585 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_584)
                                _stmt_stack[-1].append(value_585)
                                local_t2p_l130_57da4bd172_585 = value_585
                                _roots.scopes[-1].append(local_t2p_l130_57da4bd172_585)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_587 = local_t2p_l130_57da4bd172_585
                                value_588 = _Cell(value_587)
                                _stmt_stack[-1].append(value_588)
                                value_589 = "some"
                                value_590 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_589,))
                                _stmt_stack[-1].append(value_590)
                                value_591 = _Cell(value_590)
                                _stmt_stack[-1].append(value_591)
                                value_592 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_588, value_591)
                                _stmt_stack[-1].append(value_592)
                                local_t2p_l131_8161343142_592 = value_592
                                _roots.scopes[-1].append(local_t2p_l131_8161343142_592)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_594 = local_t2p_l130_57da4bd172_585
                                value_595 = _Cell(value_594)
                                _stmt_stack[-1].append(value_595)
                                value_596 = local_t2p_l131_8161343142_592
                                value_597 = _Cell(value_596)
                                _stmt_stack[-1].append(value_597)
                                value_598 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_595, value_597)
                                _stmt_stack[-1].append(value_598)
                                local_t2p_l132_5f21fb8a24_598 = value_598
                                _roots.scopes[-1].append(local_t2p_l132_5f21fb8a24_598)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_600 = local_t2p_l132_5f21fb8a24_598
                            value_601 = _Cell(value_600)
                            _stmt_stack[-1].append(value_601)
                            value_602 = local_t2p_l130_57da4bd172_585
                            value_603 = _Cell(value_602)
                            _stmt_stack[-1].append(value_603)
                            value_604 = local_t2p_l131_8161343142_592
                            value_605 = _Cell(value_604)
                            _stmt_stack[-1].append(value_605)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_606 = _Cell("")
                                    _stmt_stack[-1].append(value_606)
                                    value_607 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_607)
                                    value_608 = _Cell("(t) => t === \"number\" || t === \"integer\"")
                                    _stmt_stack[-1].append(value_608)
                                    value_609 = _Cell(False)
                                    _stmt_stack[-1].append(value_609)
                                    value_610 = _Cell(True)
                                    _stmt_stack[-1].append(value_610)
                                    def value_611():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_20e6c55ff3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_611()
                                        return _Function(unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_20e6c55ff3, invoke, clone, state._function_code(unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_20e6c55ff3), (state, ))
                                    value_612 = _roots.keep(value_611())
                                    value_613 = _Cell(value_612)
                                    _stmt_stack[-1].append(value_613)
                                    value_614 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_606, value_607, value_608, value_609, value_610, value_613)
                                    _stmt_stack[-1].append(value_614)
                                    value_615 = _Cell(value_614)
                                    _stmt_stack[-1].append(value_615)
                                    value_616 = _roots.keep(_Vector([value_615], 1))
                                    local_t2p_l133_93c8fd8dd5_616 = _roots.bind(_Cell(value_616))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_618 = _roots.keep(local_t2p_l133_93c8fd8dd5_616)
                                value_619 = value_618
                            value_620 = _Cell(value_619)
                            _stmt_stack[-1].append(value_620)
                            value_621 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_601, value_603, value_605, value_620)
                            _stmt_stack[-1].append(value_621)
                            value_622 = value_621
                        value_582 = value_622
                    else:
                        value_623 = local_t2p_l129_56603719a4_577
                        value_582 = value_623
                    value_624 = _roots.keep(value_582)
                value_625 = _Cell(value_624)
                _stmt_stack[-1].append(value_625)
                value_626 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_539, value_625)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_627 = local_t2p_l73_0c46b7f83c_17
                value_628 = _Cell(value_627)
                _stmt_stack[-1].append(value_628)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_629 = local_t2p_l69_b7c6e616fa_4.get()
                        _stmt_stack[-1].append(value_629)
                        value_630 = _Cell(value_629)
                        _stmt_stack[-1].append(value_630)
                        value_631 = _Cell("enum")
                        _stmt_stack[-1].append(value_631)
                        value_632 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_630, value_631)
                        _stmt_stack[-1].append(value_632)
                        local_t2p_l134_a802cd0be7_632 = value_632
                        _roots.scopes[-1].append(local_t2p_l134_a802cd0be7_632)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_634 = local_t2p_l134_a802cd0be7_632
                    value_635 = value_634.tag
                    value_636 = value_635 == 0
                    value_637 = value_636
                    if not value_636:
                        value_638 = local_t2p_l134_a802cd0be7_632
                        value_639 = value_638.tag
                        value_640 = value_639 == 1
                        value_637 = value_640
                    if value_637:
                        value_642 = local_t2p_l69_b7c6e616fa_4.get()
                        _stmt_stack[-1].append(value_642)
                        value_643 = _Cell(value_642)
                        _stmt_stack[-1].append(value_643)
                        value_644 = _Cell("const")
                        _stmt_stack[-1].append(value_644)
                        value_645 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_643, value_644)
                        _stmt_stack[-1].append(value_645)
                        value_646 = _Cell(value_645)
                        _stmt_stack[-1].append(value_646)
                        value_647 = _Cell("undefined")
                        _stmt_stack[-1].append(value_647)
                        value_648 = _Cell(True)
                        _stmt_stack[-1].append(value_648)
                        value_649 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_647, value_648)
                        _stmt_stack[-1].append(value_649)
                        value_650 = _Cell(value_649)
                        _stmt_stack[-1].append(value_650)
                        value_651 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_646, value_650)
                        value_652 = not (value_651)
                        value_653 = value_652
                        value_654 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_653,))
                        _stmt_stack[-1].append(value_654)
                        value_655 = _Cell(value_654)
                        _stmt_stack[-1].append(value_655)
                        value_656 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_655)
                        if value_656:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_658 = local_t2p_l69_b7c6e616fa_4.get()
                                    _stmt_stack[-1].append(value_658)
                                    value_659 = _Cell(value_658)
                                    _stmt_stack[-1].append(value_659)
                                    value_660 = _Cell("const")
                                    _stmt_stack[-1].append(value_660)
                                    value_661 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_659, value_660)
                                    _stmt_stack[-1].append(value_661)
                                    value_662 = _Cell(value_661)
                                    _stmt_stack[-1].append(value_662)
                                    value_663 = _roots.keep(_Vector([value_662], 1))
                                    local_t2p_l135_096085a258_663 = _roots.bind(_Cell(value_663))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_665 = _roots.keep(local_t2p_l135_096085a258_663)
                                value_666 = value_665
                            value_667 = _Cell(value_666)
                            _stmt_stack[-1].append(value_667)
                            value_668 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_667)
                            _stmt_stack[-1].append(value_668)
                            value_657 = value_668
                        else:
                            value_669 = _Cell("undefined")
                            _stmt_stack[-1].append(value_669)
                            value_670 = _Cell(True)
                            _stmt_stack[-1].append(value_670)
                            value_671 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_669, value_670)
                            _stmt_stack[-1].append(value_671)
                            value_657 = value_671
                        value_641 = value_657
                    else:
                        value_672 = local_t2p_l134_a802cd0be7_632
                        value_641 = value_672
                    value_673 = _roots.keep(value_641)
                value_674 = _Cell(value_673)
                _stmt_stack[-1].append(value_674)
                value_675 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_628, value_674)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_676 = local_t2p_l72_8a8b358134_13
                        value_677 = _Cell(value_676)
                        _stmt_stack[-1].append(value_677)
                        value_678 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_677)
                        _stmt_stack[-1].append(value_678)
                        value_679 = _Cell(value_678)
                        _stmt_stack[-1].append(value_679)
                        value_680 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_679)
                        value_681 = not (value_680)
                        value_682 = value_681
                        value_683 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_682,))
                        _stmt_stack[-1].append(value_683)
                        local_t2p_l136_ae846fa7aa_683 = value_683
                        _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_683)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_685 = local_t2p_l136_ae846fa7aa_683
                    value_686 = _Cell(value_685)
                    _stmt_stack[-1].append(value_686)
                    value_687 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_686)
                    if value_687:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_689 = local_t2p_l73_0c46b7f83c_17
                                value_690 = _Cell(value_689)
                                _stmt_stack[-1].append(value_690)
                                value_691 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_690)
                                _stmt_stack[-1].append(value_691)
                                local_t2p_l137_81d478ef98_691 = value_691
                                _roots.scopes[-1].append(local_t2p_l137_81d478ef98_691)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_693 = local_t2p_l137_81d478ef98_691
                            value_694 = value_693.tag
                            value_695 = value_694 == 0
                            value_696 = value_695
                            if not value_695:
                                value_697 = local_t2p_l137_81d478ef98_691
                                value_698 = value_697.tag
                                value_699 = value_698 == 1
                                value_696 = value_699
                            if value_696:
                                value_701 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_701)
                                value_700 = value_701
                            else:
                                with _roots.heap.scope_context:
                                    try:
                                        value_702 = local_t2p_l137_81d478ef98_691
                                        local_t2p_l138_ca7e7b6362_702 = value_702
                                        _roots.scopes[-1].append(local_t2p_l138_ca7e7b6362_702)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_704 = local_t2p_l138_ca7e7b6362_702
                                        value_705 = _Cell(value_704)
                                        _stmt_stack[-1].append(value_705)
                                        value_706 = "some"
                                        value_707 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_706,))
                                        _stmt_stack[-1].append(value_707)
                                        value_708 = _Cell(value_707)
                                        _stmt_stack[-1].append(value_708)
                                        value_709 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_705, value_708)
                                        _stmt_stack[-1].append(value_709)
                                        local_t2p_l139_5521bc3a57_709 = value_709
                                        _roots.scopes[-1].append(local_t2p_l139_5521bc3a57_709)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_711 = local_t2p_l138_ca7e7b6362_702
                                        value_712 = _Cell(value_711)
                                        _stmt_stack[-1].append(value_712)
                                        value_713 = local_t2p_l139_5521bc3a57_709
                                        value_714 = _Cell(value_713)
                                        _stmt_stack[-1].append(value_714)
                                        value_715 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_712, value_714)
                                        _stmt_stack[-1].append(value_715)
                                        local_t2p_l140_e536a2cffc_715 = value_715
                                        _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_715)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_717 = local_t2p_l140_e536a2cffc_715
                                    value_718 = _Cell(value_717)
                                    _stmt_stack[-1].append(value_718)
                                    value_719 = local_t2p_l138_ca7e7b6362_702
                                    value_720 = _Cell(value_719)
                                    _stmt_stack[-1].append(value_720)
                                    value_721 = local_t2p_l139_5521bc3a57_709
                                    value_722 = _Cell(value_721)
                                    _stmt_stack[-1].append(value_722)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_723 = _Cell("")
                                            _stmt_stack[-1].append(value_723)
                                            value_724 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_724)
                                            value_725 = _Cell("(v) => typeof v === \"number\"")
                                            _stmt_stack[-1].append(value_725)
                                            value_726 = _Cell(False)
                                            _stmt_stack[-1].append(value_726)
                                            value_727 = _Cell(True)
                                            _stmt_stack[-1].append(value_727)
                                            def value_728():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_e2b38d0371(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_728()
                                                return _Function(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_e2b38d0371, invoke, clone, state._function_code(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_e2b38d0371), (state, ))
                                            value_729 = _roots.keep(value_728())
                                            value_730 = _Cell(value_729)
                                            _stmt_stack[-1].append(value_730)
                                            value_731 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_723, value_724, value_725, value_726, value_727, value_730)
                                            _stmt_stack[-1].append(value_731)
                                            value_732 = _Cell(value_731)
                                            _stmt_stack[-1].append(value_732)
                                            value_733 = _roots.keep(_Vector([value_732], 1))
                                            local_t2p_l141_870182163f_733 = _roots.bind(_Cell(value_733))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_735 = _roots.keep(local_t2p_l141_870182163f_733)
                                        value_736 = value_735
                                    value_737 = _Cell(value_736)
                                    _stmt_stack[-1].append(value_737)
                                    value_738 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_718, value_720, value_722, value_737)
                                    _stmt_stack[-1].append(value_738)
                                    value_739 = value_738
                                value_700 = value_739
                            value_740 = _roots.keep(value_700)
                        value_741 = _Cell(value_740)
                        _stmt_stack[-1].append(value_741)
                        value_742 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_741)
                        value_743 = not (value_742)
                        value_744 = value_743
                        value_745 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_744,))
                        _stmt_stack[-1].append(value_745)
                        value_688 = value_745
                    else:
                        value_746 = local_t2p_l136_ae846fa7aa_683
                        value_688 = value_746
                    value_747 = _roots.keep(value_688)
                value_748 = _Cell(value_747)
                _stmt_stack[-1].append(value_748)
                value_749 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_748)
                if value_749:
                    _stmt_stack.append([])
                    try:
                        value_750 = local_t2p_l69_b7c6e616fa_4.get()
                        _stmt_stack[-1].append(value_750)
                        raise _Return(value_750)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_751 = local_t2p_l69_b7c6e616fa_4.get()
                _stmt_stack[-1].append(value_751)
                value_752 = _Cell(value_751)
                _stmt_stack[-1].append(value_752)
                value_753 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_752)
                _stmt_stack[-1].append(value_753)
                local_t2p_l142_7614050236_753 = value_753
                _roots.scopes[-1].append(local_t2p_l142_7614050236_753)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_755 = local_t2p_l74_dfd2936577_21
                value_756 = _Cell(value_755)
                _stmt_stack[-1].append(value_756)
                value_757 = local_t2p_l142_7614050236_753
                value_758 = _Cell(value_757)
                _stmt_stack[-1].append(value_758)
                value_759 = _Cell("minimum")
                _stmt_stack[-1].append(value_759)
                value_760 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_758, value_759)
                _stmt_stack[-1].append(value_760)
                value_761 = _Cell(value_760)
                _stmt_stack[-1].append(value_761)
                value_762 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_756, value_761)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_763 = local_t2p_l75_8904cfc5f1_25
                value_764 = _Cell(value_763)
                _stmt_stack[-1].append(value_764)
                value_765 = local_t2p_l142_7614050236_753
                value_766 = _Cell(value_765)
                _stmt_stack[-1].append(value_766)
                value_767 = _Cell("maximum")
                _stmt_stack[-1].append(value_767)
                value_768 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_766, value_767)
                _stmt_stack[-1].append(value_768)
                value_769 = _Cell(value_768)
                _stmt_stack[-1].append(value_769)
                value_770 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_764, value_769)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_771 = local_t2p_l76_7abea40ec6_29
                value_772 = _Cell(value_771)
                _stmt_stack[-1].append(value_772)
                value_773 = local_t2p_l142_7614050236_753
                value_774 = _Cell(value_773)
                _stmt_stack[-1].append(value_774)
                value_775 = _Cell("exclusiveMinimum")
                _stmt_stack[-1].append(value_775)
                value_776 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_774, value_775)
                _stmt_stack[-1].append(value_776)
                value_777 = _Cell(value_776)
                _stmt_stack[-1].append(value_777)
                value_778 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_772, value_777)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_779 = local_t2p_l77_93acd82ba8_33
                value_780 = _Cell(value_779)
                _stmt_stack[-1].append(value_780)
                value_781 = local_t2p_l142_7614050236_753
                value_782 = _Cell(value_781)
                _stmt_stack[-1].append(value_782)
                value_783 = _Cell("exclusiveMaximum")
                _stmt_stack[-1].append(value_783)
                value_784 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_782, value_783)
                _stmt_stack[-1].append(value_784)
                value_785 = _Cell(value_784)
                _stmt_stack[-1].append(value_785)
                value_786 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_780, value_785)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_787 = local_t2p_l78_74f2c69a00_37
                value_788 = _Cell(value_787)
                _stmt_stack[-1].append(value_788)
                value_789 = local_t2p_l142_7614050236_753
                value_790 = _Cell(value_789)
                _stmt_stack[-1].append(value_790)
                value_791 = _Cell("multipleOf")
                _stmt_stack[-1].append(value_791)
                value_792 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_790, value_791)
                _stmt_stack[-1].append(value_792)
                value_793 = _Cell(value_792)
                _stmt_stack[-1].append(value_793)
                value_794 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_788, value_793)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_795 = local_t2p_l79_e582939d8a_41
                value_796 = _Cell(value_795)
                _stmt_stack[-1].append(value_796)
                value_797 = local_t2p_l142_7614050236_753
                value_798 = _Cell(value_797)
                _stmt_stack[-1].append(value_798)
                value_799 = _Cell("format")
                _stmt_stack[-1].append(value_799)
                value_800 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_798, value_799)
                _stmt_stack[-1].append(value_800)
                value_801 = _Cell(value_800)
                _stmt_stack[-1].append(value_801)
                value_802 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_796, value_801)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_803 = local_t2p_l80_57d75c6e32_45
                value_804 = _Cell(value_803)
                _stmt_stack[-1].append(value_804)
                value_805 = local_t2p_l142_7614050236_753
                value_806 = _Cell(value_805)
                _stmt_stack[-1].append(value_806)
                value_807 = _Cell("id")
                _stmt_stack[-1].append(value_807)
                value_808 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_806, value_807)
                _stmt_stack[-1].append(value_808)
                value_809 = _Cell(value_808)
                _stmt_stack[-1].append(value_809)
                value_810 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_804, value_809)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_811 = local_t2p_l81_ac80d6242e_49.get()
                _stmt_stack[-1].append(value_811)
                value_812 = _Cell(value_811)
                _stmt_stack[-1].append(value_812)
                value_813 = local_t2p_l142_7614050236_753
                value_814 = _Cell(value_813)
                _stmt_stack[-1].append(value_814)
                with _roots.heap.scope_context:
                    try:
                        value_815 = "id"
                        value_816 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_815,))
                        value_817 = _Cell(value_816)
                        value_818 = "format"
                        value_819 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_818,))
                        value_820 = _Cell(value_819)
                        value_821 = "multipleOf"
                        value_822 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_821,))
                        value_823 = _Cell(value_822)
                        value_824 = "exclusiveMaximum"
                        value_825 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_824,))
                        value_826 = _Cell(value_825)
                        value_827 = "exclusiveMinimum"
                        value_828 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_827,))
                        value_829 = _Cell(value_828)
                        value_830 = "maximum"
                        value_831 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_830,))
                        value_832 = _Cell(value_831)
                        value_833 = "minimum"
                        value_834 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_833,))
                        value_835 = _Cell(value_834)
                        value_836 = _Vector([value_817, value_820, value_823, value_826, value_829, value_832, value_835], 7)
                        local_t2p_l143_6d81c35155_836 = _roots.bind(_Cell(value_836))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_838 = _roots.keep(local_t2p_l143_6d81c35155_836)
                    value_839 = value_838
                value_840 = _Cell(value_839)
                _stmt_stack[-1].append(value_840)
                value_841 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsObjectRest_400141____ebbac056bd(state, value_814, value_840)
                _stmt_stack[-1].append(value_841)
                value_842 = _Cell(value_841)
                _stmt_stack[-1].append(value_842)
                value_843 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_812, value_842)
            except (_Return, _Thrown) as _stmt_error:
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
                value_844 = local_t2p_l81_ac80d6242e_49.get()
                _stmt_stack[-1].append(value_844)
                value_845 = _Cell(value_844)
                _stmt_stack[-1].append(value_845)
                value_846 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_845)
                _stmt_stack[-1].append(value_846)
                value_847 = _Cell(value_846)
                _stmt_stack[-1].append(value_847)
                value_848 = _Cell("enum")
                _stmt_stack[-1].append(value_848)
                value_849 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_847, value_848)
                _stmt_stack[-1].append(value_849)
                value_850 = _Cell(value_849)
                _stmt_stack[-1].append(value_850)
                value_851 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_850)
                if value_851:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_852 = local_t2p_l81_ac80d6242e_49.get()
                                _stmt_stack[-1].append(value_852)
                                value_853 = _Cell(value_852)
                                _stmt_stack[-1].append(value_853)
                                value_854 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_853)
                                _stmt_stack[-1].append(value_854)
                                local_t2p_l144_afba9a0f90_854 = value_854
                                _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_854)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_856 = "enum"
                                value_857 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_856,))
                                local_t2p_l145_0cd52f4c23_857 = value_857
                                _roots.scopes[-1].append(local_t2p_l145_0cd52f4c23_857)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_859 = local_t2p_l81_ac80d6242e_49.get()
                                            _stmt_stack[-1].append(value_859)
                                            value_860 = _Cell(value_859)
                                            _stmt_stack[-1].append(value_860)
                                            value_861 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_860)
                                            _stmt_stack[-1].append(value_861)
                                            value_862 = _Cell(value_861)
                                            _stmt_stack[-1].append(value_862)
                                            value_863 = _Cell("enum")
                                            _stmt_stack[-1].append(value_863)
                                            value_864 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_862, value_863)
                                            _stmt_stack[-1].append(value_864)
                                            local_t2p_l146_e0c98ecf34_864 = value_864
                                            _roots.scopes[-1].append(local_t2p_l146_e0c98ecf34_864)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_866 = local_t2p_l146_e0c98ecf34_864
                                            value_867 = _Cell(value_866)
                                            _stmt_stack[-1].append(value_867)
                                            value_868 = "map"
                                            value_869 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_868,))
                                            _stmt_stack[-1].append(value_869)
                                            value_870 = _Cell(value_869)
                                            _stmt_stack[-1].append(value_870)
                                            value_871 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_867, value_870)
                                            _stmt_stack[-1].append(value_871)
                                            local_t2p_l147_f90dc91665_871 = value_871
                                            _roots.scopes[-1].append(local_t2p_l147_f90dc91665_871)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_873 = local_t2p_l146_e0c98ecf34_864
                                            value_874 = _Cell(value_873)
                                            _stmt_stack[-1].append(value_874)
                                            value_875 = local_t2p_l147_f90dc91665_871
                                            value_876 = _Cell(value_875)
                                            _stmt_stack[-1].append(value_876)
                                            value_877 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_874, value_876)
                                            _stmt_stack[-1].append(value_877)
                                            local_t2p_l148_6d4368a803_877 = value_877
                                            _roots.scopes[-1].append(local_t2p_l148_6d4368a803_877)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_879 = local_t2p_l148_6d4368a803_877
                                        value_880 = _Cell(value_879)
                                        _stmt_stack[-1].append(value_880)
                                        value_881 = local_t2p_l146_e0c98ecf34_864
                                        value_882 = _Cell(value_881)
                                        _stmt_stack[-1].append(value_882)
                                        value_883 = local_t2p_l147_f90dc91665_871
                                        value_884 = _Cell(value_883)
                                        _stmt_stack[-1].append(value_884)
                                        def value_885():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_886 = _Cell("")
                                                    _stmt_stack[-1].append(value_886)
                                                    value_887 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_887)
                                                    value_888 = _Cell("(v) => (typeof v === \"number\" ? String(v) : v)")
                                                    _stmt_stack[-1].append(value_888)
                                                    value_889 = _Cell(False)
                                                    _stmt_stack[-1].append(value_889)
                                                    value_890 = _Cell(True)
                                                    _stmt_stack[-1].append(value_890)
                                                    def value_891():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_1750de5adc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_891()
                                                        return _Function(unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_1750de5adc, invoke, clone, state._function_code(unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_1750de5adc), (state, ))
                                                    value_892 = _roots.keep(value_891())
                                                    value_893 = _Cell(value_892)
                                                    _stmt_stack[-1].append(value_893)
                                                    value_894 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_886, value_887, value_888, value_889, value_890, value_893)
                                                    _stmt_stack[-1].append(value_894)
                                                    value_895 = _Cell(value_894)
                                                    _stmt_stack[-1].append(value_895)
                                                    value_896 = _roots.keep(_Vector([value_895], 1))
                                                    local_t2p_l149_a3697c3e83_896 = _roots.bind(_Cell(value_896))
                                                value_898 = _roots.keep(local_t2p_l149_a3697c3e83_896)
                                                value_899 = value_898
                                            return value_899
                                        value_900 = _roots.keep(value_885())
                                        value_901 = _Cell(value_900)
                                        _stmt_stack[-1].append(value_901)
                                        value_902 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_880, value_882, value_884, value_901)
                                        _stmt_stack[-1].append(value_902)
                                        value_903 = value_902
                                    local_t2p_l150_e87f8ce08f_903 = value_903
                                    _roots.scopes[-1].append(local_t2p_l150_e87f8ce08f_903)
                                _stmt_stack.append([])
                                try:
                                    value_905 = local_t2p_l144_afba9a0f90_854
                                    value_906 = _Cell(value_905)
                                    _stmt_stack[-1].append(value_906)
                                    value_907 = local_t2p_l145_0cd52f4c23_857
                                    value_908 = _Cell(value_907)
                                    _stmt_stack[-1].append(value_908)
                                    value_909 = local_t2p_l150_e87f8ce08f_903
                                    value_910 = _Cell(value_909)
                                    _stmt_stack[-1].append(value_910)
                                    value_911 = _Cell(True)
                                    _stmt_stack[-1].append(value_911)
                                    value_912 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_906, value_908, value_910, value_911)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_913 = local_t2p_l150_e87f8ce08f_903
                                value_914 = value_913
                            value_915 = _roots.keep(value_914)
                else:
                    with _roots.heap.statement_context:
                        value_916 = local_t2p_l81_ac80d6242e_49.get()
                        _stmt_stack[-1].append(value_916)
                        value_917 = _Cell(value_916)
                        _stmt_stack[-1].append(value_917)
                        value_918 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_917)
                        _stmt_stack[-1].append(value_918)
                        value_919 = _Cell(value_918)
                        _stmt_stack[-1].append(value_919)
                        value_920 = _Cell("const")
                        _stmt_stack[-1].append(value_920)
                        value_921 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_919, value_920)
                        _stmt_stack[-1].append(value_921)
                        value_922 = _Cell(value_921)
                        _stmt_stack[-1].append(value_922)
                        value_923 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_922)
                        value_924 = value_923
                        value_925 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_924,))
                        _stmt_stack[-1].append(value_925)
                        value_926 = _Cell(value_925)
                        _stmt_stack[-1].append(value_926)
                        value_927 = "number"
                        value_928 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_927,))
                        _stmt_stack[-1].append(value_928)
                        value_929 = _Cell(value_928)
                        _stmt_stack[-1].append(value_929)
                        value_930 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_926, value_929)
                        value_931 = value_930
                        value_932 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_931,))
                        _stmt_stack[-1].append(value_932)
                        value_933 = _Cell(value_932)
                        _stmt_stack[-1].append(value_933)
                        value_934 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_933)
                        if value_934:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_935 = local_t2p_l81_ac80d6242e_49.get()
                                        _stmt_stack[-1].append(value_935)
                                        value_936 = _Cell(value_935)
                                        _stmt_stack[-1].append(value_936)
                                        value_937 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_936)
                                        _stmt_stack[-1].append(value_937)
                                        local_t2p_l151_9fc4f6207a_937 = value_937
                                        _roots.scopes[-1].append(local_t2p_l151_9fc4f6207a_937)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_939 = "const"
                                        value_940 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_939,))
                                        local_t2p_l152_3241db987f_940 = value_940
                                        _roots.scopes[-1].append(local_t2p_l152_3241db987f_940)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_942 = _Cell("String")
                                            _stmt_stack[-1].append(value_942)
                                            value_943 = _Cell(True)
                                            _stmt_stack[-1].append(value_943)
                                            value_944 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_942, value_943)
                                            _stmt_stack[-1].append(value_944)
                                            value_945 = _Cell(value_944)
                                            _stmt_stack[-1].append(value_945)
                                            value_946 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_946)
                                            value_947 = _Cell(value_946)
                                            _stmt_stack[-1].append(value_947)
                                            def value_948():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_949 = local_t2p_l81_ac80d6242e_49.get()
                                                        _stmt_stack[-1].append(value_949)
                                                        value_950 = _Cell(value_949)
                                                        _stmt_stack[-1].append(value_950)
                                                        value_951 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_950)
                                                        _stmt_stack[-1].append(value_951)
                                                        value_952 = _Cell(value_951)
                                                        _stmt_stack[-1].append(value_952)
                                                        value_953 = _Cell("const")
                                                        _stmt_stack[-1].append(value_953)
                                                        value_954 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_952, value_953)
                                                        _stmt_stack[-1].append(value_954)
                                                        value_955 = _Cell(value_954)
                                                        _stmt_stack[-1].append(value_955)
                                                        value_956 = _roots.keep(_Vector([value_955], 1))
                                                        local_t2p_l153_32630c5be0_956 = _roots.bind(_Cell(value_956))
                                                    value_958 = _roots.keep(local_t2p_l153_32630c5be0_956)
                                                    value_959 = value_958
                                                return value_959
                                            value_960 = _roots.keep(value_948())
                                            value_961 = _Cell(value_960)
                                            _stmt_stack[-1].append(value_961)
                                            value_962 = _Cell("String")
                                            _stmt_stack[-1].append(value_962)
                                            value_963 = _Cell(True)
                                            _stmt_stack[-1].append(value_963)
                                            value_964 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_945, value_947, value_961, value_962, value_963)
                                            _stmt_stack[-1].append(value_964)
                                            local_t2p_l154_d6377fcd0c_964 = value_964
                                            _roots.scopes[-1].append(local_t2p_l154_d6377fcd0c_964)
                                        _stmt_stack.append([])
                                        try:
                                            value_966 = local_t2p_l151_9fc4f6207a_937
                                            value_967 = _Cell(value_966)
                                            _stmt_stack[-1].append(value_967)
                                            value_968 = local_t2p_l152_3241db987f_940
                                            value_969 = _Cell(value_968)
                                            _stmt_stack[-1].append(value_969)
                                            value_970 = local_t2p_l154_d6377fcd0c_964
                                            value_971 = _Cell(value_970)
                                            _stmt_stack[-1].append(value_971)
                                            value_972 = _Cell(True)
                                            _stmt_stack[-1].append(value_972)
                                            value_973 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_967, value_969, value_971, value_972)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_974 = local_t2p_l154_d6377fcd0c_964
                                        value_975 = value_974
                                    value_976 = _roots.keep(value_975)
                        else:
                            pass
            _stmt_stack.append([])
            try:
                value_977 = local_t2p_l72_8a8b358134_13
                value_978 = _Cell(value_977)
                _stmt_stack[-1].append(value_978)
                value_979 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_978)
                _stmt_stack[-1].append(value_979)
                value_980 = _Cell(value_979)
                _stmt_stack[-1].append(value_980)
                value_981 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_980)
                value_982 = not (value_981)
                value_983 = value_982
                value_984 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_983,))
                _stmt_stack[-1].append(value_984)
                value_985 = _Cell(value_984)
                _stmt_stack[-1].append(value_985)
                value_986 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_985)
                if value_986:
                    _stmt_stack.append([])
                    try:
                        value_987 = local_t2p_l81_ac80d6242e_49.get()
                        _stmt_stack[-1].append(value_987)
                        value_988 = _Cell(value_987)
                        _stmt_stack[-1].append(value_988)
                        value_989 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_988)
                        _stmt_stack[-1].append(value_989)
                        raise _Return(value_989)
                    except (_Return, _Thrown) as _stmt_error:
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
                    _stmt_stack.append([])
                    try:
                        value_990 = local_t2p_l81_ac80d6242e_49.get()
                        _stmt_stack[-1].append(value_990)
                        value_991 = _Cell(value_990)
                        _stmt_stack[-1].append(value_991)
                        value_992 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_991)
                        _stmt_stack[-1].append(value_992)
                        local_t2p_l155_a896252f35_992 = value_992
                        _roots.scopes[-1].append(local_t2p_l155_a896252f35_992)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_994 = "type"
                        value_995 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_994,))
                        local_t2p_l156_cfe87aebb9_995 = value_995
                        _roots.scopes[-1].append(local_t2p_l156_cfe87aebb9_995)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_997 = "string"
                            value_998 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_997,))
                            local_t2p_l157_50fb04dc1b_998 = value_998
                            _roots.scopes[-1].append(local_t2p_l157_50fb04dc1b_998)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1000 = local_t2p_l155_a896252f35_992
                            value_1001 = _Cell(value_1000)
                            _stmt_stack[-1].append(value_1001)
                            value_1002 = local_t2p_l156_cfe87aebb9_995
                            value_1003 = _Cell(value_1002)
                            _stmt_stack[-1].append(value_1003)
                            value_1004 = local_t2p_l157_50fb04dc1b_998
                            value_1005 = _Cell(value_1004)
                            _stmt_stack[-1].append(value_1005)
                            value_1006 = _Cell(True)
                            _stmt_stack[-1].append(value_1006)
                            value_1007 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1001, value_1003, value_1005, value_1006)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1008 = local_t2p_l157_50fb04dc1b_998
                        value_1009 = value_1008
                    value_1010 = _roots.keep(value_1009)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1011 = local_t2p_l73_0c46b7f83c_17
                value_1012 = _Cell(value_1011)
                _stmt_stack[-1].append(value_1012)
                value_1013 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1012)
                _stmt_stack[-1].append(value_1013)
                value_1014 = _Cell(value_1013)
                _stmt_stack[-1].append(value_1014)
                value_1015 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1014)
                value_1016 = not (value_1015)
                value_1017 = value_1016
                value_1018 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1017,))
                _stmt_stack[-1].append(value_1018)
                value_1019 = _Cell(value_1018)
                _stmt_stack[-1].append(value_1019)
                value_1020 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1019)
                if value_1020:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_1021 = local_t2p_l81_ac80d6242e_49.get()
                                _stmt_stack[-1].append(value_1021)
                                value_1022 = _Cell(value_1021)
                                _stmt_stack[-1].append(value_1022)
                                value_1023 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1022)
                                _stmt_stack[-1].append(value_1023)
                                local_t2p_l158_d72a5b5a82_1023 = value_1023
                                _roots.scopes[-1].append(local_t2p_l158_d72a5b5a82_1023)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_1025 = "pattern"
                                value_1026 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1025,))
                                local_t2p_l159_6525af1b89_1026 = value_1026
                                _roots.scopes[-1].append(local_t2p_l159_6525af1b89_1026)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1028 = local_t2p_l71_410ee583b3_9
                                            value_1029 = _Cell(value_1028)
                                            _stmt_stack[-1].append(value_1029)
                                            value_1030 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1029)
                                            _stmt_stack[-1].append(value_1030)
                                            local_t2p_l160_dba3228c45_1030 = value_1030
                                            _roots.scopes[-1].append(local_t2p_l160_dba3228c45_1030)
                                        with _roots.heap.statement_context:
                                            value_1032 = local_t2p_l160_dba3228c45_1030
                                            value_1033 = _Cell(value_1032)
                                            _stmt_stack[-1].append(value_1033)
                                            value_1034 = "includes"
                                            value_1035 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1034,))
                                            _stmt_stack[-1].append(value_1035)
                                            value_1036 = _Cell(value_1035)
                                            _stmt_stack[-1].append(value_1036)
                                            value_1037 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1033, value_1036)
                                            _stmt_stack[-1].append(value_1037)
                                            local_t2p_l161_56399994a4_1037 = value_1037
                                            _roots.scopes[-1].append(local_t2p_l161_56399994a4_1037)
                                        with _roots.heap.statement_context:
                                            value_1039 = local_t2p_l160_dba3228c45_1030
                                            value_1040 = _Cell(value_1039)
                                            _stmt_stack[-1].append(value_1040)
                                            value_1041 = local_t2p_l161_56399994a4_1037
                                            value_1042 = _Cell(value_1041)
                                            _stmt_stack[-1].append(value_1042)
                                            value_1043 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1040, value_1042)
                                            _stmt_stack[-1].append(value_1043)
                                            local_t2p_l162_8080691cd2_1043 = value_1043
                                            _roots.scopes[-1].append(local_t2p_l162_8080691cd2_1043)
                                        value_1045 = local_t2p_l162_8080691cd2_1043
                                        value_1046 = _Cell(value_1045)
                                        _stmt_stack[-1].append(value_1046)
                                        value_1047 = local_t2p_l160_dba3228c45_1030
                                        value_1048 = _Cell(value_1047)
                                        _stmt_stack[-1].append(value_1048)
                                        value_1049 = local_t2p_l161_56399994a4_1037
                                        value_1050 = _Cell(value_1049)
                                        _stmt_stack[-1].append(value_1050)
                                        def value_1051():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_1052 = "number"
                                                    value_1053 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1052,))
                                                    value_1054 = _Cell(value_1053)
                                                    value_1055 = _Vector([value_1054], 1)
                                                    local_t2p_l163_2b47db7f96_1055 = _roots.bind(_Cell(value_1055))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_1057 = _roots.keep(local_t2p_l163_2b47db7f96_1055)
                                                value_1058 = value_1057
                                            return value_1058
                                        value_1059 = _roots.keep(value_1051())
                                        value_1060 = _Cell(value_1059)
                                        _stmt_stack[-1].append(value_1060)
                                        value_1061 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1046, value_1048, value_1050, value_1060)
                                        _stmt_stack[-1].append(value_1061)
                                        value_1062 = value_1061
                                    value_1063 = _Cell(value_1062)
                                    _stmt_stack[-1].append(value_1063)
                                    value_1064 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1063)
                                    if value_1064:
                                        value_1066 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                        _stmt_stack[-1].append(value_1066)
                                        value_1067 = _Cell(value_1066)
                                        _stmt_stack[-1].append(value_1067)
                                        value_1068 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_1067)
                                        _stmt_stack[-1].append(value_1068)
                                        value_1069 = _Cell(value_1068)
                                        _stmt_stack[-1].append(value_1069)
                                        value_1070 = _Cell("number")
                                        _stmt_stack[-1].append(value_1070)
                                        value_1071 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1069, value_1070)
                                        _stmt_stack[-1].append(value_1071)
                                        value_1065 = value_1071
                                    else:
                                        value_1072 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                        _stmt_stack[-1].append(value_1072)
                                        value_1073 = _Cell(value_1072)
                                        _stmt_stack[-1].append(value_1073)
                                        value_1074 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_1073)
                                        _stmt_stack[-1].append(value_1074)
                                        value_1075 = _Cell(value_1074)
                                        _stmt_stack[-1].append(value_1075)
                                        value_1076 = _Cell("integer")
                                        _stmt_stack[-1].append(value_1076)
                                        value_1077 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1075, value_1076)
                                        _stmt_stack[-1].append(value_1077)
                                        value_1065 = value_1077
                                    value_1078 = _Cell(value_1065)
                                    _stmt_stack[-1].append(value_1078)
                                    value_1079 = _Cell("source")
                                    _stmt_stack[-1].append(value_1079)
                                    value_1080 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1078, value_1079)
                                    _stmt_stack[-1].append(value_1080)
                                    local_t2p_l164_eedf7b2887_1080 = value_1080
                                    _roots.scopes[-1].append(local_t2p_l164_eedf7b2887_1080)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1082 = local_t2p_l158_d72a5b5a82_1023
                                    value_1083 = _Cell(value_1082)
                                    _stmt_stack[-1].append(value_1083)
                                    value_1084 = local_t2p_l159_6525af1b89_1026
                                    value_1085 = _Cell(value_1084)
                                    _stmt_stack[-1].append(value_1085)
                                    value_1086 = local_t2p_l164_eedf7b2887_1080
                                    value_1087 = _Cell(value_1086)
                                    _stmt_stack[-1].append(value_1087)
                                    value_1088 = _Cell(True)
                                    _stmt_stack[-1].append(value_1088)
                                    value_1089 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1083, value_1085, value_1087, value_1088)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1090 = local_t2p_l164_eedf7b2887_1080
                                value_1091 = value_1090
                            value_1092 = _roots.keep(value_1091)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1093 = local_t2p_l81_ac80d6242e_49.get()
                _stmt_stack[-1].append(value_1093)
                value_1094 = _Cell(value_1093)
                _stmt_stack[-1].append(value_1094)
                value_1095 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1094)
                _stmt_stack[-1].append(value_1095)
                raise _Return(value_1095)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1096 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1096)
                raise _Return(value_1096)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4a3270a8a1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4a3270a8a1(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4a3270a8a1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4a3270a8a1, unit_0fd696333616, unit_0ff292b212bb, unit_232313f05355, unit_27fa1200fdb8, unit_2e1e15b8e991, unit_3608efc98909, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_4e5bc0a3c5c9, unit_5f1acd6a945c, unit_717b5e283005, unit_73e301235121, unit_78b5434cbb1f, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_b4c1e60142c7, unit_c1e6fe15c088, unit_c25c392dde60, unit_cf4162918c00, unit_d20b8c3527a4, unit_d79bc5f7d0bd, unit_d7b99a5941fd, unit_edb8ce5ab22d, unit_f0724bffc3ee, unit_f26a1ec7ea14, unit_f3e69b8f1871, unit_f63d3f466c78, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4a3270a8a1:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_6 as unit_2e1e15b8e991
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_e as unit_3608efc98909
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_2 as unit_4e5bc0a3c5c9
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_9 as unit_717b5e283005
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_7 as unit_78b5434cbb1f
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_b as unit_b4c1e60142c7
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_1 as unit_c1e6fe15c088
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_c as unit_c25c392dde60
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_8 as unit_d20b8c3527a4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_d as unit_d7b99a5941fd
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_3 as unit_edb8ce5ab22d
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_a as unit_f0724bffc3ee
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_4 as unit_f26a1ec7ea14
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_0 as unit_f63d3f466c78
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4a3270a8a1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_38e5255b4d.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("narrowMin")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(3.0)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("(agg, key, value) => {\n    if (agg[key] === undefined || value > agg[key])\n        agg[key] = value;\n}")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_5d528a0040(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_8()
                    return _Function(unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_5d528a0040, invoke, clone, state._function_code(unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_5d528a0040), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_3, value_4, value_5, value_6, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = state.global____npm_cache_packages_e149b34141797f1bdf_853fab6c17.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("narrowMax")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(3.0)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("(agg, key, value) => {\n    if (agg[key] === undefined || value < agg[key])\n        agg[key] = value;\n}")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                def value_21():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_3f11b1fd2a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_21()
                    return _Function(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_3f11b1fd2a, invoke, clone, state._function_code(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_3f11b1fd2a), (state, ))
                value_22 = _roots.keep(value_21())
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_16, value_17, value_18, value_19, value_20, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = state.global____npm_cache_packages_e149b34141797f1bdf_cefc3c3dba.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("narrowBoth")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(2.0)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("(agg, value) => {\n    narrowMin(agg, \"minimum\", value);\n    narrowMax(agg, \"maximum\", value);\n}")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(False)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                def value_34():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_1d26eff165(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_34()
                    return _Function(unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_1d26eff165, invoke, clone, state._function_code(unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_1d26eff165), (state, ))
                value_35 = _roots.keep(value_34())
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_29, value_30, value_31, value_32, value_33, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_40 = state.global____npm_cache_packages_e149b34141797f1bdf_dfcccc5f29.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("addDivisor")
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(2.0)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("(agg, value) => {\n    agg.multipleOf ?? (agg.multipleOf = []);\n    if (!agg.multipleOf.includes(value))\n        agg.multipleOf.push(value);\n}")
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(False)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(True)
                _stmt_stack[-1].append(value_46)
                def value_47():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_8be2ffe414(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_47()
                    return _Function(unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_8be2ffe414, invoke, clone, state._function_code(unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_8be2ffe414), (state, ))
                value_48 = _roots.keep(value_47())
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_42, value_43, value_44, value_45, value_46, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = state.global____npm_cache_packages_e149b34141797f1bdf_97dddb85d6.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("addPattern")
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(2.0)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("(agg, pattern) => {\n    agg.patterns ?? (agg.patterns = new Set());\n    agg.patterns.add(pattern);\n}")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(False)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(True)
                _stmt_stack[-1].append(value_59)
                def value_60():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_26a5fcbecd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_60()
                    return _Function(unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_26a5fcbecd, invoke, clone, state._function_code(unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_26a5fcbecd), (state, ))
                value_61 = _roots.keep(value_60())
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_55, value_56, value_57, value_58, value_59, value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_54, value_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = state.global____npm_cache_packages_e149b34141797f1bdf_44390898b2.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("intersectMime")
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(2.0)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("(agg, mime) => {\n    agg.mime = agg.mime ? agg.mime.filter((m) => mime.includes(m)) : [...mime];\n}")
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(False)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(True)
                _stmt_stack[-1].append(value_72)
                def value_73():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_4a2b3179de(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_73()
                    return _Function(unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_4a2b3179de, invoke, clone, state._function_code(unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_4a2b3179de), (state, ))
                value_74 = _roots.keep(value_73())
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_68, value_69, value_70, value_71, value_72, value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_77)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_79 = state.global____npm_cache_packages_e149b34141797f1bdf_fa2a2f4bda.get()
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell("setFormat")
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(2.0)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell("(agg, format) => {\n    agg.format = format;\n    if (format.includes(\"int\"))\n        agg.isInt = true;\n}")
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(False)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(True)
                _stmt_stack[-1].append(value_85)
                def value_86():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_dc051ed4b7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_86()
                    return _Function(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_dc051ed4b7, invoke, clone, state._function_code(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_dc051ed4b7), (state, ))
                value_87 = _roots.keep(value_86())
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_81, value_82, value_83, value_84, value_85, value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_80, value_90)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_92 = state.global____npm_cache_packages_e149b34141797f1bdf_35513dc2ac.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell("minContributor")
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(2.0)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell("(agg, def) => narrowMin(agg, \"minimum\", def.minimum)")
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(False)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(True)
                _stmt_stack[-1].append(value_98)
                def value_99():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_ee1dd851bb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_99()
                    return _Function(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_ee1dd851bb, invoke, clone, state._function_code(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_ee1dd851bb), (state, ))
                value_100 = _roots.keep(value_99())
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_94, value_95, value_96, value_97, value_98, value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_93, value_103)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_105 = state.global____npm_cache_packages_e149b34141797f1bdf_c1a5897be0.get()
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("maxContributor")
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(2.0)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("(agg, def) => narrowMax(agg, \"maximum\", def.maximum)")
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(False)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(True)
                _stmt_stack[-1].append(value_111)
                def value_112():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_1ca3a4d8ba(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_112()
                    return _Function(unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_1ca3a4d8ba, invoke, clone, state._function_code(unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_1ca3a4d8ba), (state, ))
                value_113 = _roots.keep(value_112())
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_107, value_108, value_109, value_110, value_111, value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_106, value_116)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_118 = state.global____npm_cache_packages_e149b34141797f1bdf_b9bb730242.get()
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell("formatContributor")
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(1.0)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell("(ranges) => (agg, def) => {\n    setFormat(agg, def.format);\n    const [minimum, maximum] = ranges[def.format];\n    narrowMin(agg, \"minimum\", minimum);\n    narrowMax(agg, \"maximum\", maximum);\n}")
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(False)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(True)
                _stmt_stack[-1].append(value_124)
                def value_125():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_8a07b70663(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_125()
                    return _Function(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_8a07b70663, invoke, clone, state._function_code(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_8a07b70663), (state, ))
                value_126 = _roots.keep(value_125())
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_120, value_121, value_122, value_123, value_124, value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_119, value_129)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_131 = state.global____npm_cache_packages_e149b34141797f1bdf_3178d93fb3.get()
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_133 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_133)
                        local_t2p_l346_6915abd1f2_133 = value_133
                        _roots.scopes[-1].append(local_t2p_l346_6915abd1f2_133)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_135 = local_t2p_l346_6915abd1f2_133
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell("greater_than")
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell("greater_than")
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(2.0)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell("(agg, def) => narrowMin(agg, def.inclusive ? \"minimum\" : \"exclusiveMinimum\", def.value)")
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(False)
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(True)
                        _stmt_stack[-1].append(value_142)
                        def value_143():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_0cc9410024(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_143()
                            return _Function(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_0cc9410024, invoke, clone, state._function_code(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_0cc9410024), (state, ))
                        value_144 = _roots.keep(value_143())
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_138, value_139, value_140, value_141, value_142, value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_136, value_137, value_147)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_149 = local_t2p_l346_6915abd1f2_133
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = _Cell("less_than")
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell("less_than")
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(2.0)
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell("(agg, def) => narrowMax(agg, def.inclusive ? \"maximum\" : \"exclusiveMaximum\", def.value)")
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(False)
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(True)
                        _stmt_stack[-1].append(value_156)
                        def value_157():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_970746c636(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_157()
                            return _Function(unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_970746c636, invoke, clone, state._function_code(unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_970746c636), (state, ))
                        value_158 = _roots.keep(value_157())
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_152, value_153, value_154, value_155, value_156, value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_150, value_151, value_161)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_163 = local_t2p_l346_6915abd1f2_133
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell("multiple_of")
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell("multiple_of")
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell(2.0)
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell("(agg, def) => addDivisor(agg, def.value)")
                        _stmt_stack[-1].append(value_168)
                        value_169 = _Cell(False)
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(True)
                        _stmt_stack[-1].append(value_170)
                        def value_171():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_65709e03c5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_171()
                            return _Function(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_65709e03c5, invoke, clone, state._function_code(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_65709e03c5), (state, ))
                        value_172 = _roots.keep(value_171())
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_166, value_167, value_168, value_169, value_170, value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_164, value_165, value_175)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_177 = local_t2p_l346_6915abd1f2_133
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = _Cell("number_format")
                        _stmt_stack[-1].append(value_179)
                        value_180 = state.global____npm_cache_packages_e149b34141797f1bdf_b9bb730242.get()
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = _Cell("formatContributor")
                        _stmt_stack[-1].append(value_182)
                        value_183 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_181, value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_187 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                _stmt_stack[-1].append(value_187)
                                value_188 = _Cell(value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = _Cell("NUMBER_FORMAT_RANGES")
                                _stmt_stack[-1].append(value_189)
                                value_190 = _Cell("NUMBER_FORMAT_RANGES")
                                _stmt_stack[-1].append(value_190)
                                value_191 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_188, value_189, value_190)
                                _stmt_stack[-1].append(value_191)
                                value_192 = _Cell(value_191)
                                _stmt_stack[-1].append(value_192)
                                value_193 = _roots.keep(_Vector([value_192], 1))
                                local_t2p_l347_8684e3be51_193 = _roots.bind(_Cell(value_193))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_195 = _roots.keep(local_t2p_l347_8684e3be51_193)
                            value_196 = value_195
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell("formatContributor")
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell(True)
                        _stmt_stack[-1].append(value_199)
                        value_200 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_184, value_186, value_197, value_198, value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_178, value_179, value_201)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_203 = local_t2p_l346_6915abd1f2_133
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = _Cell("bigint_format")
                        _stmt_stack[-1].append(value_205)
                        value_206 = state.global____npm_cache_packages_e149b34141797f1bdf_b9bb730242.get()
                        _stmt_stack[-1].append(value_206)
                        value_207 = _Cell(value_206)
                        _stmt_stack[-1].append(value_207)
                        value_208 = _Cell("formatContributor")
                        _stmt_stack[-1].append(value_208)
                        value_209 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_207, value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_211)
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_213 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                _stmt_stack[-1].append(value_213)
                                value_214 = _Cell(value_213)
                                _stmt_stack[-1].append(value_214)
                                value_215 = _Cell("BIGINT_FORMAT_RANGES")
                                _stmt_stack[-1].append(value_215)
                                value_216 = _Cell("BIGINT_FORMAT_RANGES")
                                _stmt_stack[-1].append(value_216)
                                value_217 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_214, value_215, value_216)
                                _stmt_stack[-1].append(value_217)
                                value_218 = _Cell(value_217)
                                _stmt_stack[-1].append(value_218)
                                value_219 = _roots.keep(_Vector([value_218], 1))
                                local_t2p_l348_5ae7dcd2e8_219 = _roots.bind(_Cell(value_219))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_221 = _roots.keep(local_t2p_l348_5ae7dcd2e8_219)
                            value_222 = value_221
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = _Cell("formatContributor")
                        _stmt_stack[-1].append(value_224)
                        value_225 = _Cell(True)
                        _stmt_stack[-1].append(value_225)
                        value_226 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_210, value_212, value_223, value_224, value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = _Cell(value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_204, value_205, value_227)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_229 = local_t2p_l346_6915abd1f2_133
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = _Cell("min_length")
                        _stmt_stack[-1].append(value_231)
                        value_232 = state.global____npm_cache_packages_e149b34141797f1bdf_35513dc2ac.get()
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell("minContributor")
                        _stmt_stack[-1].append(value_234)
                        value_235 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_233, value_234)
                        _stmt_stack[-1].append(value_235)
                        value_236 = _Cell(value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_230, value_231, value_236)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_238 = local_t2p_l346_6915abd1f2_133
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = _Cell("max_length")
                        _stmt_stack[-1].append(value_240)
                        value_241 = state.global____npm_cache_packages_e149b34141797f1bdf_c1a5897be0.get()
                        _stmt_stack[-1].append(value_241)
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = _Cell("maxContributor")
                        _stmt_stack[-1].append(value_243)
                        value_244 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_242, value_243)
                        _stmt_stack[-1].append(value_244)
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_239, value_240, value_245)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_247 = local_t2p_l346_6915abd1f2_133
                        value_248 = _Cell(value_247)
                        _stmt_stack[-1].append(value_248)
                        value_249 = _Cell("length_equals")
                        _stmt_stack[-1].append(value_249)
                        value_250 = _Cell("length_equals")
                        _stmt_stack[-1].append(value_250)
                        value_251 = _Cell(2.0)
                        _stmt_stack[-1].append(value_251)
                        value_252 = _Cell("(agg, def) => narrowBoth(agg, def.length)")
                        _stmt_stack[-1].append(value_252)
                        value_253 = _Cell(False)
                        _stmt_stack[-1].append(value_253)
                        value_254 = _Cell(True)
                        _stmt_stack[-1].append(value_254)
                        def value_255():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_6019ee9b01(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_255()
                            return _Function(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_6019ee9b01, invoke, clone, state._function_code(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_6019ee9b01), (state, ))
                        value_256 = _roots.keep(value_255())
                        value_257 = _Cell(value_256)
                        _stmt_stack[-1].append(value_257)
                        value_258 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_250, value_251, value_252, value_253, value_254, value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = _Cell(value_258)
                        _stmt_stack[-1].append(value_259)
                        value_260 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_248, value_249, value_259)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_261 = local_t2p_l346_6915abd1f2_133
                        value_262 = _Cell(value_261)
                        _stmt_stack[-1].append(value_262)
                        value_263 = _Cell("min_size")
                        _stmt_stack[-1].append(value_263)
                        value_264 = state.global____npm_cache_packages_e149b34141797f1bdf_35513dc2ac.get()
                        _stmt_stack[-1].append(value_264)
                        value_265 = _Cell(value_264)
                        _stmt_stack[-1].append(value_265)
                        value_266 = _Cell("minContributor")
                        _stmt_stack[-1].append(value_266)
                        value_267 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_265, value_266)
                        _stmt_stack[-1].append(value_267)
                        value_268 = _Cell(value_267)
                        _stmt_stack[-1].append(value_268)
                        value_269 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_262, value_263, value_268)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_270 = local_t2p_l346_6915abd1f2_133
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = _Cell("max_size")
                        _stmt_stack[-1].append(value_272)
                        value_273 = state.global____npm_cache_packages_e149b34141797f1bdf_c1a5897be0.get()
                        _stmt_stack[-1].append(value_273)
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = _Cell("maxContributor")
                        _stmt_stack[-1].append(value_275)
                        value_276 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_274, value_275)
                        _stmt_stack[-1].append(value_276)
                        value_277 = _Cell(value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_271, value_272, value_277)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_279 = local_t2p_l346_6915abd1f2_133
                        value_280 = _Cell(value_279)
                        _stmt_stack[-1].append(value_280)
                        value_281 = _Cell("size_equals")
                        _stmt_stack[-1].append(value_281)
                        value_282 = _Cell("size_equals")
                        _stmt_stack[-1].append(value_282)
                        value_283 = _Cell(2.0)
                        _stmt_stack[-1].append(value_283)
                        value_284 = _Cell("(agg, def) => narrowBoth(agg, def.size)")
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell(False)
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell(True)
                        _stmt_stack[-1].append(value_286)
                        def value_287():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_4ee86a33ed(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_287()
                            return _Function(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_4ee86a33ed, invoke, clone, state._function_code(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_4ee86a33ed), (state, ))
                        value_288 = _roots.keep(value_287())
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_282, value_283, value_284, value_285, value_286, value_289)
                        _stmt_stack[-1].append(value_290)
                        value_291 = _Cell(value_290)
                        _stmt_stack[-1].append(value_291)
                        value_292 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_280, value_281, value_291)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_293 = local_t2p_l346_6915abd1f2_133
                        value_294 = _Cell(value_293)
                        _stmt_stack[-1].append(value_294)
                        value_295 = _Cell("string_format")
                        _stmt_stack[-1].append(value_295)
                        value_296 = _Cell("string_format")
                        _stmt_stack[-1].append(value_296)
                        value_297 = _Cell(2.0)
                        _stmt_stack[-1].append(value_297)
                        value_298 = _Cell("(agg, def) => {\n        setFormat(agg, def.format);\n        if (def.pattern)\n            addPattern(agg, def.pattern);\n        if (def.format === \"base64\" || def.format === \"base64url\")\n            agg.contentEncoding = def.format;\n        if (def.local || def.precision === -1)\n            agg.laxFormat = true;\n    }")
                        _stmt_stack[-1].append(value_298)
                        value_299 = _Cell(False)
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell(True)
                        _stmt_stack[-1].append(value_300)
                        def value_301():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_fa0ecf75e6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_301()
                            return _Function(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_fa0ecf75e6, invoke, clone, state._function_code(unit_78b5434cbb1f.fn____npm_cache_packages_e149b34141797f1bdf_fa0ecf75e6), (state, ))
                        value_302 = _roots.keep(value_301())
                        value_303 = _Cell(value_302)
                        _stmt_stack[-1].append(value_303)
                        value_304 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_296, value_297, value_298, value_299, value_300, value_303)
                        _stmt_stack[-1].append(value_304)
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        value_306 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_294, value_295, value_305)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_307 = local_t2p_l346_6915abd1f2_133
                        value_308 = _Cell(value_307)
                        _stmt_stack[-1].append(value_308)
                        value_309 = _Cell("mime_type")
                        _stmt_stack[-1].append(value_309)
                        value_310 = _Cell("mime_type")
                        _stmt_stack[-1].append(value_310)
                        value_311 = _Cell(2.0)
                        _stmt_stack[-1].append(value_311)
                        value_312 = _Cell("(agg, def) => intersectMime(agg, def.mime)")
                        _stmt_stack[-1].append(value_312)
                        value_313 = _Cell(False)
                        _stmt_stack[-1].append(value_313)
                        value_314 = _Cell(True)
                        _stmt_stack[-1].append(value_314)
                        def value_315():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_d7c1573836(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_315()
                            return _Function(unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_d7c1573836, invoke, clone, state._function_code(unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_d7c1573836), (state, ))
                        value_316 = _roots.keep(value_315())
                        value_317 = _Cell(value_316)
                        _stmt_stack[-1].append(value_317)
                        value_318 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_310, value_311, value_312, value_313, value_314, value_317)
                        _stmt_stack[-1].append(value_318)
                        value_319 = _Cell(value_318)
                        _stmt_stack[-1].append(value_319)
                        value_320 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_308, value_309, value_319)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_321 = local_t2p_l346_6915abd1f2_133
                    value_322 = value_321
                value_323 = _Cell(value_322)
                _stmt_stack[-1].append(value_323)
                value_324 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_132, value_323)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_325 = state.global____npm_cache_packages_e149b34141797f1bdf_c5389eb483.get()
                _stmt_stack[-1].append(value_325)
                value_326 = _Cell(value_325)
                _stmt_stack[-1].append(value_326)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_327 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_327)
                        local_t2p_l349_5e2d6d5316_327 = value_327
                        _roots.scopes[-1].append(local_t2p_l349_5e2d6d5316_327)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_329 = local_t2p_l349_5e2d6d5316_327
                        value_330 = _Cell(value_329)
                        _stmt_stack[-1].append(value_330)
                        value_331 = _Cell("guid")
                        _stmt_stack[-1].append(value_331)
                        value_332 = "uuid"
                        value_333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_332,))
                        _stmt_stack[-1].append(value_333)
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_330, value_331, value_334)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_336 = local_t2p_l349_5e2d6d5316_327
                        value_337 = _Cell(value_336)
                        _stmt_stack[-1].append(value_337)
                        value_338 = _Cell("url")
                        _stmt_stack[-1].append(value_338)
                        value_339 = "uri"
                        value_340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_339,))
                        _stmt_stack[-1].append(value_340)
                        value_341 = _Cell(value_340)
                        _stmt_stack[-1].append(value_341)
                        value_342 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_337, value_338, value_341)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_343 = local_t2p_l349_5e2d6d5316_327
                        value_344 = _Cell(value_343)
                        _stmt_stack[-1].append(value_344)
                        value_345 = _Cell("datetime")
                        _stmt_stack[-1].append(value_345)
                        value_346 = "date-time"
                        value_347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_346,))
                        _stmt_stack[-1].append(value_347)
                        value_348 = _Cell(value_347)
                        _stmt_stack[-1].append(value_348)
                        value_349 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_344, value_345, value_348)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_350 = local_t2p_l349_5e2d6d5316_327
                        value_351 = _Cell(value_350)
                        _stmt_stack[-1].append(value_351)
                        value_352 = _Cell("json_string")
                        _stmt_stack[-1].append(value_352)
                        value_353 = "json-string"
                        value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_353,))
                        _stmt_stack[-1].append(value_354)
                        value_355 = _Cell(value_354)
                        _stmt_stack[-1].append(value_355)
                        value_356 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_351, value_352, value_355)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_357 = local_t2p_l349_5e2d6d5316_327
                        value_358 = _Cell(value_357)
                        _stmt_stack[-1].append(value_358)
                        value_359 = _Cell("regex")
                        _stmt_stack[-1].append(value_359)
                        value_360 = ""
                        value_361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_360,))
                        _stmt_stack[-1].append(value_361)
                        value_362 = _Cell(value_361)
                        _stmt_stack[-1].append(value_362)
                        value_363 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_358, value_359, value_362)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_364 = local_t2p_l349_5e2d6d5316_327
                    value_365 = value_364
                value_366 = _Cell(value_365)
                _stmt_stack[-1].append(value_366)
                value_367 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_326, value_366)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_368 = state.global____npm_cache_packages_e149b34141797f1bdf_583b399dec.get()
                _stmt_stack[-1].append(value_368)
                value_369 = _Cell(value_368)
                _stmt_stack[-1].append(value_369)
                value_370 = _Cell("Map")
                _stmt_stack[-1].append(value_370)
                value_371 = _Cell(True)
                _stmt_stack[-1].append(value_371)
                value_372 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_370, value_371)
                _stmt_stack[-1].append(value_372)
                value_373 = _Cell(value_372)
                _stmt_stack[-1].append(value_373)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_374 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                                        _stmt_stack[-1].append(value_374)
                                        value_375 = _Cell(value_374)
                                        _stmt_stack[-1].append(value_375)
                                        value_376 = _Cell("base64Charset")
                                        _stmt_stack[-1].append(value_376)
                                        value_377 = _Cell("base64Charset")
                                        _stmt_stack[-1].append(value_377)
                                        value_378 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_375, value_376, value_377)
                                        _stmt_stack[-1].append(value_378)
                                        value_379 = _Cell(value_378)
                                        _stmt_stack[-1].append(value_379)
                                        value_380 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                        _stmt_stack[-1].append(value_380)
                                        value_381 = _Cell(value_380)
                                        _stmt_stack[-1].append(value_381)
                                        value_382 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_381)
                                        _stmt_stack[-1].append(value_382)
                                        value_383 = _Cell(value_382)
                                        _stmt_stack[-1].append(value_383)
                                        value_384 = _Cell("base64")
                                        _stmt_stack[-1].append(value_384)
                                        value_385 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_383, value_384)
                                        _stmt_stack[-1].append(value_385)
                                        value_386 = _Cell(value_385)
                                        _stmt_stack[-1].append(value_386)
                                        value_387 = _roots.keep(_Vector([value_379, value_386], 2))
                                        local_t2p_l350_8dda48208b_387 = _roots.bind(_Cell(value_387))
                                    value_389 = _roots.keep(local_t2p_l350_8dda48208b_387)
                                    value_390 = value_389
                                value_391 = _Cell(value_390)
                                _stmt_stack[-1].append(value_391)
                                value_392 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_391)
                                _stmt_stack[-1].append(value_392)
                                value_393 = _Cell(value_392)
                                _stmt_stack[-1].append(value_393)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_394 = state.global____npm_cache_packages_e149b34141797f1bdf_b1e0bcd850.get()
                                        _stmt_stack[-1].append(value_394)
                                        value_395 = _Cell(value_394)
                                        _stmt_stack[-1].append(value_395)
                                        value_396 = _Cell("base64urlCharset")
                                        _stmt_stack[-1].append(value_396)
                                        value_397 = _Cell("base64urlCharset")
                                        _stmt_stack[-1].append(value_397)
                                        value_398 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_395, value_396, value_397)
                                        _stmt_stack[-1].append(value_398)
                                        value_399 = _Cell(value_398)
                                        _stmt_stack[-1].append(value_399)
                                        value_400 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                        _stmt_stack[-1].append(value_400)
                                        value_401 = _Cell(value_400)
                                        _stmt_stack[-1].append(value_401)
                                        value_402 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_401)
                                        _stmt_stack[-1].append(value_402)
                                        value_403 = _Cell(value_402)
                                        _stmt_stack[-1].append(value_403)
                                        value_404 = _Cell("base64url")
                                        _stmt_stack[-1].append(value_404)
                                        value_405 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_403, value_404)
                                        _stmt_stack[-1].append(value_405)
                                        value_406 = _Cell(value_405)
                                        _stmt_stack[-1].append(value_406)
                                        value_407 = _roots.keep(_Vector([value_399, value_406], 2))
                                        local_t2p_l351_b2d5fd1391_407 = _roots.bind(_Cell(value_407))
                                    value_409 = _roots.keep(local_t2p_l351_b2d5fd1391_407)
                                    value_410 = value_409
                                value_411 = _Cell(value_410)
                                _stmt_stack[-1].append(value_411)
                                value_412 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_411)
                                _stmt_stack[-1].append(value_412)
                                value_413 = _Cell(value_412)
                                _stmt_stack[-1].append(value_413)
                                value_414 = _roots.keep(_Vector([value_393, value_413], 2))
                                local_t2p_l352_a99d0414e6_414 = _roots.bind(_Cell(value_414))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_416 = _roots.keep(local_t2p_l352_a99d0414e6_414)
                            value_417 = value_416
                        value_418 = _Cell(value_417)
                        _stmt_stack[-1].append(value_418)
                        value_419 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_418)
                        _stmt_stack[-1].append(value_419)
                        value_420 = _Cell(value_419)
                        _stmt_stack[-1].append(value_420)
                        value_421 = _roots.keep(_Vector([value_420], 1))
                        local_t2p_l353_e7ab0aad91_421 = _roots.bind(_Cell(value_421))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_423 = _roots.keep(local_t2p_l353_e7ab0aad91_421)
                    value_424 = value_423
                value_425 = _Cell(value_424)
                _stmt_stack[-1].append(value_425)
                value_426 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_373, value_425)
                _stmt_stack[-1].append(value_426)
                value_427 = _Cell(value_426)
                _stmt_stack[-1].append(value_427)
                value_428 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_369, value_427)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_429 = state.global____npm_cache_packages_e149b34141797f1bdf_c33c155d30.get()
                _stmt_stack[-1].append(value_429)
                value_430 = _Cell(value_429)
                _stmt_stack[-1].append(value_430)
                value_431 = _Cell("exactPattern")
                _stmt_stack[-1].append(value_431)
                value_432 = _Cell(1.0)
                _stmt_stack[-1].append(value_432)
                value_433 = _Cell("(p) => exactPatterns.get(p) ?? p")
                _stmt_stack[-1].append(value_433)
                value_434 = _Cell(False)
                _stmt_stack[-1].append(value_434)
                value_435 = _Cell(True)
                _stmt_stack[-1].append(value_435)
                def value_436():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_12d127e778(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_436()
                    return _Function(unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_12d127e778, invoke, clone, state._function_code(unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_12d127e778), (state, ))
                value_437 = _roots.keep(value_436())
                value_438 = _Cell(value_437)
                _stmt_stack[-1].append(value_438)
                value_439 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_431, value_432, value_433, value_434, value_435, value_438)
                _stmt_stack[-1].append(value_439)
                value_440 = _Cell(value_439)
                _stmt_stack[-1].append(value_440)
                value_441 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_430, value_440)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_442 = state.global____npm_cache_packages_e149b34141797f1bdf_43a859fb72.get()
                _stmt_stack[-1].append(value_442)
                value_443 = _Cell(value_442)
                _stmt_stack[-1].append(value_443)
                value_444 = _Cell("stringProcessor")
                _stmt_stack[-1].append(value_444)
                value_445 = _Cell(4.0)
                _stmt_stack[-1].append(value_445)
                value_446 = _Cell("(schema, ctx, _json, _params) => {\n    const json = _json;\n    json.type = \"string\";\n    const { minimum, maximum, format, patterns, contentEncoding, laxFormat } = aggregateChecks(schema);\n    if (typeof minimum === \"number\")\n        json.minLength = minimum;\n    if (typeof maximum === \"number\")\n        json.maxLength = maximum;\n    // custom pattern overrides format\n    if (format) {\n        json.format = formatMap[format] ?? format;\n        if (json.format === \"\")\n            delete json.format; // empty format is not valid\n        // `z.iso.time()` is never full-time, and `laxFormat` carries the datetime shapes that also accept what their keyword forbids\n        if (format === \"time\" || laxFormat) {\n            delete json.format;\n        }\n    }\n    if (contentEncoding)\n        json.contentEncoding = contentEncoding;\n    if (patterns && patterns.size > 0) {\n        const patternList = [...patterns].map(exactPattern);\n        if (patternList.length === 1)\n            json.pattern = patternList[0].source;\n        else if (patternList.length > 1) {\n            json.allOf = [\n                ...patternList.map((regex) => ({\n                    ...(ctx.target === \"draft-07\" || ctx.target === \"draft-04\" || ctx.target === \"openapi-3.0\"\n                        ? { type: \"string\" }\n                        : {}),\n                    pattern: regex.source,\n                })),\n            ];\n        }\n    }\n}")
                _stmt_stack[-1].append(value_446)
                value_447 = _Cell(False)
                _stmt_stack[-1].append(value_447)
                value_448 = _Cell(True)
                _stmt_stack[-1].append(value_448)
                def value_449():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_108a9c5cda(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_449()
                    return _Function(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_108a9c5cda, invoke, clone, state._function_code(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_108a9c5cda), (state, ))
                value_450 = _roots.keep(value_449())
                value_451 = _Cell(value_450)
                _stmt_stack[-1].append(value_451)
                value_452 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_444, value_445, value_446, value_447, value_448, value_451)
                _stmt_stack[-1].append(value_452)
                value_453 = _Cell(value_452)
                _stmt_stack[-1].append(value_453)
                value_454 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_443, value_453)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_455 = state.global____npm_cache_packages_e149b34141797f1bdf_331f0c5819.get()
                _stmt_stack[-1].append(value_455)
                value_456 = _Cell(value_455)
                _stmt_stack[-1].append(value_456)
                value_457 = _Cell("numberProcessor")
                _stmt_stack[-1].append(value_457)
                value_458 = _Cell(4.0)
                _stmt_stack[-1].append(value_458)
                value_459 = _Cell("(schema, ctx, _json, params) => {\n    const json = _json;\n    const { minimum, maximum, multipleOf, exclusiveMaximum, exclusiveMinimum, isInt } = aggregateChecks(schema);\n    json.type = isInt ? \"integer\" : \"number\";\n    // when both minimum and exclusiveMinimum exist, pick the more restrictive one\n    const exMin = typeof exclusiveMinimum === \"number\" && exclusiveMinimum >= (minimum ?? Number.NEGATIVE_INFINITY);\n    const exMax = typeof exclusiveMaximum === \"number\" && exclusiveMaximum <= (maximum ?? Number.POSITIVE_INFINITY);\n    const legacy = ctx.target === \"draft-04\" || ctx.target === \"openapi-3.0\";\n    if (exMin) {\n        if (legacy) {\n            json.minimum = exclusiveMinimum;\n            json.exclusiveMinimum = true;\n        }\n        else {\n            json.exclusiveMinimum = exclusiveMinimum;\n        }\n    }\n    else if (typeof minimum === \"number\") {\n        json.minimum = minimum;\n    }\n    if (exMax) {\n        if (legacy) {\n            json.maximum = exclusiveMaximum;\n            json.exclusiveMaximum = true;\n        }\n        else {\n            json.exclusiveMaximum = exclusiveMaximum;\n        }\n    }\n    else if (typeof maximum === \"number\") {\n        json.maximum = maximum;\n    }\n    if (multipleOf) {\n        // JSON Schema requires a divisor strictly greater than zero, and a non-finite one does not survive JSON at all. A negative divisor accepts exactly what its absolute value accepts, so it still maps; zero, NaN and Infinity have no keyword form.\n        const divisors = new Set();\n        for (const divisor of multipleOf) {\n            if (Number.isFinite(divisor) && divisor !== 0)\n                divisors.add(Math.abs(divisor));\n            else\n                handleUnrepresentable(schema, ctx, json, params, `A multipleOf divisor of ${divisor} cannot be represented in JSON Schema`);\n        }\n        // chained divisors are a conjunction the keyword cannot carry alone, so extras ride an allOf, same as stacked patterns\n        const [first, ...rest] = divisors;\n        if (first !== undefined)\n            json.multipleOf = first;\n        if (rest.length)\n            json.allOf = [...(json.allOf ?? []), ...rest.map((m) => ({ multipleOf: m }))];\n    }\n}")
                _stmt_stack[-1].append(value_459)
                value_460 = _Cell(False)
                _stmt_stack[-1].append(value_460)
                value_461 = _Cell(True)
                _stmt_stack[-1].append(value_461)
                def value_462():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_a554b8804d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_462()
                    return _Function(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_a554b8804d, invoke, clone, state._function_code(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_a554b8804d), (state, ))
                value_463 = _roots.keep(value_462())
                value_464 = _Cell(value_463)
                _stmt_stack[-1].append(value_464)
                value_465 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_457, value_458, value_459, value_460, value_461, value_464)
                _stmt_stack[-1].append(value_465)
                value_466 = _Cell(value_465)
                _stmt_stack[-1].append(value_466)
                value_467 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_456, value_466)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_468 = state.global____npm_cache_packages_e149b34141797f1bdf_3e09fa595f.get()
                _stmt_stack[-1].append(value_468)
                value_469 = _Cell(value_468)
                _stmt_stack[-1].append(value_469)
                value_470 = _Cell("booleanProcessor")
                _stmt_stack[-1].append(value_470)
                value_471 = _Cell(4.0)
                _stmt_stack[-1].append(value_471)
                value_472 = _Cell("(_schema, _ctx, json, _params) => {\n    json.type = \"boolean\";\n}")
                _stmt_stack[-1].append(value_472)
                value_473 = _Cell(False)
                _stmt_stack[-1].append(value_473)
                value_474 = _Cell(True)
                _stmt_stack[-1].append(value_474)
                def value_475():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_aa2bdc4a36(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_475()
                    return _Function(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_aa2bdc4a36, invoke, clone, state._function_code(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_aa2bdc4a36), (state, ))
                value_476 = _roots.keep(value_475())
                value_477 = _Cell(value_476)
                _stmt_stack[-1].append(value_477)
                value_478 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_470, value_471, value_472, value_473, value_474, value_477)
                _stmt_stack[-1].append(value_478)
                value_479 = _Cell(value_478)
                _stmt_stack[-1].append(value_479)
                value_480 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_469, value_479)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_481 = state.global____npm_cache_packages_e149b34141797f1bdf_72d5435ba5.get()
                _stmt_stack[-1].append(value_481)
                value_482 = _Cell(value_481)
                _stmt_stack[-1].append(value_482)
                value_483 = _Cell("bigintProcessor")
                _stmt_stack[-1].append(value_483)
                value_484 = _Cell(4.0)
                _stmt_stack[-1].append(value_484)
                value_485 = _Cell("(schema, ctx, json, params) => {\n    handleUnrepresentable(schema, ctx, json, params, \"BigInt cannot be represented in JSON Schema\");\n}")
                _stmt_stack[-1].append(value_485)
                value_486 = _Cell(False)
                _stmt_stack[-1].append(value_486)
                value_487 = _Cell(True)
                _stmt_stack[-1].append(value_487)
                def value_488():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_f29c8fe6f9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_488()
                    return _Function(unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_f29c8fe6f9, invoke, clone, state._function_code(unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_f29c8fe6f9), (state, ))
                value_489 = _roots.keep(value_488())
                value_490 = _Cell(value_489)
                _stmt_stack[-1].append(value_490)
                value_491 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_483, value_484, value_485, value_486, value_487, value_490)
                _stmt_stack[-1].append(value_491)
                value_492 = _Cell(value_491)
                _stmt_stack[-1].append(value_492)
                value_493 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_482, value_492)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_494 = state.global____npm_cache_packages_e149b34141797f1bdf_4d9c7c566d.get()
                _stmt_stack[-1].append(value_494)
                value_495 = _Cell(value_494)
                _stmt_stack[-1].append(value_495)
                value_496 = _Cell("symbolProcessor")
                _stmt_stack[-1].append(value_496)
                value_497 = _Cell(4.0)
                _stmt_stack[-1].append(value_497)
                value_498 = _Cell("(schema, ctx, json, params) => {\n    handleUnrepresentable(schema, ctx, json, params, \"Symbols cannot be represented in JSON Schema\");\n}")
                _stmt_stack[-1].append(value_498)
                value_499 = _Cell(False)
                _stmt_stack[-1].append(value_499)
                value_500 = _Cell(True)
                _stmt_stack[-1].append(value_500)
                def value_501():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_cdedd183fe(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_501()
                    return _Function(unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_cdedd183fe, invoke, clone, state._function_code(unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_cdedd183fe), (state, ))
                value_502 = _roots.keep(value_501())
                value_503 = _Cell(value_502)
                _stmt_stack[-1].append(value_503)
                value_504 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_496, value_497, value_498, value_499, value_500, value_503)
                _stmt_stack[-1].append(value_504)
                value_505 = _Cell(value_504)
                _stmt_stack[-1].append(value_505)
                value_506 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_495, value_505)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_507 = state.global____npm_cache_packages_e149b34141797f1bdf_be768825ec.get()
                _stmt_stack[-1].append(value_507)
                value_508 = _Cell(value_507)
                _stmt_stack[-1].append(value_508)
                value_509 = _Cell("nullProcessor")
                _stmt_stack[-1].append(value_509)
                value_510 = _Cell(4.0)
                _stmt_stack[-1].append(value_510)
                value_511 = _Cell("(_schema, ctx, json, _params) => {\n    if (ctx.target === \"openapi-3.0\") {\n        json.type = \"string\";\n        json.nullable = true;\n        json.enum = [null];\n    }\n    else {\n        json.type = \"null\";\n    }\n}")
                _stmt_stack[-1].append(value_511)
                value_512 = _Cell(False)
                _stmt_stack[-1].append(value_512)
                value_513 = _Cell(True)
                _stmt_stack[-1].append(value_513)
                def value_514():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_1802b69a25(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_514()
                    return _Function(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_1802b69a25, invoke, clone, state._function_code(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_1802b69a25), (state, ))
                value_515 = _roots.keep(value_514())
                value_516 = _Cell(value_515)
                _stmt_stack[-1].append(value_516)
                value_517 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_509, value_510, value_511, value_512, value_513, value_516)
                _stmt_stack[-1].append(value_517)
                value_518 = _Cell(value_517)
                _stmt_stack[-1].append(value_518)
                value_519 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_508, value_518)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_520 = state.global____npm_cache_packages_e149b34141797f1bdf_09d2d9ea50.get()
                _stmt_stack[-1].append(value_520)
                value_521 = _Cell(value_520)
                _stmt_stack[-1].append(value_521)
                value_522 = _Cell("undefinedProcessor")
                _stmt_stack[-1].append(value_522)
                value_523 = _Cell(4.0)
                _stmt_stack[-1].append(value_523)
                value_524 = _Cell("(schema, ctx, json, params) => {\n    handleUnrepresentable(schema, ctx, json, params, \"Undefined cannot be represented in JSON Schema\");\n}")
                _stmt_stack[-1].append(value_524)
                value_525 = _Cell(False)
                _stmt_stack[-1].append(value_525)
                value_526 = _Cell(True)
                _stmt_stack[-1].append(value_526)
                def value_527():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_979fb7dc2c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_527()
                    return _Function(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_979fb7dc2c, invoke, clone, state._function_code(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_979fb7dc2c), (state, ))
                value_528 = _roots.keep(value_527())
                value_529 = _Cell(value_528)
                _stmt_stack[-1].append(value_529)
                value_530 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_522, value_523, value_524, value_525, value_526, value_529)
                _stmt_stack[-1].append(value_530)
                value_531 = _Cell(value_530)
                _stmt_stack[-1].append(value_531)
                value_532 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_521, value_531)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_533 = state.global____npm_cache_packages_e149b34141797f1bdf_13fbdc3310.get()
                _stmt_stack[-1].append(value_533)
                value_534 = _Cell(value_533)
                _stmt_stack[-1].append(value_534)
                value_535 = _Cell("voidProcessor")
                _stmt_stack[-1].append(value_535)
                value_536 = _Cell(4.0)
                _stmt_stack[-1].append(value_536)
                value_537 = _Cell("(schema, ctx, json, params) => {\n    handleUnrepresentable(schema, ctx, json, params, \"Void cannot be represented in JSON Schema\");\n}")
                _stmt_stack[-1].append(value_537)
                value_538 = _Cell(False)
                _stmt_stack[-1].append(value_538)
                value_539 = _Cell(True)
                _stmt_stack[-1].append(value_539)
                def value_540():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_236583a6bf(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_540()
                    return _Function(unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_236583a6bf, invoke, clone, state._function_code(unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_236583a6bf), (state, ))
                value_541 = _roots.keep(value_540())
                value_542 = _Cell(value_541)
                _stmt_stack[-1].append(value_542)
                value_543 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_535, value_536, value_537, value_538, value_539, value_542)
                _stmt_stack[-1].append(value_543)
                value_544 = _Cell(value_543)
                _stmt_stack[-1].append(value_544)
                value_545 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_534, value_544)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_546 = state.global____npm_cache_packages_e149b34141797f1bdf_1ae7c2d0c3.get()
                _stmt_stack[-1].append(value_546)
                value_547 = _Cell(value_546)
                _stmt_stack[-1].append(value_547)
                value_548 = _Cell("neverProcessor")
                _stmt_stack[-1].append(value_548)
                value_549 = _Cell(4.0)
                _stmt_stack[-1].append(value_549)
                value_550 = _Cell("(_schema, _ctx, json, _params) => {\n    json.not = {};\n}")
                _stmt_stack[-1].append(value_550)
                value_551 = _Cell(False)
                _stmt_stack[-1].append(value_551)
                value_552 = _Cell(True)
                _stmt_stack[-1].append(value_552)
                def value_553():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_667108db3e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_553()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_667108db3e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_667108db3e), (state, ))
                value_554 = _roots.keep(value_553())
                value_555 = _Cell(value_554)
                _stmt_stack[-1].append(value_555)
                value_556 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_548, value_549, value_550, value_551, value_552, value_555)
                _stmt_stack[-1].append(value_556)
                value_557 = _Cell(value_556)
                _stmt_stack[-1].append(value_557)
                value_558 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_547, value_557)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_559 = state.global____npm_cache_packages_e149b34141797f1bdf_1130883b3e.get()
                _stmt_stack[-1].append(value_559)
                value_560 = _Cell(value_559)
                _stmt_stack[-1].append(value_560)
                value_561 = _Cell("anyProcessor")
                _stmt_stack[-1].append(value_561)
                value_562 = _Cell(4.0)
                _stmt_stack[-1].append(value_562)
                value_563 = _Cell("(_schema, _ctx, _json, _params) => {\n    // empty schema accepts anything\n}")
                _stmt_stack[-1].append(value_563)
                value_564 = _Cell(False)
                _stmt_stack[-1].append(value_564)
                value_565 = _Cell(True)
                _stmt_stack[-1].append(value_565)
                def value_566():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_58941a1691(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_566()
                    return _Function(unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_58941a1691, invoke, clone, state._function_code(unit_717b5e283005.fn____npm_cache_packages_e149b34141797f1bdf_58941a1691), (state, ))
                value_567 = _roots.keep(value_566())
                value_568 = _Cell(value_567)
                _stmt_stack[-1].append(value_568)
                value_569 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_561, value_562, value_563, value_564, value_565, value_568)
                _stmt_stack[-1].append(value_569)
                value_570 = _Cell(value_569)
                _stmt_stack[-1].append(value_570)
                value_571 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_560, value_570)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_572 = state.global____npm_cache_packages_e149b34141797f1bdf_1654277d1d.get()
                _stmt_stack[-1].append(value_572)
                value_573 = _Cell(value_572)
                _stmt_stack[-1].append(value_573)
                value_574 = _Cell("unknownProcessor")
                _stmt_stack[-1].append(value_574)
                value_575 = _Cell(4.0)
                _stmt_stack[-1].append(value_575)
                value_576 = _Cell("(_schema, _ctx, _json, _params) => {\n    // empty schema accepts anything\n}")
                _stmt_stack[-1].append(value_576)
                value_577 = _Cell(False)
                _stmt_stack[-1].append(value_577)
                value_578 = _Cell(True)
                _stmt_stack[-1].append(value_578)
                def value_579():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_6b76c9e1c3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_579()
                    return _Function(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_6b76c9e1c3, invoke, clone, state._function_code(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_6b76c9e1c3), (state, ))
                value_580 = _roots.keep(value_579())
                value_581 = _Cell(value_580)
                _stmt_stack[-1].append(value_581)
                value_582 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_574, value_575, value_576, value_577, value_578, value_581)
                _stmt_stack[-1].append(value_582)
                value_583 = _Cell(value_582)
                _stmt_stack[-1].append(value_583)
                value_584 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_573, value_583)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_585 = state.global____npm_cache_packages_e149b34141797f1bdf_8225db21cb.get()
                _stmt_stack[-1].append(value_585)
                value_586 = _Cell(value_585)
                _stmt_stack[-1].append(value_586)
                value_587 = _Cell("dateProcessor")
                _stmt_stack[-1].append(value_587)
                value_588 = _Cell(4.0)
                _stmt_stack[-1].append(value_588)
                value_589 = _Cell("(schema, ctx, json, params) => {\n    handleUnrepresentable(schema, ctx, json, params, \"Date cannot be represented in JSON Schema\");\n}")
                _stmt_stack[-1].append(value_589)
                value_590 = _Cell(False)
                _stmt_stack[-1].append(value_590)
                value_591 = _Cell(True)
                _stmt_stack[-1].append(value_591)
                def value_592():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_5b720452e3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_592()
                    return _Function(unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_5b720452e3, invoke, clone, state._function_code(unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_5b720452e3), (state, ))
                value_593 = _roots.keep(value_592())
                value_594 = _Cell(value_593)
                _stmt_stack[-1].append(value_594)
                value_595 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_587, value_588, value_589, value_590, value_591, value_594)
                _stmt_stack[-1].append(value_595)
                value_596 = _Cell(value_595)
                _stmt_stack[-1].append(value_596)
                value_597 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_586, value_596)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_598 = state.global____npm_cache_packages_e149b34141797f1bdf_87356e88de.get()
                _stmt_stack[-1].append(value_598)
                value_599 = _Cell(value_598)
                _stmt_stack[-1].append(value_599)
                value_600 = _Cell("enumProcessor")
                _stmt_stack[-1].append(value_600)
                value_601 = _Cell(4.0)
                _stmt_stack[-1].append(value_601)
                value_602 = _Cell("(schema, _ctx, json, _params) => {\n    const def = schema._zod.def;\n    const values = getEnumValues(def.entries);\n    // an empty enum accepts nothing, same as z.never()\n    if (values.length === 0) {\n        json.not = {};\n        return;\n    }\n    // Number enums can have both string and number values\n    if (values.every((v) => typeof v === \"number\"))\n        json.type = \"number\";\n    if (values.every((v) => typeof v === \"string\"))\n        json.type = \"string\";\n    json.enum = values;\n}")
                _stmt_stack[-1].append(value_602)
                value_603 = _Cell(False)
                _stmt_stack[-1].append(value_603)
                value_604 = _Cell(True)
                _stmt_stack[-1].append(value_604)
                def value_605():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_c2265b29a3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_605()
                    return _Function(unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_c2265b29a3, invoke, clone, state._function_code(unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_c2265b29a3), (state, ))
                value_606 = _roots.keep(value_605())
                value_607 = _Cell(value_606)
                _stmt_stack[-1].append(value_607)
                value_608 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_600, value_601, value_602, value_603, value_604, value_607)
                _stmt_stack[-1].append(value_608)
                value_609 = _Cell(value_608)
                _stmt_stack[-1].append(value_609)
                value_610 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_599, value_609)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_611 = state.global____npm_cache_packages_e149b34141797f1bdf_d6abc7d22e.get()
                _stmt_stack[-1].append(value_611)
                value_612 = _Cell(value_611)
                _stmt_stack[-1].append(value_612)
                value_613 = _Cell("literalProcessor")
                _stmt_stack[-1].append(value_613)
                value_614 = _Cell(4.0)
                _stmt_stack[-1].append(value_614)
                value_615 = _Cell("(schema, ctx, json, params) => {\n    const def = schema._zod.def;\n    // a literal with no values accepts nothing, same as z.never()\n    if (def.values.length === 0) {\n        json.not = {};\n        return;\n    }\n    const vals = [];\n    for (const val of def.values) {\n        if (val === undefined) {\n            // a custom schema replaces the whole literal, so there is nothing left to accumulate\n            if (handleUnrepresentable(schema, ctx, json, params, \"Literal `undefined` cannot be represented in JSON Schema\"))\n                return;\n            // otherwise do not add to vals\n        }\n        else if (typeof val === \"bigint\") {\n            if (handleUnrepresentable(schema, ctx, json, params, \"BigInt literals cannot be represented in JSON Schema\"))\n                return;\n            vals.push(Number(val));\n        }\n        else {\n            vals.push(val);\n        }\n    }\n    if (vals.length === 0) {\n        // do nothing (an undefined literal was stripped)\n    }\n    else if (vals.length === 1) {\n        const val = vals[0];\n        json.type = val === null ? \"null\" : typeof val;\n        if (ctx.target === \"draft-04\" || ctx.target === \"openapi-3.0\") {\n            json.enum = [val];\n        }\n        else {\n            json.const = val;\n        }\n    }\n    else {\n        if (vals.every((v) => typeof v === \"number\"))\n            json.type = \"number\";\n        if (vals.every((v) => typeof v === \"string\"))\n            json.type = \"string\";\n        if (vals.every((v) => typeof v === \"boolean\"))\n            json.type = \"boolean\";\n        if (vals.every((v) => v === null))\n            json.type = \"null\";\n        json.enum = vals;\n    }\n}")
                _stmt_stack[-1].append(value_615)
                value_616 = _Cell(False)
                _stmt_stack[-1].append(value_616)
                value_617 = _Cell(True)
                _stmt_stack[-1].append(value_617)
                def value_618():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_589258efa2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_618()
                    return _Function(unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_589258efa2, invoke, clone, state._function_code(unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_589258efa2), (state, ))
                value_619 = _roots.keep(value_618())
                value_620 = _Cell(value_619)
                _stmt_stack[-1].append(value_620)
                value_621 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_613, value_614, value_615, value_616, value_617, value_620)
                _stmt_stack[-1].append(value_621)
                value_622 = _Cell(value_621)
                _stmt_stack[-1].append(value_622)
                value_623 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_612, value_622)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_624 = state.global____npm_cache_packages_e149b34141797f1bdf_4414e96a18.get()
                _stmt_stack[-1].append(value_624)
                value_625 = _Cell(value_624)
                _stmt_stack[-1].append(value_625)
                value_626 = _Cell("nanProcessor")
                _stmt_stack[-1].append(value_626)
                value_627 = _Cell(4.0)
                _stmt_stack[-1].append(value_627)
                value_628 = _Cell("(schema, ctx, json, params) => {\n    handleUnrepresentable(schema, ctx, json, params, \"NaN cannot be represented in JSON Schema\");\n}")
                _stmt_stack[-1].append(value_628)
                value_629 = _Cell(False)
                _stmt_stack[-1].append(value_629)
                value_630 = _Cell(True)
                _stmt_stack[-1].append(value_630)
                def value_631():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_566e5f578f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_631()
                    return _Function(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_566e5f578f, invoke, clone, state._function_code(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_566e5f578f), (state, ))
                value_632 = _roots.keep(value_631())
                value_633 = _Cell(value_632)
                _stmt_stack[-1].append(value_633)
                value_634 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_626, value_627, value_628, value_629, value_630, value_633)
                _stmt_stack[-1].append(value_634)
                value_635 = _Cell(value_634)
                _stmt_stack[-1].append(value_635)
                value_636 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_625, value_635)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_637 = state.global____npm_cache_packages_e149b34141797f1bdf_626cd07ee4.get()
                _stmt_stack[-1].append(value_637)
                value_638 = _Cell(value_637)
                _stmt_stack[-1].append(value_638)
                value_639 = _Cell("templateLiteralProcessor")
                _stmt_stack[-1].append(value_639)
                value_640 = _Cell(4.0)
                _stmt_stack[-1].append(value_640)
                value_641 = _Cell("(schema, _ctx, json, _params) => {\n    const _json = json;\n    const pattern = schema._zod.pattern;\n    if (!pattern)\n        throw new Error(\"Pattern not found in template literal\");\n    _json.type = \"string\";\n    _json.pattern = pattern.source;\n}")
                _stmt_stack[-1].append(value_641)
                value_642 = _Cell(False)
                _stmt_stack[-1].append(value_642)
                value_643 = _Cell(True)
                _stmt_stack[-1].append(value_643)
                def value_644():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_2f9263c969(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_644()
                    return _Function(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_2f9263c969, invoke, clone, state._function_code(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_2f9263c969), (state, ))
                value_645 = _roots.keep(value_644())
                value_646 = _Cell(value_645)
                _stmt_stack[-1].append(value_646)
                value_647 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_639, value_640, value_641, value_642, value_643, value_646)
                _stmt_stack[-1].append(value_647)
                value_648 = _Cell(value_647)
                _stmt_stack[-1].append(value_648)
                value_649 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_638, value_648)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_650 = state.global____npm_cache_packages_e149b34141797f1bdf_93c8251f4c.get()
                _stmt_stack[-1].append(value_650)
                value_651 = _Cell(value_650)
                _stmt_stack[-1].append(value_651)
                value_652 = _Cell("fileProcessor")
                _stmt_stack[-1].append(value_652)
                value_653 = _Cell(4.0)
                _stmt_stack[-1].append(value_653)
                value_654 = _Cell("(schema, _ctx, json, _params) => {\n    const _json = json;\n    _json.type = \"string\";\n    _json.format = \"binary\";\n    _json.contentEncoding = \"binary\";\n    const { minimum, maximum, mime } = aggregateChecks(schema);\n    if (minimum !== undefined)\n        _json.minLength = minimum;\n    if (maximum !== undefined)\n        _json.maxLength = maximum;\n    if (!mime)\n        return;\n    // an empty intersection means the mime checks share no value, so nothing passes at runtime; `anyOf` must be non-empty, so the false schema is `not: {}`\n    if (mime.length === 0)\n        _json.not = {};\n    else if (mime.length === 1)\n        _json.contentMediaType = mime[0];\n    // only contentMediaType differs, so the shared props stay at the root\n    else\n        _json.anyOf = mime.map((m) => ({ contentMediaType: m }));\n}")
                _stmt_stack[-1].append(value_654)
                value_655 = _Cell(False)
                _stmt_stack[-1].append(value_655)
                value_656 = _Cell(True)
                _stmt_stack[-1].append(value_656)
                def value_657():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_045d4b33c9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_657()
                    return _Function(unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_045d4b33c9, invoke, clone, state._function_code(unit_c1e6fe15c088.fn____npm_cache_packages_e149b34141797f1bdf_045d4b33c9), (state, ))
                value_658 = _roots.keep(value_657())
                value_659 = _Cell(value_658)
                _stmt_stack[-1].append(value_659)
                value_660 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_652, value_653, value_654, value_655, value_656, value_659)
                _stmt_stack[-1].append(value_660)
                value_661 = _Cell(value_660)
                _stmt_stack[-1].append(value_661)
                value_662 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_651, value_661)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_663 = state.global____npm_cache_packages_e149b34141797f1bdf_b6c7b55abf.get()
                _stmt_stack[-1].append(value_663)
                value_664 = _Cell(value_663)
                _stmt_stack[-1].append(value_664)
                value_665 = _Cell("successProcessor")
                _stmt_stack[-1].append(value_665)
                value_666 = _Cell(4.0)
                _stmt_stack[-1].append(value_666)
                value_667 = _Cell("(_schema, _ctx, json, _params) => {\n    json.type = \"boolean\";\n}")
                _stmt_stack[-1].append(value_667)
                value_668 = _Cell(False)
                _stmt_stack[-1].append(value_668)
                value_669 = _Cell(True)
                _stmt_stack[-1].append(value_669)
                def value_670():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_1ac1992052(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_670()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1ac1992052, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1ac1992052), (state, ))
                value_671 = _roots.keep(value_670())
                value_672 = _Cell(value_671)
                _stmt_stack[-1].append(value_672)
                value_673 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_665, value_666, value_667, value_668, value_669, value_672)
                _stmt_stack[-1].append(value_673)
                value_674 = _Cell(value_673)
                _stmt_stack[-1].append(value_674)
                value_675 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_664, value_674)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_676 = state.global____npm_cache_packages_e149b34141797f1bdf_02310a441e.get()
                _stmt_stack[-1].append(value_676)
                value_677 = _Cell(value_676)
                _stmt_stack[-1].append(value_677)
                value_678 = _Cell("customProcessor")
                _stmt_stack[-1].append(value_678)
                value_679 = _Cell(4.0)
                _stmt_stack[-1].append(value_679)
                value_680 = _Cell("(schema, ctx, json, params) => {\n    handleUnrepresentable(schema, ctx, json, params, \"Custom types cannot be represented in JSON Schema\");\n}")
                _stmt_stack[-1].append(value_680)
                value_681 = _Cell(False)
                _stmt_stack[-1].append(value_681)
                value_682 = _Cell(True)
                _stmt_stack[-1].append(value_682)
                def value_683():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_fcc35fa7a8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_683()
                    return _Function(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_fcc35fa7a8, invoke, clone, state._function_code(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_fcc35fa7a8), (state, ))
                value_684 = _roots.keep(value_683())
                value_685 = _Cell(value_684)
                _stmt_stack[-1].append(value_685)
                value_686 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_678, value_679, value_680, value_681, value_682, value_685)
                _stmt_stack[-1].append(value_686)
                value_687 = _Cell(value_686)
                _stmt_stack[-1].append(value_687)
                value_688 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_677, value_687)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_689 = state.global____npm_cache_packages_e149b34141797f1bdf_8931c9b308.get()
                _stmt_stack[-1].append(value_689)
                value_690 = _Cell(value_689)
                _stmt_stack[-1].append(value_690)
                value_691 = _Cell("functionProcessor")
                _stmt_stack[-1].append(value_691)
                value_692 = _Cell(4.0)
                _stmt_stack[-1].append(value_692)
                value_693 = _Cell("(schema, ctx, json, params) => {\n    handleUnrepresentable(schema, ctx, json, params, \"Function types cannot be represented in JSON Schema\");\n}")
                _stmt_stack[-1].append(value_693)
                value_694 = _Cell(False)
                _stmt_stack[-1].append(value_694)
                value_695 = _Cell(True)
                _stmt_stack[-1].append(value_695)
                def value_696():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_1b9329c7ea(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_696()
                    return _Function(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_1b9329c7ea, invoke, clone, state._function_code(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_1b9329c7ea), (state, ))
                value_697 = _roots.keep(value_696())
                value_698 = _Cell(value_697)
                _stmt_stack[-1].append(value_698)
                value_699 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_691, value_692, value_693, value_694, value_695, value_698)
                _stmt_stack[-1].append(value_699)
                value_700 = _Cell(value_699)
                _stmt_stack[-1].append(value_700)
                value_701 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_690, value_700)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_702 = state.global____npm_cache_packages_e149b34141797f1bdf_4dff3b774a.get()
                _stmt_stack[-1].append(value_702)
                value_703 = _Cell(value_702)
                _stmt_stack[-1].append(value_703)
                value_704 = _Cell("transformProcessor")
                _stmt_stack[-1].append(value_704)
                value_705 = _Cell(4.0)
                _stmt_stack[-1].append(value_705)
                value_706 = _Cell("(schema, ctx, json, params) => {\n    handleUnrepresentable(schema, ctx, json, params, \"Transforms cannot be represented in JSON Schema\");\n}")
                _stmt_stack[-1].append(value_706)
                value_707 = _Cell(False)
                _stmt_stack[-1].append(value_707)
                value_708 = _Cell(True)
                _stmt_stack[-1].append(value_708)
                def value_709():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_c440a1be54(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_709()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_c440a1be54, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_c440a1be54), (state, ))
                value_710 = _roots.keep(value_709())
                value_711 = _Cell(value_710)
                _stmt_stack[-1].append(value_711)
                value_712 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_704, value_705, value_706, value_707, value_708, value_711)
                _stmt_stack[-1].append(value_712)
                value_713 = _Cell(value_712)
                _stmt_stack[-1].append(value_713)
                value_714 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_703, value_713)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_715 = state.global____npm_cache_packages_e149b34141797f1bdf_d7ae5b4f8e.get()
                _stmt_stack[-1].append(value_715)
                value_716 = _Cell(value_715)
                _stmt_stack[-1].append(value_716)
                value_717 = _Cell("mapProcessor")
                _stmt_stack[-1].append(value_717)
                value_718 = _Cell(4.0)
                _stmt_stack[-1].append(value_718)
                value_719 = _Cell("(schema, ctx, json, params) => {\n    handleUnrepresentable(schema, ctx, json, params, \"Map cannot be represented in JSON Schema\");\n}")
                _stmt_stack[-1].append(value_719)
                value_720 = _Cell(False)
                _stmt_stack[-1].append(value_720)
                value_721 = _Cell(True)
                _stmt_stack[-1].append(value_721)
                def value_722():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_d7140c5813(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_722()
                    return _Function(unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_d7140c5813, invoke, clone, state._function_code(unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_d7140c5813), (state, ))
                value_723 = _roots.keep(value_722())
                value_724 = _Cell(value_723)
                _stmt_stack[-1].append(value_724)
                value_725 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_717, value_718, value_719, value_720, value_721, value_724)
                _stmt_stack[-1].append(value_725)
                value_726 = _Cell(value_725)
                _stmt_stack[-1].append(value_726)
                value_727 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_716, value_726)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_728 = state.global____npm_cache_packages_e149b34141797f1bdf_5471bdb1b3.get()
                _stmt_stack[-1].append(value_728)
                value_729 = _Cell(value_728)
                _stmt_stack[-1].append(value_729)
                value_730 = _Cell("setProcessor")
                _stmt_stack[-1].append(value_730)
                value_731 = _Cell(4.0)
                _stmt_stack[-1].append(value_731)
                value_732 = _Cell("(schema, ctx, json, params) => {\n    handleUnrepresentable(schema, ctx, json, params, \"Set cannot be represented in JSON Schema\");\n}")
                _stmt_stack[-1].append(value_732)
                value_733 = _Cell(False)
                _stmt_stack[-1].append(value_733)
                value_734 = _Cell(True)
                _stmt_stack[-1].append(value_734)
                def value_735():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_790d983bbb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_735()
                    return _Function(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_790d983bbb, invoke, clone, state._function_code(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_790d983bbb), (state, ))
                value_736 = _roots.keep(value_735())
                value_737 = _Cell(value_736)
                _stmt_stack[-1].append(value_737)
                value_738 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_730, value_731, value_732, value_733, value_734, value_737)
                _stmt_stack[-1].append(value_738)
                value_739 = _Cell(value_738)
                _stmt_stack[-1].append(value_739)
                value_740 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_729, value_739)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_741 = state.global____npm_cache_packages_e149b34141797f1bdf_102a6b3b77.get()
                _stmt_stack[-1].append(value_741)
                value_742 = _Cell(value_741)
                _stmt_stack[-1].append(value_742)
                value_743 = _Cell("arrayProcessor")
                _stmt_stack[-1].append(value_743)
                value_744 = _Cell(4.0)
                _stmt_stack[-1].append(value_744)
                value_745 = _Cell("(schema, ctx, _json, params) => {\n    const json = _json;\n    const def = schema._zod.def;\n    const { minimum, maximum } = aggregateChecks(schema);\n    if (typeof minimum === \"number\")\n        json.minItems = minimum;\n    if (typeof maximum === \"number\")\n        json.maxItems = maximum;\n    json.type = \"array\";\n    json.items = processSchema(def.element, ctx, {\n        ...params,\n        path: [...params.path, \"items\"],\n    });\n}")
                _stmt_stack[-1].append(value_745)
                value_746 = _Cell(False)
                _stmt_stack[-1].append(value_746)
                value_747 = _Cell(True)
                _stmt_stack[-1].append(value_747)
                def value_748():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_5c836a3d6c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_748()
                    return _Function(unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_5c836a3d6c, invoke, clone, state._function_code(unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_5c836a3d6c), (state, ))
                value_749 = _roots.keep(value_748())
                value_750 = _Cell(value_749)
                _stmt_stack[-1].append(value_750)
                value_751 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_743, value_744, value_745, value_746, value_747, value_750)
                _stmt_stack[-1].append(value_751)
                value_752 = _Cell(value_751)
                _stmt_stack[-1].append(value_752)
                value_753 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_742, value_752)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_754 = state.global____npm_cache_packages_e149b34141797f1bdf_1fa69b5aa8.get()
                _stmt_stack[-1].append(value_754)
                value_755 = _Cell(value_754)
                _stmt_stack[-1].append(value_755)
                value_756 = _Cell("objectProcessor")
                _stmt_stack[-1].append(value_756)
                value_757 = _Cell(4.0)
                _stmt_stack[-1].append(value_757)
                value_758 = _Cell("(schema, ctx, _json, params) => {\n    const json = _json;\n    const def = schema._zod.def;\n    const shape = def.shape;\n    // dropping it while still emitting `additionalProperties: false` would emit a schema that rejects data this one requires\n    const symbolKeys = Object.getOwnPropertySymbols(shape);\n    if (symbolKeys.length &&\n        handleUnrepresentable(schema, ctx, json, params, \"Symbol keys cannot be represented in JSON Schema\")) {\n        return;\n    }\n    json.type = \"object\";\n    json.properties = {};\n    for (const key in shape) {\n        // assignProp so a __proto__ key becomes an own property instead of hitting the inherited setter on the plain {} we build into\n        assignProp(json.properties, key, processSchema(shape[key], ctx, {\n            ...params,\n            path: [...params.path, \"properties\", key],\n        }));\n    }\n    // required keys\n    const requiredKeys = [];\n    for (const key of Object.keys(shape)) {\n        const field = def.shape[key];\n        if (ctx.io === \"input\" ? inputOptin(field) === undefined : field._zod.optout === undefined) {\n            requiredKeys.push(key);\n        }\n    }\n    if (requiredKeys.length > 0) {\n        json.required = requiredKeys;\n    }\n    // catchall\n    if (def.catchall?._zod.def.type === \"never\") {\n        // strict\n        json.additionalProperties = false;\n    }\n    else if (!def.catchall) {\n        // regular\n        if (ctx.io === \"output\")\n            json.additionalProperties = false;\n    }\n    else if (def.catchall) {\n        json.additionalProperties = processSchema(def.catchall, ctx, {\n            ...params,\n            path: [...params.path, \"additionalProperties\"],\n        });\n    }\n}")
                _stmt_stack[-1].append(value_758)
                value_759 = _Cell(False)
                _stmt_stack[-1].append(value_759)
                value_760 = _Cell(True)
                _stmt_stack[-1].append(value_760)
                def value_761():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_e4e14c04c6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_761()
                    return _Function(unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_e4e14c04c6, invoke, clone, state._function_code(unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_e4e14c04c6), (state, ))
                value_762 = _roots.keep(value_761())
                value_763 = _Cell(value_762)
                _stmt_stack[-1].append(value_763)
                value_764 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_756, value_757, value_758, value_759, value_760, value_763)
                _stmt_stack[-1].append(value_764)
                value_765 = _Cell(value_764)
                _stmt_stack[-1].append(value_765)
                value_766 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_755, value_765)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_767 = state.global____npm_cache_packages_e149b34141797f1bdf_55ef5b3669.get()
                _stmt_stack[-1].append(value_767)
                value_768 = _Cell(value_767)
                _stmt_stack[-1].append(value_768)
                value_769 = _Cell("unionProcessor")
                _stmt_stack[-1].append(value_769)
                value_770 = _Cell(4.0)
                _stmt_stack[-1].append(value_770)
                value_771 = _Cell("(schema, ctx, json, params) => {\n    const def = schema._zod.def;\n    // Exclusive unions (inclusive === false) use oneOf (exactly one match) instead of anyOf (one or more matches). This includes both z.xor() and discriminated unions\n    const isExclusive = def.inclusive === false;\n    const options = def.options.map((x, i) => processSchema(x, ctx, {\n        ...params,\n        path: [...params.path, isExclusive ? \"oneOf\" : \"anyOf\", i],\n    }));\n    if (isExclusive) {\n        json.oneOf = options;\n    }\n    else {\n        json.anyOf = options;\n    }\n}")
                _stmt_stack[-1].append(value_771)
                value_772 = _Cell(False)
                _stmt_stack[-1].append(value_772)
                value_773 = _Cell(True)
                _stmt_stack[-1].append(value_773)
                def value_774():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_cf9297da1f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_774()
                    return _Function(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_cf9297da1f, invoke, clone, state._function_code(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_cf9297da1f), (state, ))
                value_775 = _roots.keep(value_774())
                value_776 = _Cell(value_775)
                _stmt_stack[-1].append(value_776)
                value_777 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_769, value_770, value_771, value_772, value_773, value_776)
                _stmt_stack[-1].append(value_777)
                value_778 = _Cell(value_777)
                _stmt_stack[-1].append(value_778)
                value_779 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_768, value_778)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_780 = state.global____npm_cache_packages_e149b34141797f1bdf_5b20f32de4.get()
                _stmt_stack[-1].append(value_780)
                value_781 = _Cell(value_780)
                _stmt_stack[-1].append(value_781)
                value_782 = _Cell("intersectionProcessor")
                _stmt_stack[-1].append(value_782)
                value_783 = _Cell(4.0)
                _stmt_stack[-1].append(value_783)
                value_784 = _Cell("(schema, ctx, json, params) => {\n    const def = schema._zod.def;\n    const a = processSchema(def.left, ctx, {\n        ...params,\n        path: [...params.path, \"allOf\", 0],\n    });\n    const b = processSchema(def.right, ctx, {\n        ...params,\n        path: [...params.path, \"allOf\", 1],\n    });\n    const isSimpleIntersection = (val) => \"allOf\" in val && Object.keys(val).length === 1;\n    const allOf = [\n        ...(isSimpleIntersection(a) ? a.allOf : [a]),\n        ...(isSimpleIntersection(b) ? b.allOf : [b]),\n    ];\n    json.allOf = allOf;\n    // Recorded innermost first, so a nested intersection has already folded by the time this one is considered. The array is the handle rather than the schema, because a wrapper that inherits this schema shares the same array; `finalize` folds every object holding it. See `foldIntersection`.\n    ctx.intersections.push(allOf);\n}")
                _stmt_stack[-1].append(value_784)
                value_785 = _Cell(False)
                _stmt_stack[-1].append(value_785)
                value_786 = _Cell(True)
                _stmt_stack[-1].append(value_786)
                def value_787():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_894475196e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_787()
                    return _Function(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_894475196e, invoke, clone, state._function_code(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_894475196e), (state, ))
                value_788 = _roots.keep(value_787())
                value_789 = _Cell(value_788)
                _stmt_stack[-1].append(value_789)
                value_790 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_782, value_783, value_784, value_785, value_786, value_789)
                _stmt_stack[-1].append(value_790)
                value_791 = _Cell(value_790)
                _stmt_stack[-1].append(value_791)
                value_792 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_781, value_791)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_793 = state.global____npm_cache_packages_e149b34141797f1bdf_37ab14420b.get()
                _stmt_stack[-1].append(value_793)
                value_794 = _Cell(value_793)
                _stmt_stack[-1].append(value_794)
                value_795 = _Cell("tupleProcessor")
                _stmt_stack[-1].append(value_795)
                value_796 = _Cell(4.0)
                _stmt_stack[-1].append(value_796)
                value_797 = _Cell("(schema, ctx, _json, params) => {\n    const json = _json;\n    const def = schema._zod.def;\n    json.type = \"array\";\n    const prefixPath = ctx.target === \"draft-2020-12\" ? \"prefixItems\" : \"items\";\n    const restPath = ctx.target === \"draft-2020-12\" ? \"items\" : ctx.target === \"openapi-3.0\" ? \"items\" : \"additionalItems\";\n    const prefixItems = def.items.map((x, i) => processSchema(x, ctx, {\n        ...params,\n        path: [...params.path, prefixPath, i],\n    }));\n    const rest = def.rest\n        ? processSchema(def.rest, ctx, {\n            ...params,\n            path: [...params.path, restPath, ...(ctx.target === \"openapi-3.0\" ? [def.items.length] : [])],\n        })\n        : null;\n    let minItems = def.items.length;\n    while (minItems > 0) {\n        const item = def.items[minItems - 1];\n        const optional = ctx.io === \"input\" ? inputOptin(item) !== undefined : item._zod.optout === \"optional\";\n        if (!optional)\n            break;\n        minItems--;\n    }\n    const maxItems = def.items.length;\n    const isClosed = !def.rest;\n    if (ctx.target === \"draft-2020-12\") {\n        json.prefixItems = prefixItems;\n        if (isClosed) {\n            json.items = false;\n        }\n        else if (rest) {\n            json.items = rest;\n        }\n        if (minItems > 0)\n            json.minItems = minItems;\n        if (isClosed)\n            json.maxItems = maxItems;\n    }\n    else if (ctx.target === \"openapi-3.0\") {\n        json.items = {\n            anyOf: prefixItems,\n        };\n        if (rest) {\n            json.items.anyOf.push(rest);\n        }\n        if (minItems > 0)\n            json.minItems = minItems;\n        if (isClosed)\n            json.maxItems = maxItems;\n    }\n    else {\n        json.items = prefixItems;\n        if (isClosed) {\n            json.additionalItems = false;\n        }\n        else if (rest) {\n            json.additionalItems = rest;\n        }\n        if (minItems > 0)\n            json.minItems = minItems;\n        if (isClosed)\n            json.maxItems = maxItems;\n    }\n    // explicit user-defined length checks take precedence\n    const { minimum, maximum } = aggregateChecks(schema);\n    if (typeof minimum === \"number\")\n        json.minItems = minimum;\n    if (typeof maximum === \"number\")\n        json.maxItems = maximum;\n}")
                _stmt_stack[-1].append(value_797)
                value_798 = _Cell(False)
                _stmt_stack[-1].append(value_798)
                value_799 = _Cell(True)
                _stmt_stack[-1].append(value_799)
                def value_800():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_2565e951c6(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_800()
                    return _Function(unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_2565e951c6, invoke, clone, state._function_code(unit_4e5bc0a3c5c9.fn____npm_cache_packages_e149b34141797f1bdf_2565e951c6), (state, ))
                value_801 = _roots.keep(value_800())
                value_802 = _Cell(value_801)
                _stmt_stack[-1].append(value_802)
                value_803 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_795, value_796, value_797, value_798, value_799, value_802)
                _stmt_stack[-1].append(value_803)
                value_804 = _Cell(value_803)
                _stmt_stack[-1].append(value_804)
                value_805 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_794, value_804)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_806 = state.global____npm_cache_packages_e149b34141797f1bdf_4625f17c54.get()
                _stmt_stack[-1].append(value_806)
                value_807 = _Cell(value_806)
                _stmt_stack[-1].append(value_807)
                value_808 = _Cell("WeakMap")
                _stmt_stack[-1].append(value_808)
                value_809 = _Cell(True)
                _stmt_stack[-1].append(value_809)
                value_810 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_808, value_809)
                _stmt_stack[-1].append(value_810)
                value_811 = _Cell(value_810)
                _stmt_stack[-1].append(value_811)
                with _roots.heap.scope_context:
                    try:
                        value_812 = _Vector([], 0)
                        local_t2p_l354_3cc7795cc5_812 = _roots.bind(_Cell(value_812))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_814 = _roots.keep(local_t2p_l354_3cc7795cc5_812)
                    value_815 = value_814
                value_816 = _Cell(value_815)
                _stmt_stack[-1].append(value_816)
                value_817 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_811, value_816)
                _stmt_stack[-1].append(value_817)
                value_818 = _Cell(value_817)
                _stmt_stack[-1].append(value_818)
                value_819 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_807, value_818)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_820 = state.global____npm_cache_packages_e149b34141797f1bdf_d78d0e4f7c.get()
                _stmt_stack[-1].append(value_820)
                value_821 = _Cell(value_820)
                _stmt_stack[-1].append(value_821)
                value_822 = _Cell("recordProcessor")
                _stmt_stack[-1].append(value_822)
                value_823 = _Cell(4.0)
                _stmt_stack[-1].append(value_823)
                value_824 = _Cell("(schema, ctx, _json, params) => {\n    const json = _json;\n    const def = schema._zod.def;\n    json.type = \"object\";\n    // For looseRecord with regex patterns, use patternProperties. This correctly represents \"only validate keys matching the pattern\" semantics and composes well with allOf (intersections)\n    const keyType = def.keyType;\n    const patterns = aggregateChecks(keyType).patterns;\n    if (def.mode === \"loose\" && patterns && patterns.size > 0) {\n        // Use patternProperties for looseRecord with regex patterns\n        const valueSchema = processSchema(def.valueType, ctx, {\n            ...params,\n            path: [...params.path, \"patternProperties\", \"*\"],\n        });\n        json.patternProperties = {};\n        for (const pattern of patterns) {\n            assignProp(json.patternProperties, exactPattern(pattern).source, valueSchema);\n        }\n    }\n    else {\n        // Default behavior: use propertyNames + additionalProperties\n        if (ctx.target === \"draft-07\" || ctx.target === \"draft-2020-12\") {\n            json.propertyNames = processSchema(def.keyType, ctx, {\n                ...params,\n                path: [...params.path, \"propertyNames\"],\n            });\n            let pending = pendingRecords.get(ctx);\n            if (!pending) {\n                pending = [];\n                pendingRecords.set(ctx, pending);\n                ctx.deferred.push(() => rewriteKeyNames(ctx));\n            }\n            pending.push(schema);\n        }\n        json.additionalProperties = processSchema(def.valueType, ctx, {\n            ...params,\n            path: [...params.path, \"additionalProperties\"],\n        });\n    }\n    // Add required for keys with discrete values (enum, literal, etc.)\n    const keyValues = keyType._zod.values;\n    // Every key shares one value schema, so an optional-in value makes the whole key set omittable on input. Output keeps them: the exhaustive branch assigns every key, even one whose value came back undefined.\n    const omittableOnInput = ctx.io === \"input\" && inputOptin(def.valueType) !== undefined;\n    if (keyValues && !def.partial && !omittableOnInput) {\n        const validKeyValues = [...keyValues].filter((v) => typeof v === \"string\" || typeof v === \"number\");\n        if (validKeyValues.length > 0) {\n            json.required = validKeyValues.map(String);\n        }\n    }\n}")
                _stmt_stack[-1].append(value_824)
                value_825 = _Cell(False)
                _stmt_stack[-1].append(value_825)
                value_826 = _Cell(True)
                _stmt_stack[-1].append(value_826)
                def value_827():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_e7b04da9eb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_827()
                    return _Function(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_e7b04da9eb, invoke, clone, state._function_code(unit_d20b8c3527a4.fn____npm_cache_packages_e149b34141797f1bdf_e7b04da9eb), (state, ))
                value_828 = _roots.keep(value_827())
                value_829 = _Cell(value_828)
                _stmt_stack[-1].append(value_829)
                value_830 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_822, value_823, value_824, value_825, value_826, value_829)
                _stmt_stack[-1].append(value_830)
                value_831 = _Cell(value_830)
                _stmt_stack[-1].append(value_831)
                value_832 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_821, value_831)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_833 = state.global____npm_cache_packages_e149b34141797f1bdf_c96f42f81d.get()
                _stmt_stack[-1].append(value_833)
                value_834 = _Cell(value_833)
                _stmt_stack[-1].append(value_834)
                value_835 = _Cell("nullableProcessor")
                _stmt_stack[-1].append(value_835)
                value_836 = _Cell(4.0)
                _stmt_stack[-1].append(value_836)
                value_837 = _Cell("(schema, ctx, json, params) => {\n    const def = schema._zod.def;\n    const inner = processSchema(def.innerType, ctx, params);\n    const seen = ctx.seen.get(schema);\n    if (ctx.target === \"openapi-3.0\") {\n        seen.ref = def.innerType;\n        json.nullable = true;\n    }\n    else {\n        json.anyOf = [inner, { type: \"null\" }];\n    }\n}")
                _stmt_stack[-1].append(value_837)
                value_838 = _Cell(False)
                _stmt_stack[-1].append(value_838)
                value_839 = _Cell(True)
                _stmt_stack[-1].append(value_839)
                def value_840():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_72a78d629e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_840()
                    return _Function(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_72a78d629e, invoke, clone, state._function_code(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_72a78d629e), (state, ))
                value_841 = _roots.keep(value_840())
                value_842 = _Cell(value_841)
                _stmt_stack[-1].append(value_842)
                value_843 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_835, value_836, value_837, value_838, value_839, value_842)
                _stmt_stack[-1].append(value_843)
                value_844 = _Cell(value_843)
                _stmt_stack[-1].append(value_844)
                value_845 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_834, value_844)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_846 = state.global____npm_cache_packages_e149b34141797f1bdf_be22314b3e.get()
                _stmt_stack[-1].append(value_846)
                value_847 = _Cell(value_846)
                _stmt_stack[-1].append(value_847)
                value_848 = _Cell("nonoptionalProcessor")
                _stmt_stack[-1].append(value_848)
                value_849 = _Cell(4.0)
                _stmt_stack[-1].append(value_849)
                value_850 = _Cell("(schema, ctx, _json, params) => {\n    const def = schema._zod.def;\n    processSchema(def.innerType, ctx, params);\n    const seen = ctx.seen.get(schema);\n    seen.ref = def.innerType;\n}")
                _stmt_stack[-1].append(value_850)
                value_851 = _Cell(False)
                _stmt_stack[-1].append(value_851)
                value_852 = _Cell(True)
                _stmt_stack[-1].append(value_852)
                def value_853():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_768572c004(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_853()
                    return _Function(unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_768572c004, invoke, clone, state._function_code(unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_768572c004), (state, ))
                value_854 = _roots.keep(value_853())
                value_855 = _Cell(value_854)
                _stmt_stack[-1].append(value_855)
                value_856 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_848, value_849, value_850, value_851, value_852, value_855)
                _stmt_stack[-1].append(value_856)
                value_857 = _Cell(value_856)
                _stmt_stack[-1].append(value_857)
                value_858 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_847, value_857)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_859 = state.global____npm_cache_packages_e149b34141797f1bdf_a07d1cc710.get()
                _stmt_stack[-1].append(value_859)
                value_860 = _Cell(value_859)
                _stmt_stack[-1].append(value_860)
                value_861 = _Cell("Symbol")
                _stmt_stack[-1].append(value_861)
                value_862 = _Cell(True)
                _stmt_stack[-1].append(value_862)
                value_863 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_861, value_862)
                _stmt_stack[-1].append(value_863)
                value_864 = _Cell(value_863)
                _stmt_stack[-1].append(value_864)
                value_865 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_865)
                value_866 = _Cell(value_865)
                _stmt_stack[-1].append(value_866)
                with _roots.heap.scope_context:
                    try:
                        value_867 = _Vector([], 0)
                        local_t2p_l355_f589554cb5_867 = _roots.bind(_Cell(value_867))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_869 = _roots.keep(local_t2p_l355_f589554cb5_867)
                    value_870 = value_869
                value_871 = _Cell(value_870)
                _stmt_stack[-1].append(value_871)
                value_872 = _Cell("Symbol")
                _stmt_stack[-1].append(value_872)
                value_873 = _Cell(True)
                _stmt_stack[-1].append(value_873)
                value_874 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_864, value_866, value_871, value_872, value_873)
                _stmt_stack[-1].append(value_874)
                value_875 = _Cell(value_874)
                _stmt_stack[-1].append(value_875)
                value_876 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_860, value_875)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_877 = state.global____npm_cache_packages_e149b34141797f1bdf_ad4a60cd2d.get()
                _stmt_stack[-1].append(value_877)
                value_878 = _Cell(value_877)
                _stmt_stack[-1].append(value_878)
                value_879 = _Cell("defaultProcessor")
                _stmt_stack[-1].append(value_879)
                value_880 = _Cell(4.0)
                _stmt_stack[-1].append(value_880)
                value_881 = _Cell("(schema, ctx, json, params) => {\n    const def = schema._zod.def;\n    processSchema(def.innerType, ctx, params);\n    const seen = ctx.seen.get(schema);\n    seen.ref = def.innerType;\n    const value = serializeDefaultValue(def.defaultValue, schema, ctx, json, params);\n    if (value !== UNREPRESENTABLE_DEFAULT)\n        json.default = value;\n}")
                _stmt_stack[-1].append(value_881)
                value_882 = _Cell(False)
                _stmt_stack[-1].append(value_882)
                value_883 = _Cell(True)
                _stmt_stack[-1].append(value_883)
                def value_884():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_8e65415169(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_884()
                    return _Function(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_8e65415169, invoke, clone, state._function_code(unit_edb8ce5ab22d.fn____npm_cache_packages_e149b34141797f1bdf_8e65415169), (state, ))
                value_885 = _roots.keep(value_884())
                value_886 = _Cell(value_885)
                _stmt_stack[-1].append(value_886)
                value_887 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_879, value_880, value_881, value_882, value_883, value_886)
                _stmt_stack[-1].append(value_887)
                value_888 = _Cell(value_887)
                _stmt_stack[-1].append(value_888)
                value_889 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_878, value_888)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_890 = state.global____npm_cache_packages_e149b34141797f1bdf_e9e4c41bad.get()
                _stmt_stack[-1].append(value_890)
                value_891 = _Cell(value_890)
                _stmt_stack[-1].append(value_891)
                value_892 = _Cell("prefaultProcessor")
                _stmt_stack[-1].append(value_892)
                value_893 = _Cell(4.0)
                _stmt_stack[-1].append(value_893)
                value_894 = _Cell("(schema, ctx, json, params) => {\n    const def = schema._zod.def;\n    processSchema(def.innerType, ctx, params);\n    const seen = ctx.seen.get(schema);\n    seen.ref = def.innerType;\n    if (ctx.io !== \"input\")\n        return;\n    const value = serializeDefaultValue(def.defaultValue, schema, ctx, json, params);\n    if (value !== UNREPRESENTABLE_DEFAULT)\n        json._prefault = value;\n}")
                _stmt_stack[-1].append(value_894)
                value_895 = _Cell(False)
                _stmt_stack[-1].append(value_895)
                value_896 = _Cell(True)
                _stmt_stack[-1].append(value_896)
                def value_897():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_8a7b406e47(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_897()
                    return _Function(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_8a7b406e47, invoke, clone, state._function_code(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_8a7b406e47), (state, ))
                value_898 = _roots.keep(value_897())
                value_899 = _Cell(value_898)
                _stmt_stack[-1].append(value_899)
                value_900 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_892, value_893, value_894, value_895, value_896, value_899)
                _stmt_stack[-1].append(value_900)
                value_901 = _Cell(value_900)
                _stmt_stack[-1].append(value_901)
                value_902 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_891, value_901)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_903 = state.global____npm_cache_packages_e149b34141797f1bdf_84753bbccc.get()
                _stmt_stack[-1].append(value_903)
                value_904 = _Cell(value_903)
                _stmt_stack[-1].append(value_904)
                value_905 = _Cell("catchProcessor")
                _stmt_stack[-1].append(value_905)
                value_906 = _Cell(4.0)
                _stmt_stack[-1].append(value_906)
                value_907 = _Cell("(schema, ctx, json, params) => {\n    const def = schema._zod.def;\n    processSchema(def.innerType, ctx, params);\n    const seen = ctx.seen.get(schema);\n    seen.ref = def.innerType;\n    let catchValue;\n    try {\n        catchValue = def.catchValue(undefined);\n    }\n    catch {\n        handleUnrepresentable(schema, ctx, json, params, \"Dynamic catch values are not supported in JSON Schema\");\n        return;\n    }\n    json.default = catchValue;\n}")
                _stmt_stack[-1].append(value_907)
                value_908 = _Cell(False)
                _stmt_stack[-1].append(value_908)
                value_909 = _Cell(True)
                _stmt_stack[-1].append(value_909)
                def value_910():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_6be031898a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_910()
                    return _Function(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_6be031898a, invoke, clone, state._function_code(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_6be031898a), (state, ))
                value_911 = _roots.keep(value_910())
                value_912 = _Cell(value_911)
                _stmt_stack[-1].append(value_912)
                value_913 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_905, value_906, value_907, value_908, value_909, value_912)
                _stmt_stack[-1].append(value_913)
                value_914 = _Cell(value_913)
                _stmt_stack[-1].append(value_914)
                value_915 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_904, value_914)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_916 = state.global____npm_cache_packages_e149b34141797f1bdf_c796aec999.get()
                _stmt_stack[-1].append(value_916)
                value_917 = _Cell(value_916)
                _stmt_stack[-1].append(value_917)
                value_918 = _Cell("pipeProcessor")
                _stmt_stack[-1].append(value_918)
                value_919 = _Cell(4.0)
                _stmt_stack[-1].append(value_919)
                value_920 = _Cell("(schema, ctx, _json, params) => {\n    const def = schema._zod.def;\n    const inIsTransform = def.in._zod.traits.has(\"$ZodTransform\");\n    const innerType = ctx.io === \"input\" ? (inIsTransform ? def.out : def.in) : def.out;\n    processSchema(innerType, ctx, params);\n    const seen = ctx.seen.get(schema);\n    seen.ref = innerType;\n}")
                _stmt_stack[-1].append(value_920)
                value_921 = _Cell(False)
                _stmt_stack[-1].append(value_921)
                value_922 = _Cell(True)
                _stmt_stack[-1].append(value_922)
                def value_923():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_335db26874(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_923()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_335db26874, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_335db26874), (state, ))
                value_924 = _roots.keep(value_923())
                value_925 = _Cell(value_924)
                _stmt_stack[-1].append(value_925)
                value_926 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_918, value_919, value_920, value_921, value_922, value_925)
                _stmt_stack[-1].append(value_926)
                value_927 = _Cell(value_926)
                _stmt_stack[-1].append(value_927)
                value_928 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_917, value_927)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_929 = state.global____npm_cache_packages_e149b34141797f1bdf_470c4efe85.get()
                _stmt_stack[-1].append(value_929)
                value_930 = _Cell(value_929)
                _stmt_stack[-1].append(value_930)
                value_931 = _Cell("readonlyProcessor")
                _stmt_stack[-1].append(value_931)
                value_932 = _Cell(4.0)
                _stmt_stack[-1].append(value_932)
                value_933 = _Cell("(schema, ctx, json, params) => {\n    const def = schema._zod.def;\n    processSchema(def.innerType, ctx, params);\n    const seen = ctx.seen.get(schema);\n    seen.ref = def.innerType;\n    json.readOnly = true;\n}")
                _stmt_stack[-1].append(value_933)
                value_934 = _Cell(False)
                _stmt_stack[-1].append(value_934)
                value_935 = _Cell(True)
                _stmt_stack[-1].append(value_935)
                def value_936():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_04e477fdab(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_936()
                    return _Function(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_04e477fdab, invoke, clone, state._function_code(unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_04e477fdab), (state, ))
                value_937 = _roots.keep(value_936())
                value_938 = _Cell(value_937)
                _stmt_stack[-1].append(value_938)
                value_939 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_931, value_932, value_933, value_934, value_935, value_938)
                _stmt_stack[-1].append(value_939)
                value_940 = _Cell(value_939)
                _stmt_stack[-1].append(value_940)
                value_941 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_930, value_940)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_942 = state.global____npm_cache_packages_e149b34141797f1bdf_9a59f2a00b.get()
                _stmt_stack[-1].append(value_942)
                value_943 = _Cell(value_942)
                _stmt_stack[-1].append(value_943)
                value_944 = _Cell("promiseProcessor")
                _stmt_stack[-1].append(value_944)
                value_945 = _Cell(4.0)
                _stmt_stack[-1].append(value_945)
                value_946 = _Cell("(schema, ctx, _json, params) => {\n    const def = schema._zod.def;\n    processSchema(def.innerType, ctx, params);\n    const seen = ctx.seen.get(schema);\n    seen.ref = def.innerType;\n}")
                _stmt_stack[-1].append(value_946)
                value_947 = _Cell(False)
                _stmt_stack[-1].append(value_947)
                value_948 = _Cell(True)
                _stmt_stack[-1].append(value_948)
                def value_949():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_af5d5e2bda(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_949()
                    return _Function(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_af5d5e2bda, invoke, clone, state._function_code(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_af5d5e2bda), (state, ))
                value_950 = _roots.keep(value_949())
                value_951 = _Cell(value_950)
                _stmt_stack[-1].append(value_951)
                value_952 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_944, value_945, value_946, value_947, value_948, value_951)
                _stmt_stack[-1].append(value_952)
                value_953 = _Cell(value_952)
                _stmt_stack[-1].append(value_953)
                value_954 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_943, value_953)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_955 = state.global____npm_cache_packages_e149b34141797f1bdf_59b76cc1d1.get()
                _stmt_stack[-1].append(value_955)
                value_956 = _Cell(value_955)
                _stmt_stack[-1].append(value_956)
                value_957 = _Cell("optionalProcessor")
                _stmt_stack[-1].append(value_957)
                value_958 = _Cell(4.0)
                _stmt_stack[-1].append(value_958)
                value_959 = _Cell("(schema, ctx, _json, params) => {\n    const def = schema._zod.def;\n    processSchema(def.innerType, ctx, params);\n    const seen = ctx.seen.get(schema);\n    seen.ref = def.innerType;\n}")
                _stmt_stack[-1].append(value_959)
                value_960 = _Cell(False)
                _stmt_stack[-1].append(value_960)
                value_961 = _Cell(True)
                _stmt_stack[-1].append(value_961)
                def value_962():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_903b0a7f2d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_962()
                    return _Function(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_903b0a7f2d, invoke, clone, state._function_code(unit_f63d3f466c78.fn____npm_cache_packages_e149b34141797f1bdf_903b0a7f2d), (state, ))
                value_963 = _roots.keep(value_962())
                value_964 = _Cell(value_963)
                _stmt_stack[-1].append(value_964)
                value_965 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_957, value_958, value_959, value_960, value_961, value_964)
                _stmt_stack[-1].append(value_965)
                value_966 = _Cell(value_965)
                _stmt_stack[-1].append(value_966)
                value_967 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_956, value_966)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_968 = state.global____npm_cache_packages_e149b34141797f1bdf_da4d0bfeac.get()
                _stmt_stack[-1].append(value_968)
                value_969 = _Cell(value_968)
                _stmt_stack[-1].append(value_969)
                value_970 = _Cell("lazyProcessor")
                _stmt_stack[-1].append(value_970)
                value_971 = _Cell(4.0)
                _stmt_stack[-1].append(value_971)
                value_972 = _Cell("(schema, ctx, _json, params) => {\n    const innerType = schema._zod.innerType;\n    processSchema(innerType, ctx, params);\n    const seen = ctx.seen.get(schema);\n    seen.ref = innerType;\n}")
                _stmt_stack[-1].append(value_972)
                value_973 = _Cell(False)
                _stmt_stack[-1].append(value_973)
                value_974 = _Cell(True)
                _stmt_stack[-1].append(value_974)
                def value_975():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_0f8223189d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_975()
                    return _Function(unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_0f8223189d, invoke, clone, state._function_code(unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_0f8223189d), (state, ))
                value_976 = _roots.keep(value_975())
                value_977 = _Cell(value_976)
                _stmt_stack[-1].append(value_977)
                value_978 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_970, value_971, value_972, value_973, value_974, value_977)
                _stmt_stack[-1].append(value_978)
                value_979 = _Cell(value_978)
                _stmt_stack[-1].append(value_979)
                value_980 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_969, value_979)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_981 = state.global____npm_cache_packages_e149b34141797f1bdf_9d08c8f596.get()
                _stmt_stack[-1].append(value_981)
                value_982 = _Cell(value_981)
                _stmt_stack[-1].append(value_982)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_983 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_983)
                        local_t2p_l356_bd67c8ae33_983 = value_983
                        _roots.scopes[-1].append(local_t2p_l356_bd67c8ae33_983)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_985 = local_t2p_l356_bd67c8ae33_983
                        value_986 = _Cell(value_985)
                        _stmt_stack[-1].append(value_986)
                        value_987 = _Cell("string")
                        _stmt_stack[-1].append(value_987)
                        value_988 = state.global____npm_cache_packages_e149b34141797f1bdf_43a859fb72.get()
                        _stmt_stack[-1].append(value_988)
                        value_989 = _Cell(value_988)
                        _stmt_stack[-1].append(value_989)
                        value_990 = _Cell("stringProcessor")
                        _stmt_stack[-1].append(value_990)
                        value_991 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_989, value_990)
                        _stmt_stack[-1].append(value_991)
                        value_992 = _Cell(value_991)
                        _stmt_stack[-1].append(value_992)
                        value_993 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_986, value_987, value_992)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_994 = local_t2p_l356_bd67c8ae33_983
                        value_995 = _Cell(value_994)
                        _stmt_stack[-1].append(value_995)
                        value_996 = _Cell("number")
                        _stmt_stack[-1].append(value_996)
                        value_997 = state.global____npm_cache_packages_e149b34141797f1bdf_331f0c5819.get()
                        _stmt_stack[-1].append(value_997)
                        value_998 = _Cell(value_997)
                        _stmt_stack[-1].append(value_998)
                        value_999 = _Cell("numberProcessor")
                        _stmt_stack[-1].append(value_999)
                        value_1000 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_998, value_999)
                        _stmt_stack[-1].append(value_1000)
                        value_1001 = _Cell(value_1000)
                        _stmt_stack[-1].append(value_1001)
                        value_1002 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_995, value_996, value_1001)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1003 = local_t2p_l356_bd67c8ae33_983
                        value_1004 = _Cell(value_1003)
                        _stmt_stack[-1].append(value_1004)
                        value_1005 = _Cell("boolean")
                        _stmt_stack[-1].append(value_1005)
                        value_1006 = state.global____npm_cache_packages_e149b34141797f1bdf_3e09fa595f.get()
                        _stmt_stack[-1].append(value_1006)
                        value_1007 = _Cell(value_1006)
                        _stmt_stack[-1].append(value_1007)
                        value_1008 = _Cell("booleanProcessor")
                        _stmt_stack[-1].append(value_1008)
                        value_1009 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1007, value_1008)
                        _stmt_stack[-1].append(value_1009)
                        value_1010 = _Cell(value_1009)
                        _stmt_stack[-1].append(value_1010)
                        value_1011 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1004, value_1005, value_1010)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1012 = local_t2p_l356_bd67c8ae33_983
                        value_1013 = _Cell(value_1012)
                        _stmt_stack[-1].append(value_1013)
                        value_1014 = _Cell("bigint")
                        _stmt_stack[-1].append(value_1014)
                        value_1015 = state.global____npm_cache_packages_e149b34141797f1bdf_72d5435ba5.get()
                        _stmt_stack[-1].append(value_1015)
                        value_1016 = _Cell(value_1015)
                        _stmt_stack[-1].append(value_1016)
                        value_1017 = _Cell("bigintProcessor")
                        _stmt_stack[-1].append(value_1017)
                        value_1018 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1016, value_1017)
                        _stmt_stack[-1].append(value_1018)
                        value_1019 = _Cell(value_1018)
                        _stmt_stack[-1].append(value_1019)
                        value_1020 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1013, value_1014, value_1019)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1021 = local_t2p_l356_bd67c8ae33_983
                        value_1022 = _Cell(value_1021)
                        _stmt_stack[-1].append(value_1022)
                        value_1023 = _Cell("symbol")
                        _stmt_stack[-1].append(value_1023)
                        value_1024 = state.global____npm_cache_packages_e149b34141797f1bdf_4d9c7c566d.get()
                        _stmt_stack[-1].append(value_1024)
                        value_1025 = _Cell(value_1024)
                        _stmt_stack[-1].append(value_1025)
                        value_1026 = _Cell("symbolProcessor")
                        _stmt_stack[-1].append(value_1026)
                        value_1027 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1025, value_1026)
                        _stmt_stack[-1].append(value_1027)
                        value_1028 = _Cell(value_1027)
                        _stmt_stack[-1].append(value_1028)
                        value_1029 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1022, value_1023, value_1028)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1030 = local_t2p_l356_bd67c8ae33_983
                        value_1031 = _Cell(value_1030)
                        _stmt_stack[-1].append(value_1031)
                        value_1032 = _Cell("null")
                        _stmt_stack[-1].append(value_1032)
                        value_1033 = state.global____npm_cache_packages_e149b34141797f1bdf_be768825ec.get()
                        _stmt_stack[-1].append(value_1033)
                        value_1034 = _Cell(value_1033)
                        _stmt_stack[-1].append(value_1034)
                        value_1035 = _Cell("nullProcessor")
                        _stmt_stack[-1].append(value_1035)
                        value_1036 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1034, value_1035)
                        _stmt_stack[-1].append(value_1036)
                        value_1037 = _Cell(value_1036)
                        _stmt_stack[-1].append(value_1037)
                        value_1038 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1031, value_1032, value_1037)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1039 = local_t2p_l356_bd67c8ae33_983
                        value_1040 = _Cell(value_1039)
                        _stmt_stack[-1].append(value_1040)
                        value_1041 = _Cell("undefined")
                        _stmt_stack[-1].append(value_1041)
                        value_1042 = state.global____npm_cache_packages_e149b34141797f1bdf_09d2d9ea50.get()
                        _stmt_stack[-1].append(value_1042)
                        value_1043 = _Cell(value_1042)
                        _stmt_stack[-1].append(value_1043)
                        value_1044 = _Cell("undefinedProcessor")
                        _stmt_stack[-1].append(value_1044)
                        value_1045 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1043, value_1044)
                        _stmt_stack[-1].append(value_1045)
                        value_1046 = _Cell(value_1045)
                        _stmt_stack[-1].append(value_1046)
                        value_1047 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1040, value_1041, value_1046)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1048 = local_t2p_l356_bd67c8ae33_983
                        value_1049 = _Cell(value_1048)
                        _stmt_stack[-1].append(value_1049)
                        value_1050 = _Cell("void")
                        _stmt_stack[-1].append(value_1050)
                        value_1051 = state.global____npm_cache_packages_e149b34141797f1bdf_13fbdc3310.get()
                        _stmt_stack[-1].append(value_1051)
                        value_1052 = _Cell(value_1051)
                        _stmt_stack[-1].append(value_1052)
                        value_1053 = _Cell("voidProcessor")
                        _stmt_stack[-1].append(value_1053)
                        value_1054 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1052, value_1053)
                        _stmt_stack[-1].append(value_1054)
                        value_1055 = _Cell(value_1054)
                        _stmt_stack[-1].append(value_1055)
                        value_1056 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1049, value_1050, value_1055)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1057 = local_t2p_l356_bd67c8ae33_983
                        value_1058 = _Cell(value_1057)
                        _stmt_stack[-1].append(value_1058)
                        value_1059 = _Cell("never")
                        _stmt_stack[-1].append(value_1059)
                        value_1060 = state.global____npm_cache_packages_e149b34141797f1bdf_1ae7c2d0c3.get()
                        _stmt_stack[-1].append(value_1060)
                        value_1061 = _Cell(value_1060)
                        _stmt_stack[-1].append(value_1061)
                        value_1062 = _Cell("neverProcessor")
                        _stmt_stack[-1].append(value_1062)
                        value_1063 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1061, value_1062)
                        _stmt_stack[-1].append(value_1063)
                        value_1064 = _Cell(value_1063)
                        _stmt_stack[-1].append(value_1064)
                        value_1065 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1058, value_1059, value_1064)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1066 = local_t2p_l356_bd67c8ae33_983
                        value_1067 = _Cell(value_1066)
                        _stmt_stack[-1].append(value_1067)
                        value_1068 = _Cell("any")
                        _stmt_stack[-1].append(value_1068)
                        value_1069 = state.global____npm_cache_packages_e149b34141797f1bdf_1130883b3e.get()
                        _stmt_stack[-1].append(value_1069)
                        value_1070 = _Cell(value_1069)
                        _stmt_stack[-1].append(value_1070)
                        value_1071 = _Cell("anyProcessor")
                        _stmt_stack[-1].append(value_1071)
                        value_1072 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1070, value_1071)
                        _stmt_stack[-1].append(value_1072)
                        value_1073 = _Cell(value_1072)
                        _stmt_stack[-1].append(value_1073)
                        value_1074 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1067, value_1068, value_1073)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1075 = local_t2p_l356_bd67c8ae33_983
                        value_1076 = _Cell(value_1075)
                        _stmt_stack[-1].append(value_1076)
                        value_1077 = _Cell("unknown")
                        _stmt_stack[-1].append(value_1077)
                        value_1078 = state.global____npm_cache_packages_e149b34141797f1bdf_1654277d1d.get()
                        _stmt_stack[-1].append(value_1078)
                        value_1079 = _Cell(value_1078)
                        _stmt_stack[-1].append(value_1079)
                        value_1080 = _Cell("unknownProcessor")
                        _stmt_stack[-1].append(value_1080)
                        value_1081 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1079, value_1080)
                        _stmt_stack[-1].append(value_1081)
                        value_1082 = _Cell(value_1081)
                        _stmt_stack[-1].append(value_1082)
                        value_1083 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1076, value_1077, value_1082)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1084 = local_t2p_l356_bd67c8ae33_983
                        value_1085 = _Cell(value_1084)
                        _stmt_stack[-1].append(value_1085)
                        value_1086 = _Cell("date")
                        _stmt_stack[-1].append(value_1086)
                        value_1087 = state.global____npm_cache_packages_e149b34141797f1bdf_8225db21cb.get()
                        _stmt_stack[-1].append(value_1087)
                        value_1088 = _Cell(value_1087)
                        _stmt_stack[-1].append(value_1088)
                        value_1089 = _Cell("dateProcessor")
                        _stmt_stack[-1].append(value_1089)
                        value_1090 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1088, value_1089)
                        _stmt_stack[-1].append(value_1090)
                        value_1091 = _Cell(value_1090)
                        _stmt_stack[-1].append(value_1091)
                        value_1092 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1085, value_1086, value_1091)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1093 = local_t2p_l356_bd67c8ae33_983
                        value_1094 = _Cell(value_1093)
                        _stmt_stack[-1].append(value_1094)
                        value_1095 = _Cell("enum")
                        _stmt_stack[-1].append(value_1095)
                        value_1096 = state.global____npm_cache_packages_e149b34141797f1bdf_87356e88de.get()
                        _stmt_stack[-1].append(value_1096)
                        value_1097 = _Cell(value_1096)
                        _stmt_stack[-1].append(value_1097)
                        value_1098 = _Cell("enumProcessor")
                        _stmt_stack[-1].append(value_1098)
                        value_1099 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1097, value_1098)
                        _stmt_stack[-1].append(value_1099)
                        value_1100 = _Cell(value_1099)
                        _stmt_stack[-1].append(value_1100)
                        value_1101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1094, value_1095, value_1100)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1102 = local_t2p_l356_bd67c8ae33_983
                        value_1103 = _Cell(value_1102)
                        _stmt_stack[-1].append(value_1103)
                        value_1104 = _Cell("literal")
                        _stmt_stack[-1].append(value_1104)
                        value_1105 = state.global____npm_cache_packages_e149b34141797f1bdf_d6abc7d22e.get()
                        _stmt_stack[-1].append(value_1105)
                        value_1106 = _Cell(value_1105)
                        _stmt_stack[-1].append(value_1106)
                        value_1107 = _Cell("literalProcessor")
                        _stmt_stack[-1].append(value_1107)
                        value_1108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1106, value_1107)
                        _stmt_stack[-1].append(value_1108)
                        value_1109 = _Cell(value_1108)
                        _stmt_stack[-1].append(value_1109)
                        value_1110 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1103, value_1104, value_1109)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1111 = local_t2p_l356_bd67c8ae33_983
                        value_1112 = _Cell(value_1111)
                        _stmt_stack[-1].append(value_1112)
                        value_1113 = _Cell("nan")
                        _stmt_stack[-1].append(value_1113)
                        value_1114 = state.global____npm_cache_packages_e149b34141797f1bdf_4414e96a18.get()
                        _stmt_stack[-1].append(value_1114)
                        value_1115 = _Cell(value_1114)
                        _stmt_stack[-1].append(value_1115)
                        value_1116 = _Cell("nanProcessor")
                        _stmt_stack[-1].append(value_1116)
                        value_1117 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1115, value_1116)
                        _stmt_stack[-1].append(value_1117)
                        value_1118 = _Cell(value_1117)
                        _stmt_stack[-1].append(value_1118)
                        value_1119 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1112, value_1113, value_1118)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1120 = local_t2p_l356_bd67c8ae33_983
                        value_1121 = _Cell(value_1120)
                        _stmt_stack[-1].append(value_1121)
                        value_1122 = _Cell("template_literal")
                        _stmt_stack[-1].append(value_1122)
                        value_1123 = state.global____npm_cache_packages_e149b34141797f1bdf_626cd07ee4.get()
                        _stmt_stack[-1].append(value_1123)
                        value_1124 = _Cell(value_1123)
                        _stmt_stack[-1].append(value_1124)
                        value_1125 = _Cell("templateLiteralProcessor")
                        _stmt_stack[-1].append(value_1125)
                        value_1126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1124, value_1125)
                        _stmt_stack[-1].append(value_1126)
                        value_1127 = _Cell(value_1126)
                        _stmt_stack[-1].append(value_1127)
                        value_1128 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1121, value_1122, value_1127)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1129 = local_t2p_l356_bd67c8ae33_983
                        value_1130 = _Cell(value_1129)
                        _stmt_stack[-1].append(value_1130)
                        value_1131 = _Cell("file")
                        _stmt_stack[-1].append(value_1131)
                        value_1132 = state.global____npm_cache_packages_e149b34141797f1bdf_93c8251f4c.get()
                        _stmt_stack[-1].append(value_1132)
                        value_1133 = _Cell(value_1132)
                        _stmt_stack[-1].append(value_1133)
                        value_1134 = _Cell("fileProcessor")
                        _stmt_stack[-1].append(value_1134)
                        value_1135 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1133, value_1134)
                        _stmt_stack[-1].append(value_1135)
                        value_1136 = _Cell(value_1135)
                        _stmt_stack[-1].append(value_1136)
                        value_1137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1130, value_1131, value_1136)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1138 = local_t2p_l356_bd67c8ae33_983
                        value_1139 = _Cell(value_1138)
                        _stmt_stack[-1].append(value_1139)
                        value_1140 = _Cell("success")
                        _stmt_stack[-1].append(value_1140)
                        value_1141 = state.global____npm_cache_packages_e149b34141797f1bdf_b6c7b55abf.get()
                        _stmt_stack[-1].append(value_1141)
                        value_1142 = _Cell(value_1141)
                        _stmt_stack[-1].append(value_1142)
                        value_1143 = _Cell("successProcessor")
                        _stmt_stack[-1].append(value_1143)
                        value_1144 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1142, value_1143)
                        _stmt_stack[-1].append(value_1144)
                        value_1145 = _Cell(value_1144)
                        _stmt_stack[-1].append(value_1145)
                        value_1146 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1139, value_1140, value_1145)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1147 = local_t2p_l356_bd67c8ae33_983
                        value_1148 = _Cell(value_1147)
                        _stmt_stack[-1].append(value_1148)
                        value_1149 = _Cell("custom")
                        _stmt_stack[-1].append(value_1149)
                        value_1150 = state.global____npm_cache_packages_e149b34141797f1bdf_02310a441e.get()
                        _stmt_stack[-1].append(value_1150)
                        value_1151 = _Cell(value_1150)
                        _stmt_stack[-1].append(value_1151)
                        value_1152 = _Cell("customProcessor")
                        _stmt_stack[-1].append(value_1152)
                        value_1153 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1151, value_1152)
                        _stmt_stack[-1].append(value_1153)
                        value_1154 = _Cell(value_1153)
                        _stmt_stack[-1].append(value_1154)
                        value_1155 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1148, value_1149, value_1154)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1156 = local_t2p_l356_bd67c8ae33_983
                        value_1157 = _Cell(value_1156)
                        _stmt_stack[-1].append(value_1157)
                        value_1158 = _Cell("function")
                        _stmt_stack[-1].append(value_1158)
                        value_1159 = state.global____npm_cache_packages_e149b34141797f1bdf_8931c9b308.get()
                        _stmt_stack[-1].append(value_1159)
                        value_1160 = _Cell(value_1159)
                        _stmt_stack[-1].append(value_1160)
                        value_1161 = _Cell("functionProcessor")
                        _stmt_stack[-1].append(value_1161)
                        value_1162 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1160, value_1161)
                        _stmt_stack[-1].append(value_1162)
                        value_1163 = _Cell(value_1162)
                        _stmt_stack[-1].append(value_1163)
                        value_1164 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1157, value_1158, value_1163)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1165 = local_t2p_l356_bd67c8ae33_983
                        value_1166 = _Cell(value_1165)
                        _stmt_stack[-1].append(value_1166)
                        value_1167 = _Cell("transform")
                        _stmt_stack[-1].append(value_1167)
                        value_1168 = state.global____npm_cache_packages_e149b34141797f1bdf_4dff3b774a.get()
                        _stmt_stack[-1].append(value_1168)
                        value_1169 = _Cell(value_1168)
                        _stmt_stack[-1].append(value_1169)
                        value_1170 = _Cell("transformProcessor")
                        _stmt_stack[-1].append(value_1170)
                        value_1171 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1169, value_1170)
                        _stmt_stack[-1].append(value_1171)
                        value_1172 = _Cell(value_1171)
                        _stmt_stack[-1].append(value_1172)
                        value_1173 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1166, value_1167, value_1172)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1174 = local_t2p_l356_bd67c8ae33_983
                        value_1175 = _Cell(value_1174)
                        _stmt_stack[-1].append(value_1175)
                        value_1176 = _Cell("map")
                        _stmt_stack[-1].append(value_1176)
                        value_1177 = state.global____npm_cache_packages_e149b34141797f1bdf_d7ae5b4f8e.get()
                        _stmt_stack[-1].append(value_1177)
                        value_1178 = _Cell(value_1177)
                        _stmt_stack[-1].append(value_1178)
                        value_1179 = _Cell("mapProcessor")
                        _stmt_stack[-1].append(value_1179)
                        value_1180 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1178, value_1179)
                        _stmt_stack[-1].append(value_1180)
                        value_1181 = _Cell(value_1180)
                        _stmt_stack[-1].append(value_1181)
                        value_1182 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1175, value_1176, value_1181)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1183 = local_t2p_l356_bd67c8ae33_983
                        value_1184 = _Cell(value_1183)
                        _stmt_stack[-1].append(value_1184)
                        value_1185 = _Cell("set")
                        _stmt_stack[-1].append(value_1185)
                        value_1186 = state.global____npm_cache_packages_e149b34141797f1bdf_5471bdb1b3.get()
                        _stmt_stack[-1].append(value_1186)
                        value_1187 = _Cell(value_1186)
                        _stmt_stack[-1].append(value_1187)
                        value_1188 = _Cell("setProcessor")
                        _stmt_stack[-1].append(value_1188)
                        value_1189 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1187, value_1188)
                        _stmt_stack[-1].append(value_1189)
                        value_1190 = _Cell(value_1189)
                        _stmt_stack[-1].append(value_1190)
                        value_1191 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1184, value_1185, value_1190)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1192 = local_t2p_l356_bd67c8ae33_983
                        value_1193 = _Cell(value_1192)
                        _stmt_stack[-1].append(value_1193)
                        value_1194 = _Cell("array")
                        _stmt_stack[-1].append(value_1194)
                        value_1195 = state.global____npm_cache_packages_e149b34141797f1bdf_102a6b3b77.get()
                        _stmt_stack[-1].append(value_1195)
                        value_1196 = _Cell(value_1195)
                        _stmt_stack[-1].append(value_1196)
                        value_1197 = _Cell("arrayProcessor")
                        _stmt_stack[-1].append(value_1197)
                        value_1198 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1196, value_1197)
                        _stmt_stack[-1].append(value_1198)
                        value_1199 = _Cell(value_1198)
                        _stmt_stack[-1].append(value_1199)
                        value_1200 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1193, value_1194, value_1199)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1201 = local_t2p_l356_bd67c8ae33_983
                        value_1202 = _Cell(value_1201)
                        _stmt_stack[-1].append(value_1202)
                        value_1203 = _Cell("object")
                        _stmt_stack[-1].append(value_1203)
                        value_1204 = state.global____npm_cache_packages_e149b34141797f1bdf_1fa69b5aa8.get()
                        _stmt_stack[-1].append(value_1204)
                        value_1205 = _Cell(value_1204)
                        _stmt_stack[-1].append(value_1205)
                        value_1206 = _Cell("objectProcessor")
                        _stmt_stack[-1].append(value_1206)
                        value_1207 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1205, value_1206)
                        _stmt_stack[-1].append(value_1207)
                        value_1208 = _Cell(value_1207)
                        _stmt_stack[-1].append(value_1208)
                        value_1209 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1202, value_1203, value_1208)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1210 = local_t2p_l356_bd67c8ae33_983
                        value_1211 = _Cell(value_1210)
                        _stmt_stack[-1].append(value_1211)
                        value_1212 = _Cell("union")
                        _stmt_stack[-1].append(value_1212)
                        value_1213 = state.global____npm_cache_packages_e149b34141797f1bdf_55ef5b3669.get()
                        _stmt_stack[-1].append(value_1213)
                        value_1214 = _Cell(value_1213)
                        _stmt_stack[-1].append(value_1214)
                        value_1215 = _Cell("unionProcessor")
                        _stmt_stack[-1].append(value_1215)
                        value_1216 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1214, value_1215)
                        _stmt_stack[-1].append(value_1216)
                        value_1217 = _Cell(value_1216)
                        _stmt_stack[-1].append(value_1217)
                        value_1218 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1211, value_1212, value_1217)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1219 = local_t2p_l356_bd67c8ae33_983
                        value_1220 = _Cell(value_1219)
                        _stmt_stack[-1].append(value_1220)
                        value_1221 = _Cell("intersection")
                        _stmt_stack[-1].append(value_1221)
                        value_1222 = state.global____npm_cache_packages_e149b34141797f1bdf_5b20f32de4.get()
                        _stmt_stack[-1].append(value_1222)
                        value_1223 = _Cell(value_1222)
                        _stmt_stack[-1].append(value_1223)
                        value_1224 = _Cell("intersectionProcessor")
                        _stmt_stack[-1].append(value_1224)
                        value_1225 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1223, value_1224)
                        _stmt_stack[-1].append(value_1225)
                        value_1226 = _Cell(value_1225)
                        _stmt_stack[-1].append(value_1226)
                        value_1227 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1220, value_1221, value_1226)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1228 = local_t2p_l356_bd67c8ae33_983
                        value_1229 = _Cell(value_1228)
                        _stmt_stack[-1].append(value_1229)
                        value_1230 = _Cell("tuple")
                        _stmt_stack[-1].append(value_1230)
                        value_1231 = state.global____npm_cache_packages_e149b34141797f1bdf_37ab14420b.get()
                        _stmt_stack[-1].append(value_1231)
                        value_1232 = _Cell(value_1231)
                        _stmt_stack[-1].append(value_1232)
                        value_1233 = _Cell("tupleProcessor")
                        _stmt_stack[-1].append(value_1233)
                        value_1234 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1232, value_1233)
                        _stmt_stack[-1].append(value_1234)
                        value_1235 = _Cell(value_1234)
                        _stmt_stack[-1].append(value_1235)
                        value_1236 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1229, value_1230, value_1235)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1237 = local_t2p_l356_bd67c8ae33_983
                        value_1238 = _Cell(value_1237)
                        _stmt_stack[-1].append(value_1238)
                        value_1239 = _Cell("record")
                        _stmt_stack[-1].append(value_1239)
                        value_1240 = state.global____npm_cache_packages_e149b34141797f1bdf_d78d0e4f7c.get()
                        _stmt_stack[-1].append(value_1240)
                        value_1241 = _Cell(value_1240)
                        _stmt_stack[-1].append(value_1241)
                        value_1242 = _Cell("recordProcessor")
                        _stmt_stack[-1].append(value_1242)
                        value_1243 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1241, value_1242)
                        _stmt_stack[-1].append(value_1243)
                        value_1244 = _Cell(value_1243)
                        _stmt_stack[-1].append(value_1244)
                        value_1245 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1238, value_1239, value_1244)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1246 = local_t2p_l356_bd67c8ae33_983
                        value_1247 = _Cell(value_1246)
                        _stmt_stack[-1].append(value_1247)
                        value_1248 = _Cell("nullable")
                        _stmt_stack[-1].append(value_1248)
                        value_1249 = state.global____npm_cache_packages_e149b34141797f1bdf_c96f42f81d.get()
                        _stmt_stack[-1].append(value_1249)
                        value_1250 = _Cell(value_1249)
                        _stmt_stack[-1].append(value_1250)
                        value_1251 = _Cell("nullableProcessor")
                        _stmt_stack[-1].append(value_1251)
                        value_1252 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1250, value_1251)
                        _stmt_stack[-1].append(value_1252)
                        value_1253 = _Cell(value_1252)
                        _stmt_stack[-1].append(value_1253)
                        value_1254 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1247, value_1248, value_1253)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1255 = local_t2p_l356_bd67c8ae33_983
                        value_1256 = _Cell(value_1255)
                        _stmt_stack[-1].append(value_1256)
                        value_1257 = _Cell("nonoptional")
                        _stmt_stack[-1].append(value_1257)
                        value_1258 = state.global____npm_cache_packages_e149b34141797f1bdf_be22314b3e.get()
                        _stmt_stack[-1].append(value_1258)
                        value_1259 = _Cell(value_1258)
                        _stmt_stack[-1].append(value_1259)
                        value_1260 = _Cell("nonoptionalProcessor")
                        _stmt_stack[-1].append(value_1260)
                        value_1261 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1259, value_1260)
                        _stmt_stack[-1].append(value_1261)
                        value_1262 = _Cell(value_1261)
                        _stmt_stack[-1].append(value_1262)
                        value_1263 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1256, value_1257, value_1262)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1264 = local_t2p_l356_bd67c8ae33_983
                        value_1265 = _Cell(value_1264)
                        _stmt_stack[-1].append(value_1265)
                        value_1266 = _Cell("default")
                        _stmt_stack[-1].append(value_1266)
                        value_1267 = state.global____npm_cache_packages_e149b34141797f1bdf_ad4a60cd2d.get()
                        _stmt_stack[-1].append(value_1267)
                        value_1268 = _Cell(value_1267)
                        _stmt_stack[-1].append(value_1268)
                        value_1269 = _Cell("defaultProcessor")
                        _stmt_stack[-1].append(value_1269)
                        value_1270 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1268, value_1269)
                        _stmt_stack[-1].append(value_1270)
                        value_1271 = _Cell(value_1270)
                        _stmt_stack[-1].append(value_1271)
                        value_1272 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1265, value_1266, value_1271)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1273 = local_t2p_l356_bd67c8ae33_983
                        value_1274 = _Cell(value_1273)
                        _stmt_stack[-1].append(value_1274)
                        value_1275 = _Cell("prefault")
                        _stmt_stack[-1].append(value_1275)
                        value_1276 = state.global____npm_cache_packages_e149b34141797f1bdf_e9e4c41bad.get()
                        _stmt_stack[-1].append(value_1276)
                        value_1277 = _Cell(value_1276)
                        _stmt_stack[-1].append(value_1277)
                        value_1278 = _Cell("prefaultProcessor")
                        _stmt_stack[-1].append(value_1278)
                        value_1279 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1277, value_1278)
                        _stmt_stack[-1].append(value_1279)
                        value_1280 = _Cell(value_1279)
                        _stmt_stack[-1].append(value_1280)
                        value_1281 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1274, value_1275, value_1280)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1282 = local_t2p_l356_bd67c8ae33_983
                        value_1283 = _Cell(value_1282)
                        _stmt_stack[-1].append(value_1283)
                        value_1284 = _Cell("catch")
                        _stmt_stack[-1].append(value_1284)
                        value_1285 = state.global____npm_cache_packages_e149b34141797f1bdf_84753bbccc.get()
                        _stmt_stack[-1].append(value_1285)
                        value_1286 = _Cell(value_1285)
                        _stmt_stack[-1].append(value_1286)
                        value_1287 = _Cell("catchProcessor")
                        _stmt_stack[-1].append(value_1287)
                        value_1288 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1286, value_1287)
                        _stmt_stack[-1].append(value_1288)
                        value_1289 = _Cell(value_1288)
                        _stmt_stack[-1].append(value_1289)
                        value_1290 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1283, value_1284, value_1289)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1291 = local_t2p_l356_bd67c8ae33_983
                        value_1292 = _Cell(value_1291)
                        _stmt_stack[-1].append(value_1292)
                        value_1293 = _Cell("pipe")
                        _stmt_stack[-1].append(value_1293)
                        value_1294 = state.global____npm_cache_packages_e149b34141797f1bdf_c796aec999.get()
                        _stmt_stack[-1].append(value_1294)
                        value_1295 = _Cell(value_1294)
                        _stmt_stack[-1].append(value_1295)
                        value_1296 = _Cell("pipeProcessor")
                        _stmt_stack[-1].append(value_1296)
                        value_1297 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1295, value_1296)
                        _stmt_stack[-1].append(value_1297)
                        value_1298 = _Cell(value_1297)
                        _stmt_stack[-1].append(value_1298)
                        value_1299 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1292, value_1293, value_1298)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1300 = local_t2p_l356_bd67c8ae33_983
                        value_1301 = _Cell(value_1300)
                        _stmt_stack[-1].append(value_1301)
                        value_1302 = _Cell("readonly")
                        _stmt_stack[-1].append(value_1302)
                        value_1303 = state.global____npm_cache_packages_e149b34141797f1bdf_470c4efe85.get()
                        _stmt_stack[-1].append(value_1303)
                        value_1304 = _Cell(value_1303)
                        _stmt_stack[-1].append(value_1304)
                        value_1305 = _Cell("readonlyProcessor")
                        _stmt_stack[-1].append(value_1305)
                        value_1306 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1304, value_1305)
                        _stmt_stack[-1].append(value_1306)
                        value_1307 = _Cell(value_1306)
                        _stmt_stack[-1].append(value_1307)
                        value_1308 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1301, value_1302, value_1307)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1309 = local_t2p_l356_bd67c8ae33_983
                        value_1310 = _Cell(value_1309)
                        _stmt_stack[-1].append(value_1310)
                        value_1311 = _Cell("promise")
                        _stmt_stack[-1].append(value_1311)
                        value_1312 = state.global____npm_cache_packages_e149b34141797f1bdf_9a59f2a00b.get()
                        _stmt_stack[-1].append(value_1312)
                        value_1313 = _Cell(value_1312)
                        _stmt_stack[-1].append(value_1313)
                        value_1314 = _Cell("promiseProcessor")
                        _stmt_stack[-1].append(value_1314)
                        value_1315 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1313, value_1314)
                        _stmt_stack[-1].append(value_1315)
                        value_1316 = _Cell(value_1315)
                        _stmt_stack[-1].append(value_1316)
                        value_1317 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1310, value_1311, value_1316)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1318 = local_t2p_l356_bd67c8ae33_983
                        value_1319 = _Cell(value_1318)
                        _stmt_stack[-1].append(value_1319)
                        value_1320 = _Cell("optional")
                        _stmt_stack[-1].append(value_1320)
                        value_1321 = state.global____npm_cache_packages_e149b34141797f1bdf_59b76cc1d1.get()
                        _stmt_stack[-1].append(value_1321)
                        value_1322 = _Cell(value_1321)
                        _stmt_stack[-1].append(value_1322)
                        value_1323 = _Cell("optionalProcessor")
                        _stmt_stack[-1].append(value_1323)
                        value_1324 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1322, value_1323)
                        _stmt_stack[-1].append(value_1324)
                        value_1325 = _Cell(value_1324)
                        _stmt_stack[-1].append(value_1325)
                        value_1326 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1319, value_1320, value_1325)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1327 = local_t2p_l356_bd67c8ae33_983
                        value_1328 = _Cell(value_1327)
                        _stmt_stack[-1].append(value_1328)
                        value_1329 = _Cell("lazy")
                        _stmt_stack[-1].append(value_1329)
                        value_1330 = state.global____npm_cache_packages_e149b34141797f1bdf_da4d0bfeac.get()
                        _stmt_stack[-1].append(value_1330)
                        value_1331 = _Cell(value_1330)
                        _stmt_stack[-1].append(value_1331)
                        value_1332 = _Cell("lazyProcessor")
                        _stmt_stack[-1].append(value_1332)
                        value_1333 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1331, value_1332)
                        _stmt_stack[-1].append(value_1333)
                        value_1334 = _Cell(value_1333)
                        _stmt_stack[-1].append(value_1334)
                        value_1335 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1328, value_1329, value_1334)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1336 = local_t2p_l356_bd67c8ae33_983
                    value_1337 = value_1336
                value_1338 = _Cell(value_1337)
                _stmt_stack[-1].append(value_1338)
                value_1339 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_982, value_1338)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aef0f62f14 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aef0f62f14(state, local_t2p_l448_5962b1b3fa_0, local_t2p_l449_a4336b834a_1, local_t2p_l450_ac16e4845a_2, local_t2p_l451_be64301109_3, local_t2p_l452_bb5b1c697e_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aef0f62f14"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aef0f62f14, unit_c5fed1039dd5, unit_f26a1ec7ea14
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aef0f62f14:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_4 as unit_f26a1ec7ea14
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aef0f62f14 = True
    with state._heap.frame(state, (local_t2p_l448_5962b1b3fa_0, local_t2p_l449_a4336b834a_1, local_t2p_l450_ac16e4845a_2, local_t2p_l451_be64301109_3, local_t2p_l452_bb5b1c697e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l448_5962b1b3fa_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l452_bb5b1c697e_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l449_a4336b834a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l450_ac16e4845a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l452_bb5b1c697e_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_63e4c20c60(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e77a929e5d = False
def fn____npm_cache_packages_e149b34141797f1bdf_e77a929e5d(state, local_t2p_l707_808941561b_0, local_t2p_l708_5e30f2c0b4_1, local_t2p_l709_b1faa52625_2, local_t2p_l710_4392852b6a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e77a929e5d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e77a929e5d, unit_3d0c4d3b503e, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e77a929e5d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e77a929e5d = True
    with state._heap.frame(state, (local_t2p_l707_808941561b_0, local_t2p_l708_5e30f2c0b4_1, local_t2p_l709_b1faa52625_2, local_t2p_l710_4392852b6a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l711_e6ca9a797e_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l711_e6ca9a797e_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l711_e6ca9a797e_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("multipleOf")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l710_4392852b6a_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_8, value_9, value_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = local_t2p_l711_e6ca9a797e_5
                    value_14 = value_13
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_667108db3e = False
def fn____npm_cache_packages_e149b34141797f1bdf_667108db3e(state, local_t2p_l913_fad8ad5d81_0, local_t2p_l914_cc39e8f058_1, local_t2p_l915_8f4ac80bf9_2, local_t2p_l916_39a91f0ae6_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_667108db3e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_667108db3e, unit_c5fed1039dd5, unit_f0724bffc3ee
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_667108db3e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_a as unit_f0724bffc3ee
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_667108db3e = True
    with state._heap.frame(state, (local_t2p_l913_fad8ad5d81_0, local_t2p_l914_cc39e8f058_1, local_t2p_l915_8f4ac80bf9_2, local_t2p_l916_39a91f0ae6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l916_39a91f0ae6_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l913_fad8ad5d81_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l914_cc39e8f058_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l916_39a91f0ae6_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l916_39a91f0ae6_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l916_39a91f0ae6_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l916_39a91f0ae6_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_d9db5b1058(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1ac1992052 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1ac1992052(state, local_t2p_l1208_bb5100fe78_0, local_t2p_l1209_2e2e786e38_1, local_t2p_l1210_f2562269ef_2, local_t2p_l1211_2004cbb1f3_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1ac1992052"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ac1992052, unit_2e1e15b8e991, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ac1992052:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_6 as unit_2e1e15b8e991
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ac1992052 = True
    with state._heap.frame(state, (local_t2p_l1208_bb5100fe78_0, local_t2p_l1209_2e2e786e38_1, local_t2p_l1210_f2562269ef_2, local_t2p_l1211_2004cbb1f3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1211_2004cbb1f3_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1208_bb5100fe78_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1209_2e2e786e38_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1211_2004cbb1f3_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1211_2004cbb1f3_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1211_2004cbb1f3_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1211_2004cbb1f3_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_220da8d990(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c440a1be54 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c440a1be54(state, local_t2p_l1244_e0127f2446_0, local_t2p_l1245_da2743213b_1, local_t2p_l1246_5287da8115_2, local_t2p_l1247_0bd84eebd7_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c440a1be54"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c440a1be54, unit_8372636341b8, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c440a1be54:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_5 as unit_8372636341b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c440a1be54 = True
    with state._heap.frame(state, (local_t2p_l1244_e0127f2446_0, local_t2p_l1245_da2743213b_1, local_t2p_l1246_5287da8115_2, local_t2p_l1247_0bd84eebd7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1247_0bd84eebd7_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1244_e0127f2446_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1245_da2743213b_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1247_0bd84eebd7_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1247_0bd84eebd7_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1247_0bd84eebd7_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1247_0bd84eebd7_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_8372636341b8.fn____npm_cache_packages_e149b34141797f1bdf_6c9efbfd94(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_038857edd4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_038857edd4(state, local_t2p_l1260_54ede439a7_0, local_t2p_l1261_b8de300dd3_1, local_t2p_l1262_54f2257155_2, local_t2p_l1263_ded13b6c2a_3, local_t2p_l1264_205ab2dc4c_4, local_t2p_l1265_ed8f8ec145_5, local_t2p_l1266_4b898b4f34_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_038857edd4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_038857edd4, unit_1cd8e40752bf, unit_232313f05355, unit_5f1acd6a945c, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_038857edd4:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_038857edd4 = True
    with state._heap.frame(state, (local_t2p_l1260_54ede439a7_0, local_t2p_l1261_b8de300dd3_1, local_t2p_l1262_54f2257155_2, local_t2p_l1263_ded13b6c2a_3, local_t2p_l1264_205ab2dc4c_4, local_t2p_l1265_ed8f8ec145_5, local_t2p_l1266_4b898b4f34_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_9, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = local_t2p_l1263_ded13b6c2a_3.get()
                        value_17 = _Cell(value_16)
                        value_18 = local_t2p_l1264_205ab2dc4c_4.get()
                        value_19 = _Cell(value_18)
                        value_20 = local_t2p_l1265_ed8f8ec145_5.get()
                        value_21 = _Cell(value_20)
                        value_22 = local_t2p_l1266_4b898b4f34_6.get()
                        value_23 = _Cell(value_22)
                        value_24 = "Set cannot be represented in JSON Schema"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        value_26 = _Cell(value_25)
                        value_27 = _Vector([value_17, value_19, value_21, value_23, value_26], 5)
                        local_t2p_l1267_d33e6ac9cb_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l1267_d33e6ac9cb_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_13, value_15, value_31, value_32, value_33)
                _stmt_stack[-1].append(value_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_35)
                return value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5b6dbb01c6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5b6dbb01c6(state, local_t2p_l1466_d158c475a8_0, local_t2p_l1467_43e691ddd3_1, local_t2p_l1468_99361554e0_2, local_t2p_l1469_c888454b4f_3, local_t2p_l1470_f9526dd42e_4, local_t2p_l1471_c1b24d0379_5, local_t2p_l1472_3e9a4efca9_6, local_t2p_l1473_33b15d7068_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5b6dbb01c6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b6dbb01c6, unit_1cd8e40752bf, unit_232313f05355, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b6dbb01c6:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b6dbb01c6 = True
    with state._heap.frame(state, (local_t2p_l1466_d158c475a8_0, local_t2p_l1467_43e691ddd3_1, local_t2p_l1468_99361554e0_2, local_t2p_l1469_c888454b4f_3, local_t2p_l1470_f9526dd42e_4, local_t2p_l1471_c1b24d0379_5, local_t2p_l1472_3e9a4efca9_6, local_t2p_l1473_33b15d7068_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("processSchema")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("processSchema")
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_10, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l1472_3e9a4efca9_6.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l1466_d158c475a8_0.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_21)
                                local_t2p_l1474_7692a397d6_21 = value_21
                                _roots.scopes[-1].append(local_t2p_l1474_7692a397d6_21)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l1474_7692a397d6_21
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = local_t2p_l1467_43e691ddd3_1.get()
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_24, value_26)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l1474_7692a397d6_21
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell("path")
                                _stmt_stack[-1].append(value_30)
                                with _roots.heap.scope_context:
                                    try:
                                        value_31 = _Vector([], 0)
                                        local_t2p_l1475_3ec11760ae_31 = _roots.bind(_Cell(value_31))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_33 = _roots.keep(local_t2p_l1475_3ec11760ae_31)
                                        value_34 = _Cell(value_33)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = local_t2p_l1467_43e691ddd3_1.get()
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = _Cell(value_35)
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = _Cell("path")
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = _Cell(value_38)
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_34, value_39)
                                    with _roots.heap.statement_context:
                                        value_41 = local_t2p_l1475_3ec11760ae_31.get()
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = local_t2p_l1468_99361554e0_2.get()
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = value_41.capacity
                                        try:
                                            value_41.cells.append(_Cell(value_44))
                                            value_46 = len(value_41.cells)
                                            value_41.capacity = value_45 if value_46 <= value_45 else max(value_46, max(1, value_45 * 2))
                                            if value_41.capacity != value_45:
                                                value_41.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_47 = local_t2p_l1475_3ec11760ae_31.get()
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = local_t2p_l1473_33b15d7068_7.get()
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = value_47.capacity
                                        try:
                                            value_47.cells.append(_Cell(value_48))
                                            value_50 = len(value_47.cells)
                                            value_47.capacity = value_49 if value_50 <= value_49 else max(value_50, max(1, value_49 * 2))
                                            if value_47.capacity != value_49:
                                                value_47.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    value_51 = _roots.keep(local_t2p_l1475_3ec11760ae_31)
                                    value_52 = value_51
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_29, value_30, value_55)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_57 = local_t2p_l1474_7692a397d6_21
                            value_58 = value_57
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _roots.keep(_Vector([value_18, value_20, value_59], 3))
                        local_t2p_l1476_18da7eec56_60 = _roots.bind(_Cell(value_60))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = _roots.keep(local_t2p_l1476_18da7eec56_60)
                    value_63 = value_62
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("processSchema")
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(True)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_14, value_16, value_64, value_65, value_66)
                _stmt_stack[-1].append(value_67)
                _roots.operands[0].append(value_67)
                return value_67
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d5bd8a8340 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d5bd8a8340(state, local_t2p_l1620_77574b5ffb_0, local_t2p_l1621_5eca5aa561_1, local_t2p_l1622_fa4d1e5576_2, local_t2p_l1623_8aa01d5e3c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d5bd8a8340"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5bd8a8340, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5bd8a8340:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d5bd8a8340 = True
    with state._heap.frame(state, (local_t2p_l1620_77574b5ffb_0, local_t2p_l1621_5eca5aa561_1, local_t2p_l1622_fa4d1e5576_2, local_t2p_l1623_8aa01d5e3c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1623_8aa01d5e3c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_6)
                value_8 = value_7
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = "number"
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_17)
                if value_18:
                    value_20 = _Cell("String")
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell(True)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_20, value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        try:
                            value_26 = local_t2p_l1623_8aa01d5e3c_3.get()
                            value_27 = _Cell(value_26)
                            value_28 = _Vector([value_27], 1)
                            local_t2p_l1624_6b6b94acf3_28 = _roots.bind(_Cell(value_28))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_30 = _roots.keep(local_t2p_l1624_6b6b94acf3_28)
                        value_31 = value_30
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell("String")
                    _stmt_stack[-1].append(value_33)
                    value_34 = _Cell(True)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_23, value_25, value_32, value_33, value_34)
                    _stmt_stack[-1].append(value_35)
                    value_19 = value_35
                else:
                    value_36 = local_t2p_l1623_8aa01d5e3c_3.get()
                    _stmt_stack[-1].append(value_36)
                    value_19 = value_36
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bc6321466a = False
def fn____npm_cache_packages_e149b34141797f1bdf_bc6321466a(state, local_t2p_l1856_7b4f91d086_0, local_t2p_l1857_e754516cbe_1, local_t2p_l1858_9f52d502c9_2, local_t2p_l1859_4515f94886_3, local_t2p_l1860_88df748d5e_4, local_t2p_l1861_7f3083a11d_5, local_t2p_l1862_6ea945241b_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bc6321466a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc6321466a, unit_1cd8e40752bf, unit_232313f05355, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc6321466a:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc6321466a = True
    with state._heap.frame(state, (local_t2p_l1856_7b4f91d086_0, local_t2p_l1857_e754516cbe_1, local_t2p_l1858_9f52d502c9_2, local_t2p_l1859_4515f94886_3, local_t2p_l1860_88df748d5e_4, local_t2p_l1861_7f3083a11d_5, local_t2p_l1862_6ea945241b_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("def")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1863_e76151f006_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("seen")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1864_a067946e3c_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1864_a067946e3c_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("catchValue")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1865_3054ec7dc7_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1865_3054ec7dc7_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1863_e76151f006_10.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1859_4515f94886_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("_zod")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("def")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("processSchema")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("processSchema")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_32, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l1863_e76151f006_10.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("innerType")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l1860_88df748d5e_4.get()
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = local_t2p_l1862_6ea945241b_6.get()
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _roots.keep(_Vector([value_45, value_47, value_49], 3))
                        local_t2p_l1866_e0aae943ee_50 = _roots.bind(_Cell(value_50))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_52 = _roots.keep(local_t2p_l1866_e0aae943ee_50)
                    value_53 = value_52
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("processSchema")
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(True)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_36, value_38, value_54, value_55, value_56)
                _stmt_stack[-1].append(value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_58 = local_t2p_l1864_a067946e3c_14
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_60 = local_t2p_l1860_88df748d5e_4.get()
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell("seen")
                        _stmt_stack[-1].append(value_62)
                        value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_61, value_62)
                        _stmt_stack[-1].append(value_63)
                        local_t2p_l1867_e9ac9d80de_63 = value_63
                        _roots.scopes[-1].append(local_t2p_l1867_e9ac9d80de_63)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l1867_e9ac9d80de_63
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = "get"
                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_66, value_69)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l1868_f25c87dba6_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l1868_f25c87dba6_70)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l1867_e9ac9d80de_63
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l1868_f25c87dba6_70
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_73, value_75)
                        _stmt_stack[-1].append(value_76)
                        local_t2p_l1869_cfd063d77a_76 = value_76
                        _roots.scopes[-1].append(local_t2p_l1869_cfd063d77a_76)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_78 = local_t2p_l1869_cfd063d77a_76
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = local_t2p_l1867_e9ac9d80de_63
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = local_t2p_l1868_f25c87dba6_70
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    with _roots.heap.scope_context:
                        try:
                            value_84 = local_t2p_l1859_4515f94886_3.get()
                            value_85 = _Cell(value_84)
                            value_86 = _Vector([value_85], 1)
                            local_t2p_l1870_dd6130e573_86 = _roots.bind(_Cell(value_86))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_88 = _roots.keep(local_t2p_l1870_dd6130e573_86)
                        value_89 = value_88
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_79, value_81, value_83, value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = value_91
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_59, value_93)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_95 = local_t2p_l1864_a067946e3c_14
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96)
                        _stmt_stack[-1].append(value_97)
                        local_t2p_l1871_31683406bd_97 = value_97
                        _roots.scopes[-1].append(local_t2p_l1871_31683406bd_97)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_99 = "ref"
                        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
                        local_t2p_l1872_ea13bd2ce0_100 = value_100
                        _roots.scopes[-1].append(local_t2p_l1872_ea13bd2ce0_100)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_102 = local_t2p_l1863_e76151f006_10.get()
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell("innerType")
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_105, value_106)
                            _stmt_stack[-1].append(value_107)
                            local_t2p_l1873_5d89422a0c_107 = value_107
                            _roots.scopes[-1].append(local_t2p_l1873_5d89422a0c_107)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_109 = local_t2p_l1871_31683406bd_97
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = local_t2p_l1872_ea13bd2ce0_100
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = local_t2p_l1873_5d89422a0c_107
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(True)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_110, value_112, value_114, value_115)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_117 = local_t2p_l1873_5d89422a0c_107
                        value_118 = value_117
                    value_119 = _roots.keep(value_118)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_120 = local_t2p_l1865_3054ec7dc7_18
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_121, value_123)
            except (_Return, _Thrown) as _stmt_error:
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
                value_125 = None
                try:
                    try:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_127():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_128 = local_t2p_l1863_e76151f006_10.get()
                                                    _stmt_stack[-1].append(value_128)
                                                    value_129 = _Cell(value_128)
                                                    _stmt_stack[-1].append(value_129)
                                                    value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_129)
                                                    _stmt_stack[-1].append(value_130)
                                                    local_t2p_l1874_3c5f62cc84_130 = value_130
                                                    _roots.scopes[-1].append(local_t2p_l1874_3c5f62cc84_130)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_132 = local_t2p_l1874_3c5f62cc84_130
                                                    value_133 = _Cell(value_132)
                                                    _stmt_stack[-1].append(value_133)
                                                    value_134 = "catchValue"
                                                    value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
                                                    _stmt_stack[-1].append(value_135)
                                                    value_136 = _Cell(value_135)
                                                    _stmt_stack[-1].append(value_136)
                                                    value_137 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_133, value_136)
                                                    _stmt_stack[-1].append(value_137)
                                                    local_t2p_l1875_b917b22da8_137 = value_137
                                                    _roots.scopes[-1].append(local_t2p_l1875_b917b22da8_137)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_139 = local_t2p_l1874_3c5f62cc84_130
                                                    value_140 = _Cell(value_139)
                                                    _stmt_stack[-1].append(value_140)
                                                    value_141 = local_t2p_l1875_b917b22da8_137
                                                    value_142 = _Cell(value_141)
                                                    _stmt_stack[-1].append(value_142)
                                                    value_143 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_140, value_142)
                                                    _stmt_stack[-1].append(value_143)
                                                    local_t2p_l1876_600a8ef9d1_143 = value_143
                                                    _roots.scopes[-1].append(local_t2p_l1876_600a8ef9d1_143)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_145 = local_t2p_l1876_600a8ef9d1_143
                                                value_146 = _Cell(value_145)
                                                _stmt_stack[-1].append(value_146)
                                                value_147 = local_t2p_l1874_3c5f62cc84_130
                                                value_148 = _Cell(value_147)
                                                _stmt_stack[-1].append(value_148)
                                                value_149 = local_t2p_l1875_b917b22da8_137
                                                value_150 = _Cell(value_149)
                                                _stmt_stack[-1].append(value_150)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_151 = _Cell("undefined")
                                                        _stmt_stack[-1].append(value_151)
                                                        value_152 = _Cell(True)
                                                        _stmt_stack[-1].append(value_152)
                                                        value_153 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_151, value_152)
                                                        _stmt_stack[-1].append(value_153)
                                                        value_154 = _Cell(value_153)
                                                        _stmt_stack[-1].append(value_154)
                                                        value_155 = _roots.keep(_Vector([value_154], 1))
                                                        local_t2p_l1877_7db9bedb31_155 = _roots.bind(_Cell(value_155))
                                                    value_157 = _roots.keep(local_t2p_l1877_7db9bedb31_155)
                                                    value_158 = value_157
                                                value_159 = _Cell(value_158)
                                                _stmt_stack[-1].append(value_159)
                                                value_160 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_146, value_148, value_150, value_159)
                                                _stmt_stack[-1].append(value_160)
                                                value_161 = value_160
                                            return value_161
                                        value_162 = _roots.keep(value_127())
                                        local_t2p_l1878_8fe7fe1461_162 = value_162
                                        _roots.scopes[-1].append(local_t2p_l1878_8fe7fe1461_162)
                                    _stmt_stack.append([])
                                    try:
                                        value_164 = local_t2p_l1865_3054ec7dc7_18
                                        value_165 = _Cell(value_164)
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = local_t2p_l1878_8fe7fe1461_162
                                        value_167 = _Cell(value_166)
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_165, value_167)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_169 = local_t2p_l1878_8fe7fe1461_162
                                    value_170 = value_169
                                value_171 = _roots.keep(value_170)
                    except _Thrown as value_126:
                        if value_126.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l1879_d1454baf46_171 = _roots.bind(_Cell(value_126.value))
                                _stmt_stack.append([])
                                try:
                                    value_173 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = _Cell(value_173)
                                    _stmt_stack[-1].append(value_174)
                                    value_175 = _Cell("handleUnrepresentable")
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = _Cell("handleUnrepresentable")
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_174, value_175, value_176)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = _Cell(value_177)
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_181 = local_t2p_l1859_4515f94886_3.get()
                                            value_182 = _Cell(value_181)
                                            value_183 = local_t2p_l1860_88df748d5e_4.get()
                                            value_184 = _Cell(value_183)
                                            value_185 = local_t2p_l1861_7f3083a11d_5.get()
                                            value_186 = _Cell(value_185)
                                            value_187 = local_t2p_l1862_6ea945241b_6.get()
                                            value_188 = _Cell(value_187)
                                            value_189 = "Dynamic catch values are not supported in JSON Schema"
                                            value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_189,))
                                            value_191 = _Cell(value_190)
                                            value_192 = _Vector([value_182, value_184, value_186, value_188, value_191], 5)
                                            local_t2p_l1880_657ac10569_192 = _roots.bind(_Cell(value_192))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_194 = _roots.keep(local_t2p_l1880_657ac10569_192)
                                        value_195 = value_194
                                    value_196 = _Cell(value_195)
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = _Cell("handleUnrepresentable")
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell(True)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_178, value_180, value_196, value_197, value_198)
                                    _stmt_stack[-1].append(value_199)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_200)
                                    raise _Return(value_200)
                                except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    try:
                        value_201 = local_t2p_l1861_7f3083a11d_5.get()
                        local_t2p_l1881_7b0c7ba553_201 = value_201
                        _roots.scopes[-1].append(local_t2p_l1881_7b0c7ba553_201)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_203 = "default"
                        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_203,))
                        local_t2p_l1882_24408d83c1_204 = value_204
                        _roots.scopes[-1].append(local_t2p_l1882_24408d83c1_204)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_206 = local_t2p_l1865_3054ec7dc7_18
                            value_207 = _Cell(value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_207)
                            _stmt_stack[-1].append(value_208)
                            local_t2p_l1883_7eedaf20ca_208 = value_208
                            _roots.scopes[-1].append(local_t2p_l1883_7eedaf20ca_208)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_210 = local_t2p_l1881_7b0c7ba553_201
                            value_211 = _Cell(value_210)
                            _stmt_stack[-1].append(value_211)
                            value_212 = local_t2p_l1882_24408d83c1_204
                            value_213 = _Cell(value_212)
                            _stmt_stack[-1].append(value_213)
                            value_214 = local_t2p_l1883_7eedaf20ca_208
                            value_215 = _Cell(value_214)
                            _stmt_stack[-1].append(value_215)
                            value_216 = _Cell(True)
                            _stmt_stack[-1].append(value_216)
                            value_217 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_211, value_213, value_215, value_216)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_218 = local_t2p_l1883_7eedaf20ca_208
                        value_219 = value_218
                    value_220 = _roots.keep(value_219)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_221)
                raise _Return(value_221)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_335db26874 = False
def fn____npm_cache_packages_e149b34141797f1bdf_335db26874(state, local_t2p_l1911_b649cd1f4c_0, local_t2p_l1912_3acad03da0_1, local_t2p_l1913_c6d270a1f2_2, local_t2p_l1914_35bf4bfbae_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_335db26874"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_335db26874, unit_b4c1e60142c7, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_335db26874:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_b as unit_b4c1e60142c7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_335db26874 = True
    with state._heap.frame(state, (local_t2p_l1911_b649cd1f4c_0, local_t2p_l1912_3acad03da0_1, local_t2p_l1913_c6d270a1f2_2, local_t2p_l1914_35bf4bfbae_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1914_35bf4bfbae_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1911_b649cd1f4c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1912_3acad03da0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1914_35bf4bfbae_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1914_35bf4bfbae_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1914_35bf4bfbae_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1914_35bf4bfbae_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_779b5607b0(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b71b4a820e = False
def fn____npm_cache_packages_e149b34141797f1bdf_b71b4a820e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b71b4a820e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b71b4a820e, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b71b4a820e:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b71b4a820e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_be768825ec.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ebe3afda00 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ebe3afda00(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ebe3afda00"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebe3afda00, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebe3afda00:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ebe3afda00 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_b6c7b55abf.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8dcbc1bf8c = False
def fn____npm_cache_packages_e149b34141797f1bdf_8dcbc1bf8c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8dcbc1bf8c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8dcbc1bf8c, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8dcbc1bf8c:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8dcbc1bf8c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_102a6b3b77.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_df5b44d7d6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_df5b44d7d6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_df5b44d7d6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_df5b44d7d6, unit_8bbb157562b1, unit_c25c392dde60
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_df5b44d7d6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_c as unit_c25c392dde60
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_df5b44d7d6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:33616")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("toJSONSchema")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function toJSONSchema(input, params) {\n    if (\"_idmap\" in input) {\n        // Registry case\n        const registry = input;\n        const ctx = initializeContext({ ...params, processors: allProcessors });\n        const defs = {};\n        // First pass: process all schemas to build the seen map\n        for (const entry of registry._idmap.entries()) {\n            const [_, schema] = entry;\n            processSchema(schema, ctx);\n        }\n        const schemas = {};\n        const external = {\n            registry,\n            uri: params?.uri,\n            defs,\n        };\n        // Update the context with external configuration\n        ctx.external = external;\n        // Second pass: emit each schema\n        for (const entry of registry._idmap.entries()) {\n            const [key, schema] = entry;\n            extractDefs(ctx, schema);\n            assignProp(schemas, key, finalize(ctx, schema));\n        }\n        if (Object.keys(defs).length > 0) {\n            const defsSegment = ctx.target === \"draft-2020-12\" ? \"$defs\" : \"definitions\";\n            schemas.__shared = {\n                [defsSegment]: defs,\n            };\n        }\n        return { schemas };\n    }\n    // Single schema case\n    const ctx = initializeContext({ ...params, processors: allProcessors });\n    processSchema(input, ctx);\n    extractDefs(ctx, input);\n    return finalize(ctx, input);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_6a0d58d805(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_6a0d58d805, invoke, clone, state._function_code(unit_c25c392dde60.fn____npm_cache_packages_e149b34141797f1bdf_6a0d58d805), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eddefe8291 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eddefe8291(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eddefe8291"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eddefe8291, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eddefe8291:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eddefe8291 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("formatContributor")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_93b0ae90d8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_93b0ae90d8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_93b0ae90d8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_93b0ae90d8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_93b0ae90d8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_93b0ae90d8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("contributors")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_01e23ad6e3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_01e23ad6e3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_01e23ad6e3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_01e23ad6e3, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_01e23ad6e3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_01e23ad6e3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("booleanProcessor")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3422283bec = False
def fn____npm_cache_packages_e149b34141797f1bdf_3422283bec(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3422283bec"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3422283bec, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3422283bec:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3422283bec = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("readonlyProcessor")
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
