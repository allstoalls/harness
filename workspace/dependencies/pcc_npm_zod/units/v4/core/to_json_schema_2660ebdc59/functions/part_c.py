# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_34346c82f8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_34346c82f8(state, local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, local_t2p_l77_93acd82ba8_3, local_t2p_l78_74f2c69a00_4, local_t2p_l79_e582939d8a_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_34346c82f8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_34346c82f8, unit_232313f05355, unit_32323df03657, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_b4498f1e517c, unit_c6a7479416f5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_34346c82f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_8 as unit_32323df03657
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_7 as unit_b4498f1e517c
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_0 as unit_c6a7479416f5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_34346c82f8 = True
    with state._heap.frame(state, (local_t2p_l74_dfd2936577_0, local_t2p_l75_8904cfc5f1_1, local_t2p_l76_7abea40ec6_2, local_t2p_l77_93acd82ba8_3, local_t2p_l78_74f2c69a00_4, local_t2p_l79_e582939d8a_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l79_e582939d8a_5.get()
                        local_t2p_l80_57d75c6e32_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = local_t2p_l80_57d75c6e32_7
                    value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._equal_e18b50ad06c684(value_9, value_10)
                    if value_11:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_13)
                                local_t2p_l81_ac80d6242e_13 = value_13
                                _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_13)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l81_ac80d6242e_13
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell("path")
                                _stmt_stack[-1].append(value_17)
                                with _roots.heap.scope_context:
                                    try:
                                        value_18 = _Vector([], 0)
                                        local_t2p_l82_620cd159b2_18 = _roots.bind(_Cell(value_18))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_20 = _roots.keep(local_t2p_l82_620cd159b2_18)
                                    value_21 = value_20
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_16, value_17, value_24)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_26 = local_t2p_l81_ac80d6242e_13
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell("schemaPath")
                                _stmt_stack[-1].append(value_28)
                                with _roots.heap.scope_context:
                                    try:
                                        value_29 = _Vector([], 0)
                                        local_t2p_l83_8862fa430a_29 = _roots.bind(_Cell(value_29))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_31 = _roots.keep(local_t2p_l83_8862fa430a_29)
                                    value_32 = value_31
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_27, value_28, value_35)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_37 = local_t2p_l81_ac80d6242e_13
                            value_38 = value_37
                        value_12 = value_38
                    else:
                        value_39 = local_t2p_l80_57d75c6e32_7
                        value_12 = value_39
                    value_40 = _roots.keep(value_12)
                local_t2p_l84_b80febd6a6_40 = _roots.bind(_Cell(value_40))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = _Cell("_a")
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(True)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                local_t2p_l85_d19e62c43f_44 = value_44
                _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_46 = local_t2p_l85_d19e62c43f_44
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_47, value_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = _Cell("def")
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(False)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_51, value_52)
                _stmt_stack[-1].append(value_53)
                local_t2p_l86_e42fdd540d_53 = _roots.bind(_Cell(value_53))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = _Cell("seen")
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(False)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_55, value_56)
                _stmt_stack[-1].append(value_57)
                local_t2p_l87_b8501ed3b0_57 = value_57
                _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = _Cell("result")
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(False)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_59, value_60)
                _stmt_stack[-1].append(value_61)
                local_t2p_l88_53a4f681e3_61 = _roots.bind(_Cell(value_61))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = _Cell("overrideSchema")
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(False)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_63, value_64)
                _stmt_stack[-1].append(value_65)
                local_t2p_l89_8ab40717a2_65 = value_65
                _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_65)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_67 = _Cell("meta")
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(False)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_67, value_68)
                _stmt_stack[-1].append(value_69)
                local_t2p_l90_7eadb0def4_69 = value_69
                _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_69)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_71 = _Cell("_result")
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(False)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_71, value_72)
                _stmt_stack[-1].append(value_73)
                local_t2p_l91_73f9084c56_73 = value_73
                _roots.scopes[-1].append(local_t2p_l91_73f9084c56_73)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_75 = local_t2p_l86_e42fdd540d_53.get()
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = local_t2p_l77_93acd82ba8_3.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell("_zod")
                _stmt_stack[-1].append(value_79)
                value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_78, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("def")
                _stmt_stack[-1].append(value_82)
                value_83 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_81, value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_76, value_84)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_86 = local_t2p_l87_b8501ed3b0_57
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_88 = local_t2p_l78_74f2c69a00_4.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell("seen")
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_89, value_90)
                        _stmt_stack[-1].append(value_91)
                        local_t2p_l92_887e886a3b_91 = value_91
                        _roots.scopes[-1].append(local_t2p_l92_887e886a3b_91)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_93 = local_t2p_l92_887e886a3b_91
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = "get"
                        value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_94, value_97)
                        _stmt_stack[-1].append(value_98)
                        local_t2p_l93_bae8f70828_98 = value_98
                        _roots.scopes[-1].append(local_t2p_l93_bae8f70828_98)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_100 = local_t2p_l92_887e886a3b_91
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = local_t2p_l93_bae8f70828_98
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_101, value_103)
                        _stmt_stack[-1].append(value_104)
                        local_t2p_l94_457d2acd90_104 = value_104
                        _roots.scopes[-1].append(local_t2p_l94_457d2acd90_104)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_106 = local_t2p_l94_457d2acd90_104
                    value_107 = _Cell(value_106)
                    _stmt_stack[-1].append(value_107)
                    value_108 = local_t2p_l92_887e886a3b_91
                    value_109 = _Cell(value_108)
                    _stmt_stack[-1].append(value_109)
                    value_110 = local_t2p_l93_bae8f70828_98
                    value_111 = _Cell(value_110)
                    _stmt_stack[-1].append(value_111)
                    with _roots.heap.scope_context:
                        try:
                            value_112 = local_t2p_l77_93acd82ba8_3.get()
                            value_113 = _Cell(value_112)
                            value_114 = _Vector([value_113], 1)
                            local_t2p_l95_83189293b8_114 = _roots.bind(_Cell(value_114))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_116 = _roots.keep(local_t2p_l95_83189293b8_114)
                        value_117 = value_116
                    value_118 = _Cell(value_117)
                    _stmt_stack[-1].append(value_118)
                    value_119 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_107, value_109, value_111, value_118)
                    _stmt_stack[-1].append(value_119)
                    value_120 = value_119
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_87, value_121)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_123 = local_t2p_l87_b8501ed3b0_57
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_126)
                if value_127:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_128 = _Cell("isCycle")
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell(False)
                            _stmt_stack[-1].append(value_129)
                            value_130 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_128, value_129)
                            _stmt_stack[-1].append(value_130)
                            local_t2p_l96_15cb31a92e_130 = value_130
                            _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_130)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_132 = local_t2p_l87_b8501ed3b0_57
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_133)
                                    _stmt_stack[-1].append(value_134)
                                    local_t2p_l97_710aa6b62f_134 = value_134
                                    _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_134)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_136 = "count"
                                    value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
                                    local_t2p_l98_fb80d8a83a_137 = value_137
                                    _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_137)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_139 = local_t2p_l97_710aa6b62f_134
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = local_t2p_l98_fb80d8a83a_137
                                    value_142 = _Cell(value_141)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_140, value_142)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _Cell(value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_144)
                                    _stmt_stack[-1].append(value_145)
                                    local_t2p_l99_92f082e013_145 = value_145
                                    _roots.scopes[-1].append(local_t2p_l99_92f082e013_145)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_147 = local_t2p_l99_92f082e013_145
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_148, value_149)
                                    _stmt_stack[-1].append(value_150)
                                    local_t2p_l100_b145b592de_150 = value_150
                                    _roots.scopes[-1].append(local_t2p_l100_b145b592de_150)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_152 = local_t2p_l97_710aa6b62f_134
                                    value_153 = _Cell(value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = local_t2p_l98_fb80d8a83a_137
                                    value_155 = _Cell(value_154)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = local_t2p_l100_b145b592de_150
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = _Cell(True)
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_153, value_155, value_157, value_158)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_160 = local_t2p_l99_92f082e013_145
                                value_161 = value_160
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_162 = local_t2p_l96_15cb31a92e_130
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_164 = local_t2p_l84_b80febd6a6_40.get()
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = _Cell(value_164)
                                    _stmt_stack[-1].append(value_165)
                                    value_166 = _Cell("schemaPath")
                                    _stmt_stack[-1].append(value_166)
                                    value_167 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_165, value_166)
                                    _stmt_stack[-1].append(value_167)
                                    local_t2p_l101_11840e347f_167 = value_167
                                    _roots.scopes[-1].append(local_t2p_l101_11840e347f_167)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_169 = local_t2p_l101_11840e347f_167
                                    value_170 = _Cell(value_169)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = "includes"
                                    value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_171,))
                                    _stmt_stack[-1].append(value_172)
                                    value_173 = _Cell(value_172)
                                    _stmt_stack[-1].append(value_173)
                                    value_174 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_170, value_173)
                                    _stmt_stack[-1].append(value_174)
                                    local_t2p_l102_cfdbf1cea5_174 = value_174
                                    _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_174)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_176 = local_t2p_l101_11840e347f_167
                                    value_177 = _Cell(value_176)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = local_t2p_l102_cfdbf1cea5_174
                                    value_179 = _Cell(value_178)
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_177, value_179)
                                    _stmt_stack[-1].append(value_180)
                                    local_t2p_l103_c6600a5705_180 = value_180
                                    _roots.scopes[-1].append(local_t2p_l103_c6600a5705_180)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_182 = local_t2p_l103_c6600a5705_180
                                value_183 = _Cell(value_182)
                                _stmt_stack[-1].append(value_183)
                                value_184 = local_t2p_l101_11840e347f_167
                                value_185 = _Cell(value_184)
                                _stmt_stack[-1].append(value_185)
                                value_186 = local_t2p_l102_cfdbf1cea5_174
                                value_187 = _Cell(value_186)
                                _stmt_stack[-1].append(value_187)
                                with _roots.heap.scope_context:
                                    try:
                                        value_188 = local_t2p_l77_93acd82ba8_3.get()
                                        value_189 = _Cell(value_188)
                                        value_190 = _Vector([value_189], 1)
                                        local_t2p_l104_7e36effbcb_190 = _roots.bind(_Cell(value_190))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_192 = _roots.keep(local_t2p_l104_7e36effbcb_190)
                                    value_193 = value_192
                                value_194 = _Cell(value_193)
                                _stmt_stack[-1].append(value_194)
                                value_195 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_183, value_185, value_187, value_194)
                                _stmt_stack[-1].append(value_195)
                                value_196 = value_195
                            value_197 = _Cell(value_196)
                            _stmt_stack[-1].append(value_197)
                            value_198 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_163, value_197)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_199 = local_t2p_l96_15cb31a92e_130
                            value_200 = _Cell(value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_200)
                            _stmt_stack[-1].append(value_201)
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_202)
                            if value_203:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_204 = local_t2p_l87_b8501ed3b0_57
                                            value_205 = _Cell(value_204)
                                            _stmt_stack[-1].append(value_205)
                                            value_206 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_205)
                                            _stmt_stack[-1].append(value_206)
                                            local_t2p_l105_94afa48e74_206 = _roots.bind(_Cell(value_206))
                                        try:
                                            value_208 = "cycle"
                                            value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_208,))
                                            local_t2p_l106_ce297db04e_209 = _roots.bind(_Cell(value_209))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_211():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_212 = local_t2p_l84_b80febd6a6_40.get()
                                                    _stmt_stack[-1].append(value_212)
                                                    value_213 = _Cell(value_212)
                                                    _stmt_stack[-1].append(value_213)
                                                    value_214 = _Cell("path")
                                                    _stmt_stack[-1].append(value_214)
                                                    value_215 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_213, value_214)
                                                    _stmt_stack[-1].append(value_215)
                                                    local_t2p_l107_4e12ac27c8_215 = value_215
                                                    _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_215)
                                                with _roots.heap.statement_context:
                                                    value_217 = local_t2p_l105_94afa48e74_206.get()
                                                    _stmt_stack[-1].append(value_217)
                                                    value_218 = _Cell(value_217)
                                                    _stmt_stack[-1].append(value_218)
                                                    value_219 = local_t2p_l106_ce297db04e_209.get()
                                                    _stmt_stack[-1].append(value_219)
                                                    value_220 = _Cell(value_219)
                                                    _stmt_stack[-1].append(value_220)
                                                    value_221 = local_t2p_l107_4e12ac27c8_215
                                                    value_222 = _Cell(value_221)
                                                    _stmt_stack[-1].append(value_222)
                                                    value_223 = _Cell(True)
                                                    _stmt_stack[-1].append(value_223)
                                                    value_224 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_218, value_220, value_222, value_223)
                                                value_225 = local_t2p_l107_4e12ac27c8_215
                                                value_226 = value_225
                                            return value_226
                                        value_227 = _roots.keep(value_211())
                                        value_228 = value_227
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_229 = local_t2p_l87_b8501ed3b0_57
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_230)
                            _stmt_stack[-1].append(value_231)
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = _Cell("schema")
                            _stmt_stack[-1].append(value_233)
                            value_234 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_232, value_233)
                            _stmt_stack[-1].append(value_234)
                            raise _Return(value_234)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_235 = local_t2p_l88_53a4f681e3_61.get()
                _stmt_stack[-1].append(value_235)
                value_236 = _Cell(value_235)
                _stmt_stack[-1].append(value_236)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_237 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_237)
                        local_t2p_l108_d9cd7b3475_237 = value_237
                        _roots.scopes[-1].append(local_t2p_l108_d9cd7b3475_237)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_239 = local_t2p_l108_d9cd7b3475_237
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = _Cell("schema")
                        _stmt_stack[-1].append(value_241)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_242 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_242)
                                local_t2p_l109_9cb708f1bd_242 = value_242
                                _roots.scopes[-1].append(local_t2p_l109_9cb708f1bd_242)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_244 = local_t2p_l109_9cb708f1bd_242
                            value_245 = value_244
                        value_246 = _Cell(value_245)
                        _stmt_stack[-1].append(value_246)
                        value_247 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_240, value_241, value_246)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_248 = local_t2p_l108_d9cd7b3475_237
                        value_249 = _Cell(value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = _Cell("count")
                        _stmt_stack[-1].append(value_250)
                        value_251 = 1.0
                        value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_251,))
                        _stmt_stack[-1].append(value_252)
                        value_253 = _Cell(value_252)
                        _stmt_stack[-1].append(value_253)
                        value_254 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_249, value_250, value_253)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_255 = local_t2p_l108_d9cd7b3475_237
                        value_256 = _Cell(value_255)
                        _stmt_stack[-1].append(value_256)
                        value_257 = _Cell("cycle")
                        _stmt_stack[-1].append(value_257)
                        value_258 = _Cell("undefined")
                        _stmt_stack[-1].append(value_258)
                        value_259 = _Cell(True)
                        _stmt_stack[-1].append(value_259)
                        value_260 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_258, value_259)
                        _stmt_stack[-1].append(value_260)
                        value_261 = _Cell(value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_256, value_257, value_261)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_263 = local_t2p_l108_d9cd7b3475_237
                        value_264 = _Cell(value_263)
                        _stmt_stack[-1].append(value_264)
                        value_265 = _Cell("path")
                        _stmt_stack[-1].append(value_265)
                        value_266 = local_t2p_l84_b80febd6a6_40.get()
                        _stmt_stack[-1].append(value_266)
                        value_267 = _Cell(value_266)
                        _stmt_stack[-1].append(value_267)
                        value_268 = _Cell("path")
                        _stmt_stack[-1].append(value_268)
                        value_269 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_267, value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = _Cell(value_269)
                        _stmt_stack[-1].append(value_270)
                        value_271 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_264, value_265, value_270)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_272 = local_t2p_l108_d9cd7b3475_237
                    value_273 = value_272
                value_274 = _Cell(value_273)
                _stmt_stack[-1].append(value_274)
                value_275 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_236, value_274)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_276 = local_t2p_l78_74f2c69a00_4.get()
                        _stmt_stack[-1].append(value_276)
                        value_277 = _Cell(value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = _Cell("seen")
                        _stmt_stack[-1].append(value_278)
                        value_279 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_277, value_278)
                        _stmt_stack[-1].append(value_279)
                        local_t2p_l110_ea352cdc7a_279 = value_279
                        _roots.scopes[-1].append(local_t2p_l110_ea352cdc7a_279)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_281 = local_t2p_l110_ea352cdc7a_279
                        value_282 = _Cell(value_281)
                        _stmt_stack[-1].append(value_282)
                        value_283 = "set"
                        value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_283,))
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        value_286 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_282, value_285)
                        _stmt_stack[-1].append(value_286)
                        local_t2p_l111_90fcc95819_286 = value_286
                        _roots.scopes[-1].append(local_t2p_l111_90fcc95819_286)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_288 = local_t2p_l110_ea352cdc7a_279
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = local_t2p_l111_90fcc95819_286
                        value_291 = _Cell(value_290)
                        _stmt_stack[-1].append(value_291)
                        value_292 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_289, value_291)
                        _stmt_stack[-1].append(value_292)
                        local_t2p_l112_d2555c70f0_292 = value_292
                        _roots.scopes[-1].append(local_t2p_l112_d2555c70f0_292)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_294 = local_t2p_l112_d2555c70f0_292
                    value_295 = _Cell(value_294)
                    _stmt_stack[-1].append(value_295)
                    value_296 = local_t2p_l110_ea352cdc7a_279
                    value_297 = _Cell(value_296)
                    _stmt_stack[-1].append(value_297)
                    value_298 = local_t2p_l111_90fcc95819_286
                    value_299 = _Cell(value_298)
                    _stmt_stack[-1].append(value_299)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_300 = local_t2p_l77_93acd82ba8_3.get()
                            _stmt_stack[-1].append(value_300)
                            value_301 = _Cell(value_300)
                            _stmt_stack[-1].append(value_301)
                            value_302 = local_t2p_l88_53a4f681e3_61.get()
                            _stmt_stack[-1].append(value_302)
                            value_303 = _Cell(value_302)
                            _stmt_stack[-1].append(value_303)
                            value_304 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_303)
                            _stmt_stack[-1].append(value_304)
                            value_305 = _Cell(value_304)
                            _stmt_stack[-1].append(value_305)
                            value_306 = _roots.keep(_Vector([value_301, value_305], 2))
                            local_t2p_l113_2af19f2002_306 = _roots.bind(_Cell(value_306))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_308 = _roots.keep(local_t2p_l113_2af19f2002_306)
                        value_309 = value_308
                    value_310 = _Cell(value_309)
                    _stmt_stack[-1].append(value_310)
                    value_311 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_295, value_297, value_299, value_310)
                    _stmt_stack[-1].append(value_311)
                    value_312 = value_311
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_313 = local_t2p_l78_74f2c69a00_4.get()
                        local_t2p_l114_c1b047f1d0_313 = value_313
                        _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_313)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_315 = "sharedDefsExtractedFor"
                        value_316 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_315,))
                        local_t2p_l115_7d3eede67d_316 = value_316
                        _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_316)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_318 = _Cell("undefined")
                            _stmt_stack[-1].append(value_318)
                            value_319 = _Cell(True)
                            _stmt_stack[-1].append(value_319)
                            value_320 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_318, value_319)
                            _stmt_stack[-1].append(value_320)
                            local_t2p_l116_1b5eaeac14_320 = value_320
                            _roots.scopes[-1].append(local_t2p_l116_1b5eaeac14_320)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_322 = local_t2p_l114_c1b047f1d0_313
                            value_323 = _Cell(value_322)
                            _stmt_stack[-1].append(value_323)
                            value_324 = local_t2p_l115_7d3eede67d_316
                            value_325 = _Cell(value_324)
                            _stmt_stack[-1].append(value_325)
                            value_326 = local_t2p_l116_1b5eaeac14_320
                            value_327 = _Cell(value_326)
                            _stmt_stack[-1].append(value_327)
                            value_328 = _Cell(True)
                            _stmt_stack[-1].append(value_328)
                            value_329 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_323, value_325, value_327, value_328)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_330 = local_t2p_l116_1b5eaeac14_320
                        value_331 = value_330
                    value_332 = _roots.keep(value_331)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_333 = local_t2p_l78_74f2c69a00_4.get()
                        local_t2p_l117_eddef7ff3e_333 = value_333
                        _roots.scopes[-1].append(local_t2p_l117_eddef7ff3e_333)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_335 = "sharedEmitDoneFor"
                        value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_335,))
                        local_t2p_l118_0f6ac37989_336 = value_336
                        _roots.scopes[-1].append(local_t2p_l118_0f6ac37989_336)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_338 = _Cell("undefined")
                            _stmt_stack[-1].append(value_338)
                            value_339 = _Cell(True)
                            _stmt_stack[-1].append(value_339)
                            value_340 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_338, value_339)
                            _stmt_stack[-1].append(value_340)
                            local_t2p_l119_ee62bc8e3f_340 = value_340
                            _roots.scopes[-1].append(local_t2p_l119_ee62bc8e3f_340)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_342 = local_t2p_l117_eddef7ff3e_333
                            value_343 = _Cell(value_342)
                            _stmt_stack[-1].append(value_343)
                            value_344 = local_t2p_l118_0f6ac37989_336
                            value_345 = _Cell(value_344)
                            _stmt_stack[-1].append(value_345)
                            value_346 = local_t2p_l119_ee62bc8e3f_340
                            value_347 = _Cell(value_346)
                            _stmt_stack[-1].append(value_347)
                            value_348 = _Cell(True)
                            _stmt_stack[-1].append(value_348)
                            value_349 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_343, value_345, value_347, value_348)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_350 = local_t2p_l119_ee62bc8e3f_340
                        value_351 = value_350
                    value_352 = _roots.keep(value_351)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_353 = local_t2p_l89_8ab40717a2_65
                value_354 = _Cell(value_353)
                _stmt_stack[-1].append(value_354)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_355 = local_t2p_l77_93acd82ba8_3.get()
                        _stmt_stack[-1].append(value_355)
                        value_356 = _Cell(value_355)
                        _stmt_stack[-1].append(value_356)
                        value_357 = _Cell("_zod")
                        _stmt_stack[-1].append(value_357)
                        value_358 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_356, value_357)
                        _stmt_stack[-1].append(value_358)
                        local_t2p_l120_83e9545801_358 = value_358
                        _roots.scopes[-1].append(local_t2p_l120_83e9545801_358)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_360 = local_t2p_l120_83e9545801_358
                        value_361 = _Cell(value_360)
                        _stmt_stack[-1].append(value_361)
                        value_362 = "toJSONSchema"
                        value_363 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_362,))
                        _stmt_stack[-1].append(value_363)
                        value_364 = _Cell(value_363)
                        _stmt_stack[-1].append(value_364)
                        value_365 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_361, value_364)
                        _stmt_stack[-1].append(value_365)
                        local_t2p_l121_e79894b9e9_365 = value_365
                        _roots.scopes[-1].append(local_t2p_l121_e79894b9e9_365)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_367 = local_t2p_l120_83e9545801_358
                        value_368 = _Cell(value_367)
                        _stmt_stack[-1].append(value_368)
                        value_369 = local_t2p_l121_e79894b9e9_365
                        value_370 = _Cell(value_369)
                        _stmt_stack[-1].append(value_370)
                        value_371 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_368, value_370)
                        _stmt_stack[-1].append(value_371)
                        local_t2p_l122_6062ad4e09_371 = value_371
                        _roots.scopes[-1].append(local_t2p_l122_6062ad4e09_371)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_373 = local_t2p_l122_6062ad4e09_371
                    value_374 = value_373.tag
                    value_375 = value_374 == 0
                    value_376 = value_375
                    if not value_375:
                        value_377 = local_t2p_l122_6062ad4e09_371
                        value_378 = value_377.tag
                        value_379 = value_378 == 1
                        value_376 = value_379
                    if value_376:
                        value_381 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_381)
                        value_380 = value_381
                    else:
                        value_382 = local_t2p_l122_6062ad4e09_371
                        value_383 = _Cell(value_382)
                        _stmt_stack[-1].append(value_383)
                        value_384 = local_t2p_l120_83e9545801_358
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        value_386 = local_t2p_l121_e79894b9e9_365
                        value_387 = _Cell(value_386)
                        _stmt_stack[-1].append(value_387)
                        with _roots.heap.scope_context:
                            try:
                                value_388 = _Vector([], 0)
                                local_t2p_l123_b768544202_388 = _roots.bind(_Cell(value_388))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_390 = _roots.keep(local_t2p_l123_b768544202_388)
                            value_391 = value_390
                        value_392 = _Cell(value_391)
                        _stmt_stack[-1].append(value_392)
                        value_393 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_383, value_385, value_387, value_392)
                        _stmt_stack[-1].append(value_393)
                        value_380 = value_393
                    value_394 = _roots.keep(value_380)
                value_395 = _Cell(value_394)
                _stmt_stack[-1].append(value_395)
                value_396 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_354, value_395)
            except (_Return, _Thrown) as _stmt_error:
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
                value_397 = local_t2p_l89_8ab40717a2_65
                value_398 = _Cell(value_397)
                _stmt_stack[-1].append(value_398)
                value_399 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_398)
                _stmt_stack[-1].append(value_399)
                value_400 = _Cell(value_399)
                _stmt_stack[-1].append(value_400)
                value_401 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_400)
                if value_401:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_402 = local_t2p_l88_53a4f681e3_61.get()
                                _stmt_stack[-1].append(value_402)
                                value_403 = _Cell(value_402)
                                _stmt_stack[-1].append(value_403)
                                value_404 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_403)
                                _stmt_stack[-1].append(value_404)
                                local_t2p_l124_90f030d837_404 = value_404
                                _roots.scopes[-1].append(local_t2p_l124_90f030d837_404)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_406 = "schema"
                                value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_406,))
                                local_t2p_l125_dfc203f750_407 = value_407
                                _roots.scopes[-1].append(local_t2p_l125_dfc203f750_407)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_409 = local_t2p_l89_8ab40717a2_65
                                    value_410 = _Cell(value_409)
                                    _stmt_stack[-1].append(value_410)
                                    value_411 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_410)
                                    _stmt_stack[-1].append(value_411)
                                    local_t2p_l126_a538c967b7_411 = value_411
                                    _roots.scopes[-1].append(local_t2p_l126_a538c967b7_411)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_413 = local_t2p_l124_90f030d837_404
                                    value_414 = _Cell(value_413)
                                    _stmt_stack[-1].append(value_414)
                                    value_415 = local_t2p_l125_dfc203f750_407
                                    value_416 = _Cell(value_415)
                                    _stmt_stack[-1].append(value_416)
                                    value_417 = local_t2p_l126_a538c967b7_411
                                    value_418 = _Cell(value_417)
                                    _stmt_stack[-1].append(value_418)
                                    value_419 = _Cell(True)
                                    _stmt_stack[-1].append(value_419)
                                    value_420 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_414, value_416, value_418, value_419)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_421 = local_t2p_l126_a538c967b7_411
                                value_422 = value_421
                            value_423 = _roots.keep(value_422)
                    except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_424 = _Cell("params")
                            _stmt_stack[-1].append(value_424)
                            value_425 = _Cell(False)
                            _stmt_stack[-1].append(value_425)
                            value_426 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_424, value_425)
                            _stmt_stack[-1].append(value_426)
                            local_t2p_l127_ca7e0756c7_426 = _roots.bind(_Cell(value_426))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_428 = _Cell("parent")
                            _stmt_stack[-1].append(value_428)
                            value_429 = _Cell(False)
                            _stmt_stack[-1].append(value_429)
                            value_430 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_428, value_429)
                            _stmt_stack[-1].append(value_430)
                            local_t2p_l128_3a025aedb1_430 = _roots.bind(_Cell(value_430))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_432 = local_t2p_l127_ca7e0756c7_426.get()
                            _stmt_stack[-1].append(value_432)
                            value_433 = _Cell(value_432)
                            _stmt_stack[-1].append(value_433)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_434 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_434)
                                    local_t2p_l129_56603719a4_434 = value_434
                                    _roots.scopes[-1].append(local_t2p_l129_56603719a4_434)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_436 = local_t2p_l129_56603719a4_434
                                    value_437 = _Cell(value_436)
                                    _stmt_stack[-1].append(value_437)
                                    value_438 = local_t2p_l84_b80febd6a6_40.get()
                                    _stmt_stack[-1].append(value_438)
                                    value_439 = _Cell(value_438)
                                    _stmt_stack[-1].append(value_439)
                                    value_440 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_437, value_439)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_441 = local_t2p_l129_56603719a4_434
                                    value_442 = _Cell(value_441)
                                    _stmt_stack[-1].append(value_442)
                                    value_443 = _Cell("schemaPath")
                                    _stmt_stack[-1].append(value_443)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_444 = _Vector([], 0)
                                            local_t2p_l130_57da4bd172_444 = _roots.bind(_Cell(value_444))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_446 = _roots.keep(local_t2p_l130_57da4bd172_444)
                                            value_447 = _Cell(value_446)
                                            _stmt_stack[-1].append(value_447)
                                            value_448 = local_t2p_l84_b80febd6a6_40.get()
                                            _stmt_stack[-1].append(value_448)
                                            value_449 = _Cell(value_448)
                                            _stmt_stack[-1].append(value_449)
                                            value_450 = _Cell("schemaPath")
                                            _stmt_stack[-1].append(value_450)
                                            value_451 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_449, value_450)
                                            _stmt_stack[-1].append(value_451)
                                            value_452 = _Cell(value_451)
                                            _stmt_stack[-1].append(value_452)
                                            value_453 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_447, value_452)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_454 = local_t2p_l130_57da4bd172_444.get()
                                            _stmt_stack[-1].append(value_454)
                                            value_455 = local_t2p_l77_93acd82ba8_3.get()
                                            _stmt_stack[-1].append(value_455)
                                            value_456 = value_454.capacity
                                            try:
                                                value_454.cells.append(_Cell(value_455))
                                                value_457 = len(value_454.cells)
                                                value_454.capacity = value_456 if value_457 <= value_456 else max(value_457, max(1, value_456 * 2))
                                                if value_454.capacity != value_456:
                                                    value_454.owner = object()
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
                                        value_458 = _roots.keep(local_t2p_l130_57da4bd172_444)
                                        value_459 = value_458
                                    value_460 = _Cell(value_459)
                                    _stmt_stack[-1].append(value_460)
                                    value_461 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_460)
                                    _stmt_stack[-1].append(value_461)
                                    value_462 = _Cell(value_461)
                                    _stmt_stack[-1].append(value_462)
                                    value_463 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_442, value_443, value_462)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_464 = local_t2p_l129_56603719a4_434
                                    value_465 = _Cell(value_464)
                                    _stmt_stack[-1].append(value_465)
                                    value_466 = _Cell("path")
                                    _stmt_stack[-1].append(value_466)
                                    value_467 = local_t2p_l84_b80febd6a6_40.get()
                                    _stmt_stack[-1].append(value_467)
                                    value_468 = _Cell(value_467)
                                    _stmt_stack[-1].append(value_468)
                                    value_469 = _Cell("path")
                                    _stmt_stack[-1].append(value_469)
                                    value_470 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_468, value_469)
                                    _stmt_stack[-1].append(value_470)
                                    value_471 = _Cell(value_470)
                                    _stmt_stack[-1].append(value_471)
                                    value_472 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_465, value_466, value_471)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_473 = local_t2p_l129_56603719a4_434
                                value_474 = value_473
                            value_475 = _Cell(value_474)
                            _stmt_stack[-1].append(value_475)
                            value_476 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_433, value_475)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_477 = local_t2p_l77_93acd82ba8_3.get()
                            _stmt_stack[-1].append(value_477)
                            value_478 = _Cell(value_477)
                            _stmt_stack[-1].append(value_478)
                            value_479 = _Cell("_zod")
                            _stmt_stack[-1].append(value_479)
                            value_480 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_478, value_479)
                            _stmt_stack[-1].append(value_480)
                            value_481 = _Cell(value_480)
                            _stmt_stack[-1].append(value_481)
                            value_482 = _Cell("processJSONSchema")
                            _stmt_stack[-1].append(value_482)
                            value_483 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_481, value_482)
                            _stmt_stack[-1].append(value_483)
                            value_484 = _Cell(value_483)
                            _stmt_stack[-1].append(value_484)
                            value_485 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_484)
                            if value_485:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_486 = local_t2p_l77_93acd82ba8_3.get()
                                            _stmt_stack[-1].append(value_486)
                                            value_487 = _Cell(value_486)
                                            _stmt_stack[-1].append(value_487)
                                            value_488 = _Cell("_zod")
                                            _stmt_stack[-1].append(value_488)
                                            value_489 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_487, value_488)
                                            _stmt_stack[-1].append(value_489)
                                            local_t2p_l131_8161343142_489 = value_489
                                            _roots.scopes[-1].append(local_t2p_l131_8161343142_489)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_491 = local_t2p_l131_8161343142_489
                                            value_492 = _Cell(value_491)
                                            _stmt_stack[-1].append(value_492)
                                            value_493 = "processJSONSchema"
                                            value_494 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_493,))
                                            _stmt_stack[-1].append(value_494)
                                            value_495 = _Cell(value_494)
                                            _stmt_stack[-1].append(value_495)
                                            value_496 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_492, value_495)
                                            _stmt_stack[-1].append(value_496)
                                            local_t2p_l132_5f21fb8a24_496 = value_496
                                            _roots.scopes[-1].append(local_t2p_l132_5f21fb8a24_496)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_498 = local_t2p_l131_8161343142_489
                                            value_499 = _Cell(value_498)
                                            _stmt_stack[-1].append(value_499)
                                            value_500 = local_t2p_l132_5f21fb8a24_496
                                            value_501 = _Cell(value_500)
                                            _stmt_stack[-1].append(value_501)
                                            value_502 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_499, value_501)
                                            _stmt_stack[-1].append(value_502)
                                            local_t2p_l133_93c8fd8dd5_502 = value_502
                                            _roots.scopes[-1].append(local_t2p_l133_93c8fd8dd5_502)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_504 = local_t2p_l133_93c8fd8dd5_502
                                        value_505 = _Cell(value_504)
                                        _stmt_stack[-1].append(value_505)
                                        value_506 = local_t2p_l131_8161343142_489
                                        value_507 = _Cell(value_506)
                                        _stmt_stack[-1].append(value_507)
                                        value_508 = local_t2p_l132_5f21fb8a24_496
                                        value_509 = _Cell(value_508)
                                        _stmt_stack[-1].append(value_509)
                                        def value_510():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_511 = local_t2p_l78_74f2c69a00_4.get()
                                                    _stmt_stack[-1].append(value_511)
                                                    value_512 = _Cell(value_511)
                                                    _stmt_stack[-1].append(value_512)
                                                    value_513 = local_t2p_l88_53a4f681e3_61.get()
                                                    _stmt_stack[-1].append(value_513)
                                                    value_514 = _Cell(value_513)
                                                    _stmt_stack[-1].append(value_514)
                                                    value_515 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_514)
                                                    _stmt_stack[-1].append(value_515)
                                                    value_516 = _Cell(value_515)
                                                    _stmt_stack[-1].append(value_516)
                                                    value_517 = _Cell("schema")
                                                    _stmt_stack[-1].append(value_517)
                                                    value_518 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_516, value_517)
                                                    _stmt_stack[-1].append(value_518)
                                                    value_519 = _Cell(value_518)
                                                    _stmt_stack[-1].append(value_519)
                                                    value_520 = local_t2p_l127_ca7e0756c7_426.get()
                                                    _stmt_stack[-1].append(value_520)
                                                    value_521 = _Cell(value_520)
                                                    _stmt_stack[-1].append(value_521)
                                                    value_522 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_521)
                                                    _stmt_stack[-1].append(value_522)
                                                    value_523 = _Cell(value_522)
                                                    _stmt_stack[-1].append(value_523)
                                                    value_524 = _roots.keep(_Vector([value_512, value_519, value_523], 3))
                                                    local_t2p_l134_a802cd0be7_524 = _roots.bind(_Cell(value_524))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_526 = _roots.keep(local_t2p_l134_a802cd0be7_524)
                                                value_527 = value_526
                                            return value_527
                                        value_528 = _roots.keep(value_510())
                                        value_529 = _Cell(value_528)
                                        _stmt_stack[-1].append(value_529)
                                        value_530 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_505, value_507, value_509, value_529)
                                        _stmt_stack[-1].append(value_530)
                                        value_531 = value_530
                                except (_Return, _Thrown) as _stmt_error:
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
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_532 = _Cell("_json")
                                        _stmt_stack[-1].append(value_532)
                                        value_533 = _Cell(False)
                                        _stmt_stack[-1].append(value_533)
                                        value_534 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_532, value_533)
                                        _stmt_stack[-1].append(value_534)
                                        local_t2p_l135_096085a258_534 = _roots.bind(_Cell(value_534))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_536 = _Cell("processor")
                                        _stmt_stack[-1].append(value_536)
                                        value_537 = _Cell(False)
                                        _stmt_stack[-1].append(value_537)
                                        value_538 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_536, value_537)
                                        _stmt_stack[-1].append(value_538)
                                        local_t2p_l136_ae846fa7aa_538 = value_538
                                        _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_538)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_540 = local_t2p_l135_096085a258_534.get()
                                        _stmt_stack[-1].append(value_540)
                                        value_541 = _Cell(value_540)
                                        _stmt_stack[-1].append(value_541)
                                        value_542 = local_t2p_l88_53a4f681e3_61.get()
                                        _stmt_stack[-1].append(value_542)
                                        value_543 = _Cell(value_542)
                                        _stmt_stack[-1].append(value_543)
                                        value_544 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_543)
                                        _stmt_stack[-1].append(value_544)
                                        value_545 = _Cell(value_544)
                                        _stmt_stack[-1].append(value_545)
                                        value_546 = _Cell("schema")
                                        _stmt_stack[-1].append(value_546)
                                        value_547 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_545, value_546)
                                        _stmt_stack[-1].append(value_547)
                                        value_548 = _Cell(value_547)
                                        _stmt_stack[-1].append(value_548)
                                        value_549 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_541, value_548)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_550 = local_t2p_l136_ae846fa7aa_538
                                        value_551 = _Cell(value_550)
                                        _stmt_stack[-1].append(value_551)
                                        value_552 = local_t2p_l78_74f2c69a00_4.get()
                                        _stmt_stack[-1].append(value_552)
                                        value_553 = _Cell(value_552)
                                        _stmt_stack[-1].append(value_553)
                                        value_554 = _Cell("processors")
                                        _stmt_stack[-1].append(value_554)
                                        value_555 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_553, value_554)
                                        _stmt_stack[-1].append(value_555)
                                        value_556 = _Cell(value_555)
                                        _stmt_stack[-1].append(value_556)
                                        value_557 = local_t2p_l86_e42fdd540d_53.get()
                                        _stmt_stack[-1].append(value_557)
                                        value_558 = _Cell(value_557)
                                        _stmt_stack[-1].append(value_558)
                                        value_559 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_558)
                                        _stmt_stack[-1].append(value_559)
                                        value_560 = _Cell(value_559)
                                        _stmt_stack[-1].append(value_560)
                                        value_561 = _Cell("type")
                                        _stmt_stack[-1].append(value_561)
                                        value_562 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_560, value_561)
                                        _stmt_stack[-1].append(value_562)
                                        value_563 = _Cell(value_562)
                                        _stmt_stack[-1].append(value_563)
                                        value_564 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_556, value_563)
                                        _stmt_stack[-1].append(value_564)
                                        value_565 = _Cell(value_564)
                                        _stmt_stack[-1].append(value_565)
                                        value_566 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_551, value_565)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_567 = local_t2p_l136_ae846fa7aa_538
                                        value_568 = _Cell(value_567)
                                        _stmt_stack[-1].append(value_568)
                                        value_569 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_568)
                                        _stmt_stack[-1].append(value_569)
                                        value_570 = _Cell(value_569)
                                        _stmt_stack[-1].append(value_570)
                                        value_571 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_570)
                                        value_572 = not (value_571)
                                        value_573 = value_572
                                        value_574 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_573,))
                                        _stmt_stack[-1].append(value_574)
                                        value_575 = _Cell(value_574)
                                        _stmt_stack[-1].append(value_575)
                                        value_576 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_575)
                                        if value_576:
                                            def value_577():
                                                with _roots.heap.statement_context:
                                                    value_578 = _Cell("Error")
                                                    _stmt_stack[-1].append(value_578)
                                                    value_579 = _Cell(True)
                                                    _stmt_stack[-1].append(value_579)
                                                    value_580 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_578, value_579)
                                                    _stmt_stack[-1].append(value_580)
                                                    value_581 = _Cell(value_580)
                                                    _stmt_stack[-1].append(value_581)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_582 = "[toJSONSchema]: Non-representable type encountered: "
                                                            value_583 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_582,))
                                                            _stmt_stack[-1].append(value_583)
                                                            value_584 = _Cell(value_583)
                                                            _stmt_stack[-1].append(value_584)
                                                            value_585 = local_t2p_l86_e42fdd540d_53.get()
                                                            _stmt_stack[-1].append(value_585)
                                                            value_586 = _Cell(value_585)
                                                            _stmt_stack[-1].append(value_586)
                                                            value_587 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_586)
                                                            _stmt_stack[-1].append(value_587)
                                                            value_588 = _Cell(value_587)
                                                            _stmt_stack[-1].append(value_588)
                                                            value_589 = _Cell("type")
                                                            _stmt_stack[-1].append(value_589)
                                                            value_590 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_588, value_589)
                                                            _stmt_stack[-1].append(value_590)
                                                            value_591 = _Cell(value_590)
                                                            _stmt_stack[-1].append(value_591)
                                                            value_592 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_591)
                                                            _stmt_stack[-1].append(value_592)
                                                            value_593 = _Cell(value_592)
                                                            _stmt_stack[-1].append(value_593)
                                                            value_594 = ""
                                                            value_595 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_594,))
                                                            _stmt_stack[-1].append(value_595)
                                                            value_596 = _Cell(value_595)
                                                            _stmt_stack[-1].append(value_596)
                                                            value_597 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_593, value_596)
                                                            _stmt_stack[-1].append(value_597)
                                                            value_598 = _Cell(value_597)
                                                            _stmt_stack[-1].append(value_598)
                                                            value_599 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_584, value_598)
                                                            _stmt_stack[-1].append(value_599)
                                                            value_600 = _Cell(value_599)
                                                            _stmt_stack[-1].append(value_600)
                                                            value_601 = _roots.keep(_Vector([value_600], 1))
                                                            local_t2p_l137_81d478ef98_601 = _roots.bind(_Cell(value_601))
                                                        value_603 = _roots.keep(local_t2p_l137_81d478ef98_601)
                                                        value_604 = value_603
                                                    value_605 = _Cell(value_604)
                                                    _stmt_stack[-1].append(value_605)
                                                    value_606 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_581, value_605)
                                                    _stmt_stack[-1].append(value_606)
                                                    raise _Thrown("_exception_e18b50ad06c684", value_606, True)
                                            value_577()
                                        else:
                                            pass
                                    _stmt_stack.append([])
                                    try:
                                        value_607 = local_t2p_l136_ae846fa7aa_538
                                        value_608 = _Cell(value_607)
                                        _stmt_stack[-1].append(value_608)
                                        value_609 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_608)
                                        _stmt_stack[-1].append(value_609)
                                        value_610 = _Cell(value_609)
                                        _stmt_stack[-1].append(value_610)
                                        value_611 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_611)
                                        value_612 = _Cell(value_611)
                                        _stmt_stack[-1].append(value_612)
                                        def value_613():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_614 = local_t2p_l77_93acd82ba8_3.get()
                                                    _stmt_stack[-1].append(value_614)
                                                    value_615 = _Cell(value_614)
                                                    _stmt_stack[-1].append(value_615)
                                                    value_616 = local_t2p_l78_74f2c69a00_4.get()
                                                    _stmt_stack[-1].append(value_616)
                                                    value_617 = _Cell(value_616)
                                                    _stmt_stack[-1].append(value_617)
                                                    value_618 = local_t2p_l135_096085a258_534.get()
                                                    _stmt_stack[-1].append(value_618)
                                                    value_619 = _Cell(value_618)
                                                    _stmt_stack[-1].append(value_619)
                                                    value_620 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_619)
                                                    _stmt_stack[-1].append(value_620)
                                                    value_621 = _Cell(value_620)
                                                    _stmt_stack[-1].append(value_621)
                                                    value_622 = local_t2p_l127_ca7e0756c7_426.get()
                                                    _stmt_stack[-1].append(value_622)
                                                    value_623 = _Cell(value_622)
                                                    _stmt_stack[-1].append(value_623)
                                                    value_624 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_623)
                                                    _stmt_stack[-1].append(value_624)
                                                    value_625 = _Cell(value_624)
                                                    _stmt_stack[-1].append(value_625)
                                                    value_626 = _roots.keep(_Vector([value_615, value_617, value_621, value_625], 4))
                                                    local_t2p_l138_ca7e7b6362_626 = _roots.bind(_Cell(value_626))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_628 = _roots.keep(local_t2p_l138_ca7e7b6362_626)
                                                value_629 = value_628
                                            return value_629
                                        value_630 = _roots.keep(value_613())
                                        value_631 = _Cell(value_630)
                                        _stmt_stack[-1].append(value_631)
                                        value_632 = _Cell("processor")
                                        _stmt_stack[-1].append(value_632)
                                        value_633 = _Cell(True)
                                        _stmt_stack[-1].append(value_633)
                                        value_634 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_610, value_612, value_631, value_632, value_633)
                                        _stmt_stack[-1].append(value_634)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_635 = local_t2p_l128_3a025aedb1_430.get()
                            _stmt_stack[-1].append(value_635)
                            value_636 = _Cell(value_635)
                            _stmt_stack[-1].append(value_636)
                            value_637 = local_t2p_l77_93acd82ba8_3.get()
                            _stmt_stack[-1].append(value_637)
                            value_638 = _Cell(value_637)
                            _stmt_stack[-1].append(value_638)
                            value_639 = _Cell("_zod")
                            _stmt_stack[-1].append(value_639)
                            value_640 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_638, value_639)
                            _stmt_stack[-1].append(value_640)
                            value_641 = _Cell(value_640)
                            _stmt_stack[-1].append(value_641)
                            value_642 = _Cell("parent")
                            _stmt_stack[-1].append(value_642)
                            value_643 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_641, value_642)
                            _stmt_stack[-1].append(value_643)
                            value_644 = _Cell(value_643)
                            _stmt_stack[-1].append(value_644)
                            value_645 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_636, value_644)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_646 = local_t2p_l128_3a025aedb1_430.get()
                            _stmt_stack[-1].append(value_646)
                            value_647 = _Cell(value_646)
                            _stmt_stack[-1].append(value_647)
                            value_648 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_647)
                            _stmt_stack[-1].append(value_648)
                            value_649 = _Cell(value_648)
                            _stmt_stack[-1].append(value_649)
                            value_650 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_649)
                            if value_650:
                                with _roots.heap.statement_context:
                                    value_651 = local_t2p_l88_53a4f681e3_61.get()
                                    _stmt_stack[-1].append(value_651)
                                    value_652 = _Cell(value_651)
                                    _stmt_stack[-1].append(value_652)
                                    value_653 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_652)
                                    _stmt_stack[-1].append(value_653)
                                    value_654 = _Cell(value_653)
                                    _stmt_stack[-1].append(value_654)
                                    value_655 = _Cell("ref")
                                    _stmt_stack[-1].append(value_655)
                                    value_656 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_654, value_655)
                                    _stmt_stack[-1].append(value_656)
                                    value_657 = _Cell(value_656)
                                    _stmt_stack[-1].append(value_657)
                                    value_658 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_657)
                                    value_659 = not (value_658)
                                    value_660 = value_659
                                    value_661 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_660,))
                                    _stmt_stack[-1].append(value_661)
                                    value_662 = _Cell(value_661)
                                    _stmt_stack[-1].append(value_662)
                                    value_663 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_662)
                                    if value_663:
                                        def value_664():
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_665 = local_t2p_l88_53a4f681e3_61.get()
                                                        _stmt_stack[-1].append(value_665)
                                                        value_666 = _Cell(value_665)
                                                        _stmt_stack[-1].append(value_666)
                                                        value_667 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_666)
                                                        _stmt_stack[-1].append(value_667)
                                                        local_t2p_l139_5521bc3a57_667 = value_667
                                                        _roots.scopes[-1].append(local_t2p_l139_5521bc3a57_667)
                                                    try:
                                                        value_669 = "ref"
                                                        value_670 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_669,))
                                                        local_t2p_l140_e536a2cffc_670 = value_670
                                                        _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_670)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_672 = local_t2p_l128_3a025aedb1_430.get()
                                                            _stmt_stack[-1].append(value_672)
                                                            value_673 = _Cell(value_672)
                                                            _stmt_stack[-1].append(value_673)
                                                            value_674 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_673)
                                                            _stmt_stack[-1].append(value_674)
                                                            local_t2p_l141_870182163f_674 = value_674
                                                            _roots.scopes[-1].append(local_t2p_l141_870182163f_674)
                                                        with _roots.heap.statement_context:
                                                            value_676 = local_t2p_l139_5521bc3a57_667
                                                            value_677 = _Cell(value_676)
                                                            _stmt_stack[-1].append(value_677)
                                                            value_678 = local_t2p_l140_e536a2cffc_670
                                                            value_679 = _Cell(value_678)
                                                            _stmt_stack[-1].append(value_679)
                                                            value_680 = local_t2p_l141_870182163f_674
                                                            value_681 = _Cell(value_680)
                                                            _stmt_stack[-1].append(value_681)
                                                            value_682 = _Cell(True)
                                                            _stmt_stack[-1].append(value_682)
                                                            value_683 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_677, value_679, value_681, value_682)
                                                        value_684 = local_t2p_l141_870182163f_674
                                                        value_685 = value_684
                                                    value_686 = _roots.keep(value_685)
                                        value_664()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_687 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:2563")
                                    _stmt_stack[-1].append(value_687)
                                    value_688 = _Cell("processSchema")
                                    _stmt_stack[-1].append(value_688)
                                    value_689 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_689)
                                    value_690 = _Cell("function processSchema(schema, ctx, _params = { path: [], schemaPath: [] }) {\n    var _a;\n    const def = schema._zod.def;\n    // check for schema in seens\n    const seen = ctx.seen.get(schema);\n    if (seen) {\n        seen.count++;\n        // check if cycle\n        const isCycle = _params.schemaPath.includes(schema);\n        if (isCycle) {\n            seen.cycle = _params.path;\n        }\n        return seen.schema;\n    }\n    // initialize\n    const result = { schema: {}, count: 1, cycle: undefined, path: _params.path };\n    ctx.seen.set(schema, result);\n    ctx.sharedDefsExtractedFor = undefined;\n    ctx.sharedEmitDoneFor = undefined;\n    // custom method overrides default behavior\n    const overrideSchema = schema._zod.toJSONSchema?.();\n    if (overrideSchema) {\n        result.schema = overrideSchema;\n    }\n    else {\n        const params = {\n            ..._params,\n            schemaPath: [..._params.schemaPath, schema],\n            path: _params.path,\n        };\n        if (schema._zod.processJSONSchema) {\n            schema._zod.processJSONSchema(ctx, result.schema, params);\n        }\n        else {\n            const _json = result.schema;\n            const processor = ctx.processors[def.type];\n            if (!processor) {\n                throw new Error(`[toJSONSchema]: Non-representable type encountered: ${def.type}`);\n            }\n            processor(schema, ctx, _json, params);\n        }\n        const parent = schema._zod.parent;\n        if (parent) {\n            // Also set ref if processor didn't (for inheritance)\n            if (!result.ref)\n                result.ref = parent;\n            processSchema(parent, ctx, params);\n            ctx.seen.get(parent).isParent = true;\n        }\n    }\n    // metadata\n    const meta = ctx.metadataRegistry.get(schema);\n    if (meta)\n        assignProps(result.schema, meta);\n    if (ctx.io === \"input\" && isTransforming(schema)) {\n        // examples/defaults only apply to output type of pipe\n        delete result.schema.examples;\n        delete result.schema.default;\n    }\n    // set prefault as default\n    if (ctx.io === \"input\" && \"_prefault\" in result.schema)\n        (_a = result.schema).default ?? (_a.default = result.schema._prefault);\n    delete result.schema._prefault;\n    // pulling fresh from ctx.seen in case it was overwritten\n    const _result = ctx.seen.get(schema);\n    return _result.schema;\n}")
                                    _stmt_stack[-1].append(value_690)
                                    value_691 = _Cell(True)
                                    _stmt_stack[-1].append(value_691)
                                    value_692 = _Cell(True)
                                    _stmt_stack[-1].append(value_692)
                                    def value_693():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_693()
                                        return _Function(unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f, invoke, clone, state._function_code(unit_c6a7479416f5.fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f), (state, ))
                                    value_694 = _roots.keep(value_693())
                                    value_695 = _Cell(value_694)
                                    _stmt_stack[-1].append(value_695)
                                    value_696 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_687, value_688, value_689, value_690, value_691, value_692, value_695)
                                    _stmt_stack[-1].append(value_696)
                                    value_697 = _Cell(value_696)
                                    _stmt_stack[-1].append(value_697)
                                    value_698 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_698)
                                    value_699 = _Cell(value_698)
                                    _stmt_stack[-1].append(value_699)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_700 = local_t2p_l128_3a025aedb1_430.get()
                                            _stmt_stack[-1].append(value_700)
                                            value_701 = _Cell(value_700)
                                            _stmt_stack[-1].append(value_701)
                                            value_702 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_701)
                                            _stmt_stack[-1].append(value_702)
                                            value_703 = _Cell(value_702)
                                            _stmt_stack[-1].append(value_703)
                                            value_704 = local_t2p_l78_74f2c69a00_4.get()
                                            _stmt_stack[-1].append(value_704)
                                            value_705 = _Cell(value_704)
                                            _stmt_stack[-1].append(value_705)
                                            value_706 = local_t2p_l127_ca7e0756c7_426.get()
                                            _stmt_stack[-1].append(value_706)
                                            value_707 = _Cell(value_706)
                                            _stmt_stack[-1].append(value_707)
                                            value_708 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_707)
                                            _stmt_stack[-1].append(value_708)
                                            value_709 = _Cell(value_708)
                                            _stmt_stack[-1].append(value_709)
                                            value_710 = _roots.keep(_Vector([value_703, value_705, value_709], 3))
                                            local_t2p_l142_7614050236_710 = _roots.bind(_Cell(value_710))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_712 = _roots.keep(local_t2p_l142_7614050236_710)
                                        value_713 = value_712
                                    value_714 = _Cell(value_713)
                                    _stmt_stack[-1].append(value_714)
                                    value_715 = _Cell("processSchema")
                                    _stmt_stack[-1].append(value_715)
                                    value_716 = _Cell(True)
                                    _stmt_stack[-1].append(value_716)
                                    value_717 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_697, value_699, value_714, value_715, value_716)
                                    _stmt_stack[-1].append(value_717)
                                except (_Return, _Thrown) as _stmt_error:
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
                                            def value_718():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_719 = local_t2p_l78_74f2c69a00_4.get()
                                                        _stmt_stack[-1].append(value_719)
                                                        value_720 = _Cell(value_719)
                                                        _stmt_stack[-1].append(value_720)
                                                        value_721 = _Cell("seen")
                                                        _stmt_stack[-1].append(value_721)
                                                        value_722 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_720, value_721)
                                                        _stmt_stack[-1].append(value_722)
                                                        local_t2p_l143_6d81c35155_722 = value_722
                                                        _roots.scopes[-1].append(local_t2p_l143_6d81c35155_722)
                                                    with _roots.heap.statement_context:
                                                        value_724 = local_t2p_l143_6d81c35155_722
                                                        value_725 = _Cell(value_724)
                                                        _stmt_stack[-1].append(value_725)
                                                        value_726 = "get"
                                                        value_727 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_726,))
                                                        _stmt_stack[-1].append(value_727)
                                                        value_728 = _Cell(value_727)
                                                        _stmt_stack[-1].append(value_728)
                                                        value_729 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_725, value_728)
                                                        _stmt_stack[-1].append(value_729)
                                                        local_t2p_l144_afba9a0f90_729 = value_729
                                                        _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_729)
                                                    with _roots.heap.statement_context:
                                                        value_731 = local_t2p_l143_6d81c35155_722
                                                        value_732 = _Cell(value_731)
                                                        _stmt_stack[-1].append(value_732)
                                                        value_733 = local_t2p_l144_afba9a0f90_729
                                                        value_734 = _Cell(value_733)
                                                        _stmt_stack[-1].append(value_734)
                                                        value_735 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_732, value_734)
                                                        _stmt_stack[-1].append(value_735)
                                                        local_t2p_l145_0cd52f4c23_735 = value_735
                                                        _roots.scopes[-1].append(local_t2p_l145_0cd52f4c23_735)
                                                    value_737 = local_t2p_l145_0cd52f4c23_735
                                                    value_738 = _Cell(value_737)
                                                    _stmt_stack[-1].append(value_738)
                                                    value_739 = local_t2p_l143_6d81c35155_722
                                                    value_740 = _Cell(value_739)
                                                    _stmt_stack[-1].append(value_740)
                                                    value_741 = local_t2p_l144_afba9a0f90_729
                                                    value_742 = _Cell(value_741)
                                                    _stmt_stack[-1].append(value_742)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_743 = local_t2p_l128_3a025aedb1_430.get()
                                                            _stmt_stack[-1].append(value_743)
                                                            value_744 = _Cell(value_743)
                                                            _stmt_stack[-1].append(value_744)
                                                            value_745 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_744)
                                                            _stmt_stack[-1].append(value_745)
                                                            value_746 = _Cell(value_745)
                                                            _stmt_stack[-1].append(value_746)
                                                            value_747 = _roots.keep(_Vector([value_746], 1))
                                                            local_t2p_l146_e0c98ecf34_747 = _roots.bind(_Cell(value_747))
                                                        value_749 = _roots.keep(local_t2p_l146_e0c98ecf34_747)
                                                        value_750 = value_749
                                                    value_751 = _Cell(value_750)
                                                    _stmt_stack[-1].append(value_751)
                                                    value_752 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_738, value_740, value_742, value_751)
                                                    _stmt_stack[-1].append(value_752)
                                                    value_753 = value_752
                                                return value_753
                                            value_754 = _roots.keep(value_718())
                                            local_t2p_l147_f90dc91665_754 = _roots.bind(_Cell(value_754))
                                        try:
                                            value_756 = "isParent"
                                            value_757 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_756,))
                                            local_t2p_l148_6d4368a803_757 = _roots.bind(_Cell(value_757))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_759():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_760 = True
                                                    value_761 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_760,))
                                                    local_t2p_l149_a3697c3e83_761 = value_761
                                                    _roots.scopes[-1].append(local_t2p_l149_a3697c3e83_761)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_763 = local_t2p_l147_f90dc91665_754.get()
                                                    _stmt_stack[-1].append(value_763)
                                                    value_764 = _Cell(value_763)
                                                    _stmt_stack[-1].append(value_764)
                                                    value_765 = local_t2p_l148_6d4368a803_757.get()
                                                    _stmt_stack[-1].append(value_765)
                                                    value_766 = _Cell(value_765)
                                                    _stmt_stack[-1].append(value_766)
                                                    value_767 = local_t2p_l149_a3697c3e83_761
                                                    value_768 = _Cell(value_767)
                                                    _stmt_stack[-1].append(value_768)
                                                    value_769 = _Cell(True)
                                                    _stmt_stack[-1].append(value_769)
                                                    value_770 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_764, value_766, value_768, value_769)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_771 = local_t2p_l149_a3697c3e83_761
                                                value_772 = value_771
                                            return value_772
                                        value_773 = _roots.keep(value_759())
                                        value_774 = value_773
                            else:
                                pass
            _stmt_stack.append([])
            try:
                value_775 = local_t2p_l90_7eadb0def4_69
                value_776 = _Cell(value_775)
                _stmt_stack[-1].append(value_776)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_777 = local_t2p_l78_74f2c69a00_4.get()
                        _stmt_stack[-1].append(value_777)
                        value_778 = _Cell(value_777)
                        _stmt_stack[-1].append(value_778)
                        value_779 = _Cell("metadataRegistry")
                        _stmt_stack[-1].append(value_779)
                        value_780 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_778, value_779)
                        _stmt_stack[-1].append(value_780)
                        local_t2p_l150_e87f8ce08f_780 = value_780
                        _roots.scopes[-1].append(local_t2p_l150_e87f8ce08f_780)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_782 = local_t2p_l150_e87f8ce08f_780
                        value_783 = _Cell(value_782)
                        _stmt_stack[-1].append(value_783)
                        value_784 = "get"
                        value_785 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_784,))
                        _stmt_stack[-1].append(value_785)
                        value_786 = _Cell(value_785)
                        _stmt_stack[-1].append(value_786)
                        value_787 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_783, value_786)
                        _stmt_stack[-1].append(value_787)
                        local_t2p_l151_9fc4f6207a_787 = value_787
                        _roots.scopes[-1].append(local_t2p_l151_9fc4f6207a_787)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_789 = local_t2p_l150_e87f8ce08f_780
                        value_790 = _Cell(value_789)
                        _stmt_stack[-1].append(value_790)
                        value_791 = local_t2p_l151_9fc4f6207a_787
                        value_792 = _Cell(value_791)
                        _stmt_stack[-1].append(value_792)
                        value_793 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_790, value_792)
                        _stmt_stack[-1].append(value_793)
                        local_t2p_l152_3241db987f_793 = value_793
                        _roots.scopes[-1].append(local_t2p_l152_3241db987f_793)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_795 = local_t2p_l152_3241db987f_793
                    value_796 = _Cell(value_795)
                    _stmt_stack[-1].append(value_796)
                    value_797 = local_t2p_l150_e87f8ce08f_780
                    value_798 = _Cell(value_797)
                    _stmt_stack[-1].append(value_798)
                    value_799 = local_t2p_l151_9fc4f6207a_787
                    value_800 = _Cell(value_799)
                    _stmt_stack[-1].append(value_800)
                    with _roots.heap.scope_context:
                        try:
                            value_801 = local_t2p_l77_93acd82ba8_3.get()
                            value_802 = _Cell(value_801)
                            value_803 = _Vector([value_802], 1)
                            local_t2p_l153_32630c5be0_803 = _roots.bind(_Cell(value_803))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_805 = _roots.keep(local_t2p_l153_32630c5be0_803)
                        value_806 = value_805
                    value_807 = _Cell(value_806)
                    _stmt_stack[-1].append(value_807)
                    value_808 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_796, value_798, value_800, value_807)
                    _stmt_stack[-1].append(value_808)
                    value_809 = value_808
                value_810 = _Cell(value_809)
                _stmt_stack[-1].append(value_810)
                value_811 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_776, value_810)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_812 = local_t2p_l90_7eadb0def4_69
                value_813 = _Cell(value_812)
                _stmt_stack[-1].append(value_813)
                value_814 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_813)
                _stmt_stack[-1].append(value_814)
                value_815 = _Cell(value_814)
                _stmt_stack[-1].append(value_815)
                value_816 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_815)
                if value_816:
                    _stmt_stack.append([])
                    try:
                        value_817 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:99")
                        _stmt_stack[-1].append(value_817)
                        value_818 = _Cell("assignProps")
                        _stmt_stack[-1].append(value_818)
                        value_819 = _Cell(1.0)
                        _stmt_stack[-1].append(value_819)
                        value_820 = _Cell("function assignProps(target, ...sources) {\n    for (const source of sources) {\n        for (const key of Reflect.ownKeys(source)) {\n            if (Object.prototype.propertyIsEnumerable.call(source, key)) {\n                assignProp(target, key, source[key]);\n            }\n        }\n    }\n    return target;\n}")
                        _stmt_stack[-1].append(value_820)
                        value_821 = _Cell(True)
                        _stmt_stack[-1].append(value_821)
                        value_822 = _Cell(True)
                        _stmt_stack[-1].append(value_822)
                        def value_823():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_823()
                            return _Function(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b, invoke, clone, state._function_code(unit_32323df03657.fn____npm_cache_packages_e149b34141797f1bdf_f68eafa66b), (state, ))
                        value_824 = _roots.keep(value_823())
                        value_825 = _Cell(value_824)
                        _stmt_stack[-1].append(value_825)
                        value_826 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_817, value_818, value_819, value_820, value_821, value_822, value_825)
                        _stmt_stack[-1].append(value_826)
                        value_827 = _Cell(value_826)
                        _stmt_stack[-1].append(value_827)
                        value_828 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_828)
                        value_829 = _Cell(value_828)
                        _stmt_stack[-1].append(value_829)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_830 = local_t2p_l88_53a4f681e3_61.get()
                                _stmt_stack[-1].append(value_830)
                                value_831 = _Cell(value_830)
                                _stmt_stack[-1].append(value_831)
                                value_832 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_831)
                                _stmt_stack[-1].append(value_832)
                                value_833 = _Cell(value_832)
                                _stmt_stack[-1].append(value_833)
                                value_834 = _Cell("schema")
                                _stmt_stack[-1].append(value_834)
                                value_835 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_833, value_834)
                                _stmt_stack[-1].append(value_835)
                                value_836 = _Cell(value_835)
                                _stmt_stack[-1].append(value_836)
                                value_837 = local_t2p_l90_7eadb0def4_69
                                value_838 = _Cell(value_837)
                                _stmt_stack[-1].append(value_838)
                                value_839 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_838)
                                _stmt_stack[-1].append(value_839)
                                value_840 = _Cell(value_839)
                                _stmt_stack[-1].append(value_840)
                                value_841 = _roots.keep(_Vector([value_836, value_840], 2))
                                local_t2p_l154_d6377fcd0c_841 = _roots.bind(_Cell(value_841))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_843 = _roots.keep(local_t2p_l154_d6377fcd0c_841)
                            value_844 = value_843
                        value_845 = _Cell(value_844)
                        _stmt_stack[-1].append(value_845)
                        value_846 = _Cell("assignProps")
                        _stmt_stack[-1].append(value_846)
                        value_847 = _Cell(True)
                        _stmt_stack[-1].append(value_847)
                        value_848 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_827, value_829, value_845, value_846, value_847)
                        _stmt_stack[-1].append(value_848)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_849 = local_t2p_l78_74f2c69a00_4.get()
                        _stmt_stack[-1].append(value_849)
                        value_850 = _Cell(value_849)
                        _stmt_stack[-1].append(value_850)
                        value_851 = _Cell("io")
                        _stmt_stack[-1].append(value_851)
                        value_852 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_850, value_851)
                        _stmt_stack[-1].append(value_852)
                        value_853 = _Cell(value_852)
                        _stmt_stack[-1].append(value_853)
                        value_854 = "input"
                        value_855 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_854,))
                        _stmt_stack[-1].append(value_855)
                        value_856 = _Cell(value_855)
                        _stmt_stack[-1].append(value_856)
                        value_857 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_853, value_856)
                        value_858 = value_857
                        value_859 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_858,))
                        _stmt_stack[-1].append(value_859)
                        local_t2p_l155_a896252f35_859 = value_859
                        _roots.scopes[-1].append(local_t2p_l155_a896252f35_859)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_861 = local_t2p_l155_a896252f35_859
                    value_862 = _Cell(value_861)
                    _stmt_stack[-1].append(value_862)
                    value_863 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_862)
                    if value_863:
                        value_865 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344")
                        _stmt_stack[-1].append(value_865)
                        value_866 = _Cell("isTransforming")
                        _stmt_stack[-1].append(value_866)
                        value_867 = _Cell(2.0)
                        _stmt_stack[-1].append(value_867)
                        value_868 = _Cell("function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}")
                        _stmt_stack[-1].append(value_868)
                        value_869 = _Cell(True)
                        _stmt_stack[-1].append(value_869)
                        value_870 = _Cell(True)
                        _stmt_stack[-1].append(value_870)
                        def value_871():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_871()
                            return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                        value_872 = _roots.keep(value_871())
                        value_873 = _Cell(value_872)
                        _stmt_stack[-1].append(value_873)
                        value_874 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_865, value_866, value_867, value_868, value_869, value_870, value_873)
                        _stmt_stack[-1].append(value_874)
                        value_875 = _Cell(value_874)
                        _stmt_stack[-1].append(value_875)
                        value_876 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_876)
                        value_877 = _Cell(value_876)
                        _stmt_stack[-1].append(value_877)
                        with _roots.heap.scope_context:
                            try:
                                value_878 = local_t2p_l77_93acd82ba8_3.get()
                                value_879 = _Cell(value_878)
                                value_880 = _Vector([value_879], 1)
                                local_t2p_l156_cfe87aebb9_880 = _roots.bind(_Cell(value_880))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_882 = _roots.keep(local_t2p_l156_cfe87aebb9_880)
                            value_883 = value_882
                        value_884 = _Cell(value_883)
                        _stmt_stack[-1].append(value_884)
                        value_885 = _Cell("isTransforming")
                        _stmt_stack[-1].append(value_885)
                        value_886 = _Cell(True)
                        _stmt_stack[-1].append(value_886)
                        value_887 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_875, value_877, value_884, value_885, value_886)
                        _stmt_stack[-1].append(value_887)
                        value_864 = value_887
                    else:
                        value_888 = local_t2p_l155_a896252f35_859
                        value_864 = value_888
                    value_889 = _roots.keep(value_864)
                value_890 = _Cell(value_889)
                _stmt_stack[-1].append(value_890)
                value_891 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_890)
                if value_891:
                    _stmt_stack.append([])
                    try:
                        value_892 = local_t2p_l88_53a4f681e3_61.get()
                        _stmt_stack[-1].append(value_892)
                        value_893 = _Cell(value_892)
                        _stmt_stack[-1].append(value_893)
                        value_894 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_893)
                        _stmt_stack[-1].append(value_894)
                        value_895 = _Cell(value_894)
                        _stmt_stack[-1].append(value_895)
                        value_896 = _Cell("schema")
                        _stmt_stack[-1].append(value_896)
                        value_897 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_895, value_896)
                        _stmt_stack[-1].append(value_897)
                        value_898 = _Cell(value_897)
                        _stmt_stack[-1].append(value_898)
                        value_899 = "examples"
                        value_900 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_899,))
                        _stmt_stack[-1].append(value_900)
                        value_901 = _Cell(value_900)
                        _stmt_stack[-1].append(value_901)
                        value_902 = _Cell(True)
                        _stmt_stack[-1].append(value_902)
                        value_903 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_898, value_901, value_902)
                        value_904 = value_903
                        value_905 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_904,))
                        _stmt_stack[-1].append(value_905)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_906 = local_t2p_l88_53a4f681e3_61.get()
                        _stmt_stack[-1].append(value_906)
                        value_907 = _Cell(value_906)
                        _stmt_stack[-1].append(value_907)
                        value_908 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_907)
                        _stmt_stack[-1].append(value_908)
                        value_909 = _Cell(value_908)
                        _stmt_stack[-1].append(value_909)
                        value_910 = _Cell("schema")
                        _stmt_stack[-1].append(value_910)
                        value_911 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_909, value_910)
                        _stmt_stack[-1].append(value_911)
                        value_912 = _Cell(value_911)
                        _stmt_stack[-1].append(value_912)
                        value_913 = "default"
                        value_914 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_913,))
                        _stmt_stack[-1].append(value_914)
                        value_915 = _Cell(value_914)
                        _stmt_stack[-1].append(value_915)
                        value_916 = _Cell(True)
                        _stmt_stack[-1].append(value_916)
                        value_917 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_912, value_915, value_916)
                        value_918 = value_917
                        value_919 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_918,))
                        _stmt_stack[-1].append(value_919)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_920 = local_t2p_l78_74f2c69a00_4.get()
                        _stmt_stack[-1].append(value_920)
                        value_921 = _Cell(value_920)
                        _stmt_stack[-1].append(value_921)
                        value_922 = _Cell("io")
                        _stmt_stack[-1].append(value_922)
                        value_923 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_921, value_922)
                        _stmt_stack[-1].append(value_923)
                        value_924 = _Cell(value_923)
                        _stmt_stack[-1].append(value_924)
                        value_925 = "input"
                        value_926 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_925,))
                        _stmt_stack[-1].append(value_926)
                        value_927 = _Cell(value_926)
                        _stmt_stack[-1].append(value_927)
                        value_928 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_924, value_927)
                        value_929 = value_928
                        value_930 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_929,))
                        _stmt_stack[-1].append(value_930)
                        local_t2p_l157_50fb04dc1b_930 = value_930
                        _roots.scopes[-1].append(local_t2p_l157_50fb04dc1b_930)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_932 = local_t2p_l157_50fb04dc1b_930
                    value_933 = _Cell(value_932)
                    _stmt_stack[-1].append(value_933)
                    value_934 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_933)
                    if value_934:
                        value_936 = local_t2p_l88_53a4f681e3_61.get()
                        _stmt_stack[-1].append(value_936)
                        value_937 = _Cell(value_936)
                        _stmt_stack[-1].append(value_937)
                        value_938 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_937)
                        _stmt_stack[-1].append(value_938)
                        value_939 = _Cell(value_938)
                        _stmt_stack[-1].append(value_939)
                        value_940 = _Cell("schema")
                        _stmt_stack[-1].append(value_940)
                        value_941 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_939, value_940)
                        _stmt_stack[-1].append(value_941)
                        value_942 = _Cell(value_941)
                        _stmt_stack[-1].append(value_942)
                        value_943 = "_prefault"
                        value_944 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_943,))
                        _stmt_stack[-1].append(value_944)
                        value_945 = _Cell(value_944)
                        _stmt_stack[-1].append(value_945)
                        value_946 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_942, value_945)
                        value_947 = value_946
                        value_948 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_947,))
                        _stmt_stack[-1].append(value_948)
                        value_935 = value_948
                    else:
                        value_949 = local_t2p_l157_50fb04dc1b_930
                        value_935 = value_949
                    value_950 = _roots.keep(value_935)
                value_951 = _Cell(value_950)
                _stmt_stack[-1].append(value_951)
                value_952 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_951)
                if value_952:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_953 = local_t2p_l88_53a4f681e3_61.get()
                                            _stmt_stack[-1].append(value_953)
                                            value_954 = _Cell(value_953)
                                            _stmt_stack[-1].append(value_954)
                                            value_955 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_954)
                                            _stmt_stack[-1].append(value_955)
                                            value_956 = _Cell(value_955)
                                            _stmt_stack[-1].append(value_956)
                                            value_957 = _Cell("schema")
                                            _stmt_stack[-1].append(value_957)
                                            value_958 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_956, value_957)
                                            _stmt_stack[-1].append(value_958)
                                            local_t2p_l158_d72a5b5a82_958 = value_958
                                            _roots.scopes[-1].append(local_t2p_l158_d72a5b5a82_958)
                                        with _roots.heap.statement_context:
                                            value_960 = local_t2p_l85_d19e62c43f_44
                                            value_961 = _Cell(value_960)
                                            _stmt_stack[-1].append(value_961)
                                            value_962 = local_t2p_l158_d72a5b5a82_958
                                            value_963 = _Cell(value_962)
                                            _stmt_stack[-1].append(value_963)
                                            value_964 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_961, value_963)
                                        value_965 = local_t2p_l158_d72a5b5a82_958
                                        value_966 = value_965
                                    value_967 = _roots.keep(value_966)
                                value_968 = _Cell(value_967)
                                _stmt_stack[-1].append(value_968)
                                value_969 = _Cell("default")
                                _stmt_stack[-1].append(value_969)
                                value_970 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_968, value_969)
                                _stmt_stack[-1].append(value_970)
                                local_t2p_l159_6525af1b89_970 = value_970
                                _roots.scopes[-1].append(local_t2p_l159_6525af1b89_970)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_972 = local_t2p_l159_6525af1b89_970
                            value_973 = value_972.tag
                            value_974 = value_973 == 0
                            value_975 = value_974
                            if not value_974:
                                value_976 = local_t2p_l159_6525af1b89_970
                                value_977 = value_976.tag
                                value_978 = value_977 == 1
                                value_975 = value_978
                            if value_975:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_980 = local_t2p_l85_d19e62c43f_44
                                        value_981 = _Cell(value_980)
                                        _stmt_stack[-1].append(value_981)
                                        value_982 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_981)
                                        _stmt_stack[-1].append(value_982)
                                        local_t2p_l160_dba3228c45_982 = value_982
                                        _roots.scopes[-1].append(local_t2p_l160_dba3228c45_982)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_984 = "default"
                                        value_985 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_984,))
                                        local_t2p_l161_56399994a4_985 = value_985
                                        _roots.scopes[-1].append(local_t2p_l161_56399994a4_985)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_987 = local_t2p_l88_53a4f681e3_61.get()
                                            _stmt_stack[-1].append(value_987)
                                            value_988 = _Cell(value_987)
                                            _stmt_stack[-1].append(value_988)
                                            value_989 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_988)
                                            _stmt_stack[-1].append(value_989)
                                            value_990 = _Cell(value_989)
                                            _stmt_stack[-1].append(value_990)
                                            value_991 = _Cell("schema")
                                            _stmt_stack[-1].append(value_991)
                                            value_992 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_990, value_991)
                                            _stmt_stack[-1].append(value_992)
                                            value_993 = _Cell(value_992)
                                            _stmt_stack[-1].append(value_993)
                                            value_994 = _Cell("_prefault")
                                            _stmt_stack[-1].append(value_994)
                                            value_995 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_993, value_994)
                                            _stmt_stack[-1].append(value_995)
                                            local_t2p_l162_8080691cd2_995 = value_995
                                            _roots.scopes[-1].append(local_t2p_l162_8080691cd2_995)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_997 = local_t2p_l160_dba3228c45_982
                                            value_998 = _Cell(value_997)
                                            _stmt_stack[-1].append(value_998)
                                            value_999 = local_t2p_l161_56399994a4_985
                                            value_1000 = _Cell(value_999)
                                            _stmt_stack[-1].append(value_1000)
                                            value_1001 = local_t2p_l162_8080691cd2_995
                                            value_1002 = _Cell(value_1001)
                                            _stmt_stack[-1].append(value_1002)
                                            value_1003 = _Cell(True)
                                            _stmt_stack[-1].append(value_1003)
                                            value_1004 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_998, value_1000, value_1002, value_1003)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_1005 = local_t2p_l162_8080691cd2_995
                                        value_1006 = value_1005
                                    value_1007 = _roots.keep(value_1006)
                                value_979 = value_1007
                            else:
                                value_1008 = local_t2p_l159_6525af1b89_970
                                value_979 = value_1008
                            value_1009 = _roots.keep(value_979)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1010 = local_t2p_l88_53a4f681e3_61.get()
                _stmt_stack[-1].append(value_1010)
                value_1011 = _Cell(value_1010)
                _stmt_stack[-1].append(value_1011)
                value_1012 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1011)
                _stmt_stack[-1].append(value_1012)
                value_1013 = _Cell(value_1012)
                _stmt_stack[-1].append(value_1013)
                value_1014 = _Cell("schema")
                _stmt_stack[-1].append(value_1014)
                value_1015 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1013, value_1014)
                _stmt_stack[-1].append(value_1015)
                value_1016 = _Cell(value_1015)
                _stmt_stack[-1].append(value_1016)
                value_1017 = "_prefault"
                value_1018 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1017,))
                _stmt_stack[-1].append(value_1018)
                value_1019 = _Cell(value_1018)
                _stmt_stack[-1].append(value_1019)
                value_1020 = _Cell(True)
                _stmt_stack[-1].append(value_1020)
                value_1021 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_1016, value_1019, value_1020)
                value_1022 = value_1021
                value_1023 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1022,))
                _stmt_stack[-1].append(value_1023)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1024 = local_t2p_l91_73f9084c56_73
                value_1025 = _Cell(value_1024)
                _stmt_stack[-1].append(value_1025)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1026 = local_t2p_l78_74f2c69a00_4.get()
                        _stmt_stack[-1].append(value_1026)
                        value_1027 = _Cell(value_1026)
                        _stmt_stack[-1].append(value_1027)
                        value_1028 = _Cell("seen")
                        _stmt_stack[-1].append(value_1028)
                        value_1029 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1027, value_1028)
                        _stmt_stack[-1].append(value_1029)
                        local_t2p_l163_2b47db7f96_1029 = value_1029
                        _roots.scopes[-1].append(local_t2p_l163_2b47db7f96_1029)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1031 = local_t2p_l163_2b47db7f96_1029
                        value_1032 = _Cell(value_1031)
                        _stmt_stack[-1].append(value_1032)
                        value_1033 = "get"
                        value_1034 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1033,))
                        _stmt_stack[-1].append(value_1034)
                        value_1035 = _Cell(value_1034)
                        _stmt_stack[-1].append(value_1035)
                        value_1036 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1032, value_1035)
                        _stmt_stack[-1].append(value_1036)
                        local_t2p_l164_eedf7b2887_1036 = value_1036
                        _roots.scopes[-1].append(local_t2p_l164_eedf7b2887_1036)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1038 = local_t2p_l163_2b47db7f96_1029
                        value_1039 = _Cell(value_1038)
                        _stmt_stack[-1].append(value_1039)
                        value_1040 = local_t2p_l164_eedf7b2887_1036
                        value_1041 = _Cell(value_1040)
                        _stmt_stack[-1].append(value_1041)
                        value_1042 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1039, value_1041)
                        _stmt_stack[-1].append(value_1042)
                        local_t2p_l165_e9f40e69ab_1042 = value_1042
                        _roots.scopes[-1].append(local_t2p_l165_e9f40e69ab_1042)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1044 = local_t2p_l165_e9f40e69ab_1042
                    value_1045 = _Cell(value_1044)
                    _stmt_stack[-1].append(value_1045)
                    value_1046 = local_t2p_l163_2b47db7f96_1029
                    value_1047 = _Cell(value_1046)
                    _stmt_stack[-1].append(value_1047)
                    value_1048 = local_t2p_l164_eedf7b2887_1036
                    value_1049 = _Cell(value_1048)
                    _stmt_stack[-1].append(value_1049)
                    with _roots.heap.scope_context:
                        try:
                            value_1050 = local_t2p_l77_93acd82ba8_3.get()
                            value_1051 = _Cell(value_1050)
                            value_1052 = _Vector([value_1051], 1)
                            local_t2p_l166_17780fbaaa_1052 = _roots.bind(_Cell(value_1052))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1054 = _roots.keep(local_t2p_l166_17780fbaaa_1052)
                        value_1055 = value_1054
                    value_1056 = _Cell(value_1055)
                    _stmt_stack[-1].append(value_1056)
                    value_1057 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1045, value_1047, value_1049, value_1056)
                    _stmt_stack[-1].append(value_1057)
                    value_1058 = value_1057
                value_1059 = _Cell(value_1058)
                _stmt_stack[-1].append(value_1059)
                value_1060 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1025, value_1059)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1061 = local_t2p_l91_73f9084c56_73
                value_1062 = _Cell(value_1061)
                _stmt_stack[-1].append(value_1062)
                value_1063 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1062)
                _stmt_stack[-1].append(value_1063)
                value_1064 = _Cell(value_1063)
                _stmt_stack[-1].append(value_1064)
                value_1065 = _Cell("schema")
                _stmt_stack[-1].append(value_1065)
                value_1066 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1064, value_1065)
                _stmt_stack[-1].append(value_1066)
                raise _Return(value_1066)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1067 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1067)
                raise _Return(value_1067)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f90dcafe7a = False
def fn____npm_cache_packages_e149b34141797f1bdf_f90dcafe7a(state, local_t2p_l941_c4eb588b19_0, local_t2p_l942_ac09700e8a_1, local_t2p_l943_4bfd2f2df0_2, local_t2p_l944_216d3a158f_3, local_t2p_l945_8ae1cd3c16_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f90dcafe7a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f90dcafe7a, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f90dcafe7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f90dcafe7a = True
    with state._heap.frame(state, (local_t2p_l941_c4eb588b19_0, local_t2p_l942_ac09700e8a_1, local_t2p_l943_4bfd2f2df0_2, local_t2p_l944_216d3a158f_3, local_t2p_l945_8ae1cd3c16_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l945_8ae1cd3c16_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l941_c4eb588b19_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_7, value_11)
                value_13 = not (value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
                _stmt_stack[-1].append(value_15)
                _roots.operands[0].append(value_15)
                return value_15
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f048376cd8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f048376cd8(state, local_t2p_l963_56f6105e34_0, local_t2p_l964_7a71a6f838_1, local_t2p_l965_1be1a4cd78_2, local_t2p_l966_8e3c83d514_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f048376cd8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f048376cd8, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f048376cd8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f048376cd8 = True
    with state._heap.frame(state, (local_t2p_l963_56f6105e34_0, local_t2p_l964_7a71a6f838_1, local_t2p_l965_1be1a4cd78_2, local_t2p_l966_8e3c83d514_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l966_8e3c83d514_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_6)
                value_8 = not (value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4d03c354c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4d03c354c3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4d03c354c3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d03c354c3, unit_1cd8e40752bf
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d03c354c3:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d03c354c3 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_bb443b67f4.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
