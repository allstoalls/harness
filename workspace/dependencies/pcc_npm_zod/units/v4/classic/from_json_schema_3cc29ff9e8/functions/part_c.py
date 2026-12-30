# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_bf24811ae5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bf24811ae5(state, local_t2p_l942_ac09700e8a_0, local_t2p_l943_4bfd2f2df0_1, local_t2p_l944_216d3a158f_2, local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bf24811ae5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf24811ae5, unit_168f5efb5441, unit_232313f05355, unit_27fa1200fdb8, unit_2b3d16df7014, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7295bc8043cf, unit_73e301235121, unit_7b3fe7ddb961, unit_84a57eab5fce, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a30dd35574e2, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e027055a89dc, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf24811ae5:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_4 as unit_168f5efb5441
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.classic import from_json_schema_3cc29ff9e8 as unit_2b3d16df7014
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_f as unit_7295bc8043cf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_d as unit_84a57eab5fce
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_e as unit_a30dd35574e2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_1 as unit_e027055a89dc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf24811ae5 = True
    with state._heap.frame(state, (local_t2p_l942_ac09700e8a_0, local_t2p_l943_4bfd2f2df0_1, local_t2p_l944_216d3a158f_2, local_t2p_l945_8ae1cd3c16_3, local_t2p_l946_98d75d0a2a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("baseSchema")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l947_dfaeb78d22_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("hasExplicitType")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l948_6a49b6293e_12 = value_12
                _roots.scopes[-1].append(local_t2p_l948_6a49b6293e_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("extraMeta")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l949_8b2ab5495f_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("coreMetadataKeys")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l950_7de07bd2bf_20 = value_20
                _roots.scopes[-1].append(local_t2p_l950_7de07bd2bf_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = _Cell("contentMetadataKeys")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l951_11288e5c97_24 = value_24
                _roots.scopes[-1].append(local_t2p_l951_11288e5c97_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l945_8ae1cd3c16_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_27)
                value_29 = value_28
                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = "boolean"
                value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_31, value_34)
                value_36 = value_35
                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_38)
                if value_39:
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l945_8ae1cd3c16_3.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_41)
                        if value_42:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_44 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell("z")
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_45, value_46)
                                    _stmt_stack[-1].append(value_47)
                                    local_t2p_l952_472874aa9d_47 = value_47
                                    _roots.scopes[-1].append(local_t2p_l952_472874aa9d_47)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l952_472874aa9d_47
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = "any"
                                    value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    local_t2p_l953_200146000a_54 = value_54
                                    _roots.scopes[-1].append(local_t2p_l953_200146000a_54)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_56 = local_t2p_l952_472874aa9d_47
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = local_t2p_l953_200146000a_54
                                    value_59 = _Cell(value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                                    _stmt_stack[-1].append(value_60)
                                    local_t2p_l954_f29885f9c6_60 = value_60
                                    _roots.scopes[-1].append(local_t2p_l954_f29885f9c6_60)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_62 = local_t2p_l954_f29885f9c6_60
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = local_t2p_l952_472874aa9d_47
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = local_t2p_l953_200146000a_54
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                with _roots.heap.scope_context:
                                    try:
                                        value_68 = _Vector([], 0)
                                        local_t2p_l955_ed4038ec66_68 = _roots.bind(_Cell(value_68))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_70 = _roots.keep(local_t2p_l955_ed4038ec66_68)
                                    value_71 = value_70
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = value_73
                            value_43 = value_74
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_75 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588.get()
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell("z")
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_76, value_77)
                                    _stmt_stack[-1].append(value_78)
                                    local_t2p_l956_b36f784e82_78 = value_78
                                    _roots.scopes[-1].append(local_t2p_l956_b36f784e82_78)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_80 = local_t2p_l956_b36f784e82_78
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = "never"
                                    value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_81, value_84)
                                    _stmt_stack[-1].append(value_85)
                                    local_t2p_l957_c869e195b8_85 = value_85
                                    _roots.scopes[-1].append(local_t2p_l957_c869e195b8_85)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_87 = local_t2p_l956_b36f784e82_78
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = local_t2p_l957_c869e195b8_85
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_88, value_90)
                                    _stmt_stack[-1].append(value_91)
                                    local_t2p_l958_98f1915cd5_91 = value_91
                                    _roots.scopes[-1].append(local_t2p_l958_98f1915cd5_91)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_93 = local_t2p_l958_98f1915cd5_91
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = local_t2p_l956_b36f784e82_78
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = local_t2p_l957_c869e195b8_85
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                with _roots.heap.scope_context:
                                    try:
                                        value_99 = _Vector([], 0)
                                        local_t2p_l959_2bb5b029e5_99 = _roots.bind(_Cell(value_99))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_101 = _roots.keep(local_t2p_l959_2bb5b029e5_99)
                                    value_102 = value_101
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_94, value_96, value_98, value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = value_104
                            value_43 = value_105
                        raise _Return(value_43)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_106 = local_t2p_l947_dfaeb78d22_8.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:12322")
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("convertBaseSchema")
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(2.0)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell("function convertBaseSchema(schema, ctx) {\n    // Handle unsupported features\n    if (schema.not !== undefined) {\n        // Special case: { not: {} } represents never\n        if (typeof schema.not === \"object\" && Object.keys(schema.not).length === 0) {\n            return z.never();\n        }\n        throw new Error(\"not is not supported in Zod (except { not: {} } for never)\");\n    }\n    if (schema.unevaluatedItems !== undefined) {\n        throw new Error(\"unevaluatedItems is not supported\");\n    }\n    if (schema.unevaluatedProperties !== undefined) {\n        throw new Error(\"unevaluatedProperties is not supported\");\n    }\n    if (schema.if !== undefined || schema.then !== undefined || schema.else !== undefined) {\n        throw new Error(\"Conditional schemas (if/then/else) are not supported\");\n    }\n    if (schema.dependentSchemas !== undefined || schema.dependentRequired !== undefined) {\n        throw new Error(\"dependentSchemas and dependentRequired are not supported\");\n    }\n    // Handle $ref\n    if (schema.$ref) {\n        const refPath = schema.$ref;\n        if (ctx.refs.has(refPath)) {\n            return ctx.refs.get(refPath);\n        }\n        if (ctx.processing.has(refPath)) {\n            // Circular reference - use lazy\n            return z.lazy(() => {\n                if (!ctx.refs.has(refPath)) {\n                    throw new Error(`Circular reference not resolved: ${refPath}`);\n                }\n                return ctx.refs.get(refPath);\n            });\n        }\n        ctx.processing.add(refPath);\n        const resolved = resolveRef(refPath, ctx);\n        const zodSchema = convertSchema(resolved, ctx);\n        ctx.refs.set(refPath, zodSchema);\n        ctx.processing.delete(refPath);\n        return zodSchema;\n    }\n    // Handle enum\n    if (schema.enum !== undefined) {\n        const enumValues = schema.enum;\n        // Special case: OpenAPI 3.0 null representation { type: \"string\", nullable: true, enum: [null] }\n        if (ctx.version === \"openapi-3.0\" &&\n            schema.nullable === true &&\n            enumValues.length === 1 &&\n            enumValues[0] === null) {\n            return z.null();\n        }\n        if (enumValues.length === 0) {\n            return z.never();\n        }\n        if (enumValues.length === 1) {\n            return z.literal(enumValues[0]);\n        }\n        // Check if all values are strings\n        if (enumValues.every((v) => typeof v === \"string\")) {\n            return z.enum(enumValues);\n        }\n        // Mixed types - use union of literals\n        const literalSchemas = enumValues.map((v) => z.literal(v));\n        if (literalSchemas.length < 2) {\n            return literalSchemas[0];\n        }\n        return z.union([literalSchemas[0], literalSchemas[1], ...literalSchemas.slice(2)]);\n    }\n    // Handle const\n    if (schema.const !== undefined) {\n        return z.literal(schema.const);\n    }\n    // Handle type\n    const type = schema.type;\n    if (Array.isArray(type)) {\n        // Expand type array into anyOf union\n        const typeSchemas = type.map((t) => {\n            const typeSchema = { ...schema, type: t };\n            return convertBaseSchema(typeSchema, ctx);\n        });\n        if (typeSchemas.length === 0) {\n            return z.never();\n        }\n        if (typeSchemas.length === 1) {\n            return typeSchemas[0];\n        }\n        return z.union(typeSchemas);\n    }\n    if (!type) {\n        // No type specified - empty schema (any)\n        return z.any();\n    }\n    let zodSchema;\n    switch (type) {\n        case \"string\": {\n            let stringSchema = z.string();\n            // Apply format using .check() with Zod format functions\n            if (schema.format) {\n                const format = schema.format;\n                // Map common formats to Zod check functions\n                if (format === \"email\") {\n                    stringSchema = stringSchema.check(z.email());\n                }\n                else if (format === \"uri\" || format === \"uri-reference\") {\n                    stringSchema = stringSchema.check(z.url());\n                }\n                else if (format === \"uuid\" || format === \"guid\") {\n                    stringSchema = stringSchema.check(z.uuid());\n                }\n                else if (format === \"date-time\") {\n                    stringSchema = stringSchema.check(z.iso.datetime({ offset: true }));\n                }\n                else if (format === \"date\") {\n                    stringSchema = stringSchema.check(z.iso.date());\n                }\n                else if (format === \"time\") {\n                    stringSchema = stringSchema.check(z.regex(fullTime));\n                }\n                else if (format === \"duration\") {\n                    stringSchema = stringSchema.check(z.iso.duration());\n                }\n                else if (format === \"hostname\") {\n                    stringSchema = stringSchema.check(z.hostname());\n                }\n                else if (format === \"ipv4\") {\n                    stringSchema = stringSchema.check(z.ipv4());\n                }\n                else if (format === \"ipv6\") {\n                    stringSchema = stringSchema.check(z.ipv6());\n                }\n                else if (format === \"mac\") {\n                    stringSchema = stringSchema.check(z.mac());\n                }\n                else if (format === \"cidr\") {\n                    stringSchema = stringSchema.check(z.cidrv4());\n                }\n                else if (format === \"cidr-v6\") {\n                    stringSchema = stringSchema.check(z.cidrv6());\n                }\n                else if (format === \"base64\") {\n                    stringSchema = stringSchema.check(z.base64());\n                }\n                else if (format === \"base64url\") {\n                    stringSchema = stringSchema.check(z.base64url());\n                }\n                else if (format === \"e164\") {\n                    stringSchema = stringSchema.check(z.e164());\n                }\n                else if (format === \"credit_card\") {\n                    stringSchema = stringSchema.check(z.creditCard());\n                }\n                else if (format === \"iban\") {\n                    stringSchema = stringSchema.check(z.iban());\n                }\n                else if (format === \"jwt\") {\n                    stringSchema = stringSchema.check(z.jwt());\n                }\n                else if (format === \"emoji\") {\n                    stringSchema = stringSchema.check(z.emoji());\n                }\n                else if (format === \"nanoid\") {\n                    stringSchema = stringSchema.check(z.nanoid());\n                }\n                else if (format === \"cuid\") {\n                    stringSchema = stringSchema.check(z.cuid());\n                }\n                else if (format === \"cuid2\") {\n                    stringSchema = stringSchema.check(z.cuid2());\n                }\n                else if (format === \"ulid\") {\n                    stringSchema = stringSchema.check(z.ulid());\n                }\n                else if (format === \"xid\") {\n                    stringSchema = stringSchema.check(z.xid());\n                }\n                else if (format === \"ksuid\") {\n                    stringSchema = stringSchema.check(z.ksuid());\n                }\n                // Note: json-string format is not currently supported by Zod\n                // Custom formats are ignored - keep as plain string\n            }\n            // Apply constraints\n            if (typeof schema.minLength === \"number\") {\n                stringSchema = stringSchema.min(schema.minLength);\n            }\n            if (typeof schema.maxLength === \"number\") {\n                stringSchema = stringSchema.max(schema.maxLength);\n            }\n            if (schema.pattern) {\n                // JSON Schema patterns are not implicitly anchored (match anywhere in string)\n                stringSchema = stringSchema.regex(new RegExp(schema.pattern));\n            }\n            zodSchema = stringSchema;\n            break;\n        }\n        case \"number\":\n        case \"integer\": {\n            let numberSchema = type === \"integer\" ? z.number().int() : z.number();\n            // Apply constraints\n            // In draft-04, `exclusiveMinimum: true` makes the sibling `minimum` exclusive rather than an independent bound, so the inclusive `.min()` is skipped; emitting it too would be dominated by the exclusive check and report a second, weaker issue.\n            if (typeof schema.minimum === \"number\" && schema.exclusiveMinimum !== true) {\n                numberSchema = numberSchema.min(schema.minimum);\n            }\n            if (typeof schema.maximum === \"number\" && schema.exclusiveMaximum !== true) {\n                numberSchema = numberSchema.max(schema.maximum);\n            }\n            if (typeof schema.exclusiveMinimum === \"number\") {\n                numberSchema = numberSchema.gt(schema.exclusiveMinimum);\n            }\n            else if (schema.exclusiveMinimum === true && typeof schema.minimum === \"number\") {\n                numberSchema = numberSchema.gt(schema.minimum);\n            }\n            if (typeof schema.exclusiveMaximum === \"number\") {\n                numberSchema = numberSchema.lt(schema.exclusiveMaximum);\n            }\n            else if (schema.exclusiveMaximum === true && typeof schema.maximum === \"number\") {\n                numberSchema = numberSchema.lt(schema.maximum);\n            }\n            if (typeof schema.multipleOf === \"number\") {\n                numberSchema = numberSchema.multipleOf(schema.multipleOf);\n            }\n            zodSchema = numberSchema;\n            break;\n        }\n        case \"boolean\": {\n            zodSchema = z.boolean();\n            break;\n        }\n        case \"null\": {\n            zodSchema = z.null();\n            break;\n        }\n        case \"object\": {\n            const shape = {};\n            const properties = schema.properties || {};\n            const requiredSet = new Set(schema.required || []);\n            const additionalSchema = typeof schema.additionalProperties === \"object\"\n                ? convertSchema(schema.additionalProperties, ctx)\n                : undefined;\n            // Convert properties - mark optional ones\n            for (const [key, propSchema] of Object.entries(properties)) {\n                const propZodSchema = convertSchema(propSchema, ctx);\n                // If not in required array, make it optional. assignProp so a __proto__ key becomes an own property instead of hitting the inherited setter\n                assignProp(shape, key, requiredSet.has(key) ? propZodSchema : propZodSchema.optional());\n            }\n            // Handle patternProperties\n            if (schema.patternProperties) {\n                // patternProperties: keys matching pattern must satisfy corresponding schema. Use loose records so non-matching keys pass through\n                const patternProps = schema.patternProperties;\n                const patternKeys = Object.keys(patternProps);\n                const looseRecords = [];\n                for (const pattern of patternKeys) {\n                    const patternValue = convertSchema(patternProps[pattern], ctx);\n                    const keySchema = z.string().regex(new RegExp(pattern));\n                    looseRecords.push(z.looseRecord(keySchema, patternValue));\n                }\n                // Build intersection: object schema + all pattern property records\n                const schemasToIntersect = [];\n                if (Object.keys(shape).length > 0) {\n                    // Use passthrough so patternProperties can validate additional keys\n                    schemasToIntersect.push(z.object(shape).passthrough());\n                }\n                schemasToIntersect.push(...looseRecords);\n                if (schemasToIntersect.length === 0) {\n                    zodSchema = z.object({}).passthrough();\n                }\n                else if (schemasToIntersect.length === 1) {\n                    zodSchema = schemasToIntersect[0];\n                }\n                else {\n                    // Chain intersections: (A & B) & C & D ...\n                    let result = z.intersection(schemasToIntersect[0], schemasToIntersect[1]);\n                    for (let i = 2; i < schemasToIntersect.length; i++) {\n                        result = z.intersection(result, schemasToIntersect[i]);\n                    }\n                    zodSchema = result;\n                }\n                // When additionalProperties is false, reject keys that are neither defined in properties nor matched by any patternProperty.\n                if (schema.additionalProperties === false) {\n                    const propertyKeys = Object.keys(shape);\n                    const patterns = patternKeys.map((p) => new RegExp(p));\n                    const basePatternSchema = zodSchema;\n                    zodSchema = zodSchema.check((payload) => {\n                        if (!isPlainObject(payload.value))\n                            return;\n                        const unrecognized = [];\n                        for (const key of Object.keys(payload.value)) {\n                            if (propertyKeys.includes(key))\n                                continue;\n                            if (patterns.some((regex) => regex.test(key)))\n                                continue;\n                            unrecognized.push(key);\n                        }\n                        if (unrecognized.length) {\n                            payload.issues.push({\n                                code: \"unrecognized_keys\",\n                                keys: unrecognized,\n                                input: payload.value,\n                                inst: basePatternSchema,\n                            });\n                        }\n                    });\n                }\n            }\n            else {\n                // Handle additionalProperties. In JSON Schema, additionalProperties defaults to true (allow any extra properties). In Zod, objects strip unknown keys by default, so we need to handle this explicitly\n                const objectSchema = z.object(shape);\n                if (schema.additionalProperties === false) {\n                    // Strict mode - no extra properties allowed\n                    zodSchema = objectSchema.strict();\n                }\n                else if (additionalSchema) {\n                    // Extra properties must match the specified schema\n                    zodSchema = objectSchema.catchall(additionalSchema);\n                }\n                else {\n                    // additionalProperties is true or undefined - allow any extra properties (passthrough)\n                    zodSchema = objectSchema.passthrough();\n                }\n            }\n            // propertyNames constrains key *names* only, and says nothing about which keys are required or how their values validate. Layering it on top of the result keeps properties/patternProperties/additionalProperties composing underneath. `true` allows every name, so it needs no guard.\n            const hasKeyGuard = schema.propertyNames !== undefined && schema.propertyNames !== true;\n            const minProperties = typeof schema.minProperties === \"number\" ? schema.minProperties : undefined;\n            const maxProperties = typeof schema.maxProperties === \"number\" ? schema.maxProperties : undefined;\n            if (hasKeyGuard || minProperties !== undefined || maxProperties !== undefined) {\n                let keySchema;\n                if (hasKeyGuard) {\n                    // Keys are always strings, so a propertyNames subschema that omits `type` still constrains them — without this it would convert to z.any().\n                    const keyJSONSchema = typeof schema.propertyNames === \"object\" && schema.propertyNames.type === undefined\n                        ? { type: \"string\", ...schema.propertyNames }\n                        : schema.propertyNames;\n                    keySchema = convertSchema(keyJSONSchema, ctx);\n                }\n                zodSchema = checkObjectGuards(zodSchema, { keySchema, minProperties, maxProperties });\n            }\n            break;\n        }\n        case \"array\": {\n            // Check if this is a tuple (prefixItems or items as array)\n            const prefixItems = schema.prefixItems;\n            const items = schema.items;\n            if (prefixItems && Array.isArray(prefixItems)) {\n                // Tuple with prefixItems (draft-2020-12)\n                const minItems = typeof schema.minItems === \"number\" ? schema.minItems : 0;\n                const tupleItems = prefixItems.map((item) => convertSchema(item, ctx));\n                const positionalItems = applyMinItems(tupleItems, minItems);\n                const rest = !Array.isArray(items) ? getTupleRest(items, ctx) : undefined;\n                const tupleSchema = z.tuple(positionalItems);\n                zodSchema = rest ? tupleSchema.rest(rest) : tupleSchema;\n                // Apply minItems/maxItems constraints to tuples\n                if (typeof schema.minItems === \"number\") {\n                    zodSchema = zodSchema.check(z.minLength(schema.minItems));\n                }\n                if (typeof schema.maxItems === \"number\") {\n                    zodSchema = zodSchema.check(z.maxLength(schema.maxItems));\n                }\n            }\n            else if (Array.isArray(items)) {\n                // Tuple with items array (draft-7)\n                const minItems = typeof schema.minItems === \"number\" ? schema.minItems : 0;\n                const tupleItems = items.map((item) => convertSchema(item, ctx));\n                const positionalItems = applyMinItems(tupleItems, minItems);\n                const rest = getTupleRest(schema.additionalItems, ctx);\n                const tupleSchema = z.tuple(positionalItems);\n                zodSchema = rest ? tupleSchema.rest(rest) : tupleSchema;\n                // Apply minItems/maxItems constraints to tuples\n                if (typeof schema.minItems === \"number\") {\n                    zodSchema = zodSchema.check(z.minLength(schema.minItems));\n                }\n                if (typeof schema.maxItems === \"number\") {\n                    zodSchema = zodSchema.check(z.maxLength(schema.maxItems));\n                }\n            }\n            else if (items !== undefined) {\n                // Regular array\n                const element = convertSchema(items, ctx);\n                let arraySchema = z.array(element);\n                // Apply constraints\n                if (typeof schema.minItems === \"number\") {\n                    arraySchema = arraySchema.min(schema.minItems);\n                }\n                if (typeof schema.maxItems === \"number\") {\n                    arraySchema = arraySchema.max(schema.maxItems);\n                }\n                zodSchema = arraySchema;\n            }\n            else {\n                // No items specified - array of any\n                zodSchema = z.array(z.any());\n            }\n            // minContains/maxContains only constrain anything when `contains` itself is present\n            if (schema.uniqueItems === true || schema.contains !== undefined) {\n                zodSchema = checkArrayGuards(zodSchema, {\n                    uniqueItems: schema.uniqueItems === true,\n                    containsSchema: schema.contains !== undefined ? convertSchema(schema.contains, ctx) : undefined,\n                    minContains: typeof schema.minContains === \"number\" ? schema.minContains : undefined,\n                    maxContains: typeof schema.maxContains === \"number\" ? schema.maxContains : undefined,\n                });\n            }\n            break;\n        }\n        default:\n            throw new Error(`Unsupported type: ${type}`);\n    }\n    return zodSchema;\n}")
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(True)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(True)
                _stmt_stack[-1].append(value_113)
                def value_114():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_168f5efb5441.fn____npm_cache_packages_e149b34141797f1bdf_2f805a52c3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_114()
                    return _Function(unit_168f5efb5441.fn____npm_cache_packages_e149b34141797f1bdf_2f805a52c3, invoke, clone, state._function_code(unit_168f5efb5441.fn____npm_cache_packages_e149b34141797f1bdf_2f805a52c3), (state, ))
                value_115 = _roots.keep(value_114())
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_108, value_109, value_110, value_111, value_112, value_113, value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_119)
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                with _roots.heap.scope_context:
                    try:
                        value_121 = local_t2p_l945_8ae1cd3c16_3.get()
                        value_122 = _Cell(value_121)
                        value_123 = local_t2p_l946_98d75d0a2a_4.get()
                        value_124 = _Cell(value_123)
                        value_125 = _Vector([value_122, value_124], 2)
                        local_t2p_l960_822107ecc4_125 = _roots.bind(_Cell(value_125))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_127 = _roots.keep(local_t2p_l960_822107ecc4_125)
                    value_128 = value_127
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell("convertBaseSchema")
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(True)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_118, value_120, value_129, value_130, value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_107, value_133)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_135 = local_t2p_l948_6a49b6293e_12
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_137 = local_t2p_l945_8ae1cd3c16_3.get()
                        _stmt_stack[-1].append(value_137)
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell("type")
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_138, value_139)
                        _stmt_stack[-1].append(value_140)
                        local_t2p_l961_2d46d8b4ae_140 = _roots.bind(_Cell(value_140))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_142 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_142:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_143 = local_t2p_l961_2d46d8b4ae_140.get()
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _Cell(value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_144)
                                    value_146 = not (value_145)
                                    if value_146:
                                        def value_147():
                                            with _roots.heap.statement_context:
                                                value_148 = local_t2p_l945_8ae1cd3c16_3.get()
                                                _stmt_stack[-1].append(value_148)
                                                value_149 = _Cell(value_148)
                                                _stmt_stack[-1].append(value_149)
                                                value_150 = _Cell("enum")
                                                _stmt_stack[-1].append(value_150)
                                                value_151 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_149, value_150)
                                                _stmt_stack[-1].append(value_151)
                                                value_152 = _Cell(value_151)
                                                _stmt_stack[-1].append(value_152)
                                                value_153 = _Cell("undefined")
                                                _stmt_stack[-1].append(value_153)
                                                value_154 = _Cell(True)
                                                _stmt_stack[-1].append(value_154)
                                                value_155 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_153, value_154)
                                                _stmt_stack[-1].append(value_155)
                                                value_156 = _Cell(value_155)
                                                _stmt_stack[-1].append(value_156)
                                                value_157 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_152, value_156)
                                                value_158 = not (value_157)
                                                value_159 = value_158
                                                value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_159,))
                                                _stmt_stack[-1].append(value_160)
                                                local_t2p_l961_2d46d8b4ae_140.value = value_160
                                        value_147()
                                    else:
                                        def value_161():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_161()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_162 = local_t2p_l961_2d46d8b4ae_140.get()
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = _Cell(value_162)
                                    _stmt_stack[-1].append(value_163)
                                    value_164 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_163)
                                    value_165 = not (value_164)
                                    if value_165:
                                        def value_166():
                                            with _roots.heap.statement_context:
                                                value_167 = local_t2p_l945_8ae1cd3c16_3.get()
                                                _stmt_stack[-1].append(value_167)
                                                value_168 = _Cell(value_167)
                                                _stmt_stack[-1].append(value_168)
                                                value_169 = _Cell("const")
                                                _stmt_stack[-1].append(value_169)
                                                value_170 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_168, value_169)
                                                _stmt_stack[-1].append(value_170)
                                                value_171 = _Cell(value_170)
                                                _stmt_stack[-1].append(value_171)
                                                value_172 = _Cell("undefined")
                                                _stmt_stack[-1].append(value_172)
                                                value_173 = _Cell(True)
                                                _stmt_stack[-1].append(value_173)
                                                value_174 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_172, value_173)
                                                _stmt_stack[-1].append(value_174)
                                                value_175 = _Cell(value_174)
                                                _stmt_stack[-1].append(value_175)
                                                value_176 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_171, value_175)
                                                value_177 = not (value_176)
                                                value_178 = value_177
                                                value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_178,))
                                                _stmt_stack[-1].append(value_179)
                                                local_t2p_l961_2d46d8b4ae_140.value = value_179
                                        value_166()
                                    else:
                                        def value_180():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_180()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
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
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_181 = local_t2p_l961_2d46d8b4ae_140.get()
                    _stmt_stack[-1].append(value_181)
                    value_182 = value_181
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_136, value_183)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_185 = local_t2p_l945_8ae1cd3c16_3.get()
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = _Cell("anyOf")
                        _stmt_stack[-1].append(value_187)
                        value_188 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_186, value_187)
                        _stmt_stack[-1].append(value_188)
                        local_t2p_l962_0bd80b9ec5_188 = value_188
                        _roots.scopes[-1].append(local_t2p_l962_0bd80b9ec5_188)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_190 = local_t2p_l962_0bd80b9ec5_188
                    value_191 = _Cell(value_190)
                    _stmt_stack[-1].append(value_191)
                    value_192 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_191)
                    if value_192:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_194 = _Cell("Array")
                                _stmt_stack[-1].append(value_194)
                                value_195 = _Cell(True)
                                _stmt_stack[-1].append(value_195)
                                value_196 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_194, value_195)
                                _stmt_stack[-1].append(value_196)
                                local_t2p_l963_56f6105e34_196 = value_196
                                _roots.scopes[-1].append(local_t2p_l963_56f6105e34_196)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_198 = local_t2p_l963_56f6105e34_196
                                value_199 = _Cell(value_198)
                                _stmt_stack[-1].append(value_199)
                                value_200 = "isArray"
                                value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
                                _stmt_stack[-1].append(value_201)
                                value_202 = _Cell(value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_199, value_202)
                                _stmt_stack[-1].append(value_203)
                                local_t2p_l964_7a71a6f838_203 = value_203
                                _roots.scopes[-1].append(local_t2p_l964_7a71a6f838_203)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_205 = local_t2p_l963_56f6105e34_196
                                value_206 = _Cell(value_205)
                                _stmt_stack[-1].append(value_206)
                                value_207 = local_t2p_l964_7a71a6f838_203
                                value_208 = _Cell(value_207)
                                _stmt_stack[-1].append(value_208)
                                value_209 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_206, value_208)
                                _stmt_stack[-1].append(value_209)
                                local_t2p_l965_1be1a4cd78_209 = value_209
                                _roots.scopes[-1].append(local_t2p_l965_1be1a4cd78_209)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_211 = local_t2p_l965_1be1a4cd78_209
                            value_212 = _Cell(value_211)
                            _stmt_stack[-1].append(value_212)
                            value_213 = local_t2p_l963_56f6105e34_196
                            value_214 = _Cell(value_213)
                            _stmt_stack[-1].append(value_214)
                            value_215 = local_t2p_l964_7a71a6f838_203
                            value_216 = _Cell(value_215)
                            _stmt_stack[-1].append(value_216)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_217 = local_t2p_l945_8ae1cd3c16_3.get()
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = _Cell(value_217)
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = _Cell("anyOf")
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_218, value_219)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _Cell(value_220)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = _roots.keep(_Vector([value_221], 1))
                                    local_t2p_l966_8e3c83d514_222 = _roots.bind(_Cell(value_222))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_224 = _roots.keep(local_t2p_l966_8e3c83d514_222)
                                value_225 = value_224
                            value_226 = _Cell(value_225)
                            _stmt_stack[-1].append(value_226)
                            value_227 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_212, value_214, value_216, value_226)
                            _stmt_stack[-1].append(value_227)
                            value_228 = value_227
                        value_193 = value_228
                    else:
                        value_229 = local_t2p_l962_0bd80b9ec5_188
                        value_193 = value_229
                    value_230 = _roots.keep(value_193)
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_231)
                if value_232:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_233 = _Cell("options")
                            _stmt_stack[-1].append(value_233)
                            value_234 = _Cell(False)
                            _stmt_stack[-1].append(value_234)
                            value_235 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_233, value_234)
                            _stmt_stack[-1].append(value_235)
                            local_t2p_l967_d5ebaad8cd_235 = value_235
                            _roots.scopes[-1].append(local_t2p_l967_d5ebaad8cd_235)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_237 = _Cell("anyOfUnion")
                            _stmt_stack[-1].append(value_237)
                            value_238 = _Cell(False)
                            _stmt_stack[-1].append(value_238)
                            value_239 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_237, value_238)
                            _stmt_stack[-1].append(value_239)
                            local_t2p_l968_65a52202e9_239 = _roots.bind(_Cell(value_239))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_241 = local_t2p_l967_d5ebaad8cd_235
                            value_242 = _Cell(value_241)
                            _stmt_stack[-1].append(value_242)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_243 = local_t2p_l945_8ae1cd3c16_3.get()
                                    _stmt_stack[-1].append(value_243)
                                    value_244 = _Cell(value_243)
                                    _stmt_stack[-1].append(value_244)
                                    value_245 = _Cell("anyOf")
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_244, value_245)
                                    _stmt_stack[-1].append(value_246)
                                    local_t2p_l969_1e297a988f_246 = value_246
                                    _roots.scopes[-1].append(local_t2p_l969_1e297a988f_246)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_248 = local_t2p_l969_1e297a988f_246
                                    value_249 = _Cell(value_248)
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = "map"
                                    value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_250,))
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = _Cell(value_251)
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_249, value_252)
                                    _stmt_stack[-1].append(value_253)
                                    local_t2p_l970_28eefd140d_253 = value_253
                                    _roots.scopes[-1].append(local_t2p_l970_28eefd140d_253)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_255 = local_t2p_l969_1e297a988f_246
                                    value_256 = _Cell(value_255)
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = local_t2p_l970_28eefd140d_253
                                    value_258 = _Cell(value_257)
                                    _stmt_stack[-1].append(value_258)
                                    value_259 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_256, value_258)
                                    _stmt_stack[-1].append(value_259)
                                    local_t2p_l971_7d5ffef7e2_259 = value_259
                                    _roots.scopes[-1].append(local_t2p_l971_7d5ffef7e2_259)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_261 = local_t2p_l971_7d5ffef7e2_259
                                value_262 = _Cell(value_261)
                                _stmt_stack[-1].append(value_262)
                                value_263 = local_t2p_l969_1e297a988f_246
                                value_264 = _Cell(value_263)
                                _stmt_stack[-1].append(value_264)
                                value_265 = local_t2p_l970_28eefd140d_253
                                value_266 = _Cell(value_265)
                                _stmt_stack[-1].append(value_266)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_267 = _Cell("")
                                        _stmt_stack[-1].append(value_267)
                                        value_268 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_268)
                                        value_269 = _Cell("(s) => convertSchema(s, ctx)")
                                        _stmt_stack[-1].append(value_269)
                                        value_270 = _Cell(False)
                                        _stmt_stack[-1].append(value_270)
                                        value_271 = _Cell(True)
                                        _stmt_stack[-1].append(value_271)
                                        value_272 = local_t2p_l946_98d75d0a2a_4.get()
                                        _stmt_stack[-1].append(value_272)
                                        value_273 = _Cell(value_272)
                                        _stmt_stack[-1].append(value_273)
                                        def value_274(capture0):
                                            def invoke(argument1, argument2, argument3, argument4):
                                                return unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_77cef8c982(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_275 = capture0.get()
                                                value_276 = _storage._copy_e18b50ad06c684(value_275, True)
                                                value_277 = _Cell(value_276)
                                                return value_274(value_277)
                                            return _Function(unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_77cef8c982, invoke, clone, state._function_code(unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_77cef8c982), (state, capture0,))
                                        value_278 = _roots.keep(value_274(value_273))
                                        value_279 = _Cell(value_278)
                                        _stmt_stack[-1].append(value_279)
                                        value_280 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_267, value_268, value_269, value_270, value_271, value_279)
                                        _stmt_stack[-1].append(value_280)
                                        value_281 = _Cell(value_280)
                                        _stmt_stack[-1].append(value_281)
                                        value_282 = _roots.keep(_Vector([value_281], 1))
                                        local_t2p_l972_aad8dd7193_282 = _roots.bind(_Cell(value_282))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_284 = _roots.keep(local_t2p_l972_aad8dd7193_282)
                                    value_285 = value_284
                                value_286 = _Cell(value_285)
                                _stmt_stack[-1].append(value_286)
                                value_287 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_262, value_264, value_266, value_286)
                                _stmt_stack[-1].append(value_287)
                                value_288 = value_287
                            value_289 = _Cell(value_288)
                            _stmt_stack[-1].append(value_289)
                            value_290 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_242, value_289)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_291 = local_t2p_l968_65a52202e9_239.get()
                            _stmt_stack[-1].append(value_291)
                            value_292 = _Cell(value_291)
                            _stmt_stack[-1].append(value_292)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_293 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588.get()
                                    _stmt_stack[-1].append(value_293)
                                    value_294 = _Cell(value_293)
                                    _stmt_stack[-1].append(value_294)
                                    value_295 = _Cell("z")
                                    _stmt_stack[-1].append(value_295)
                                    value_296 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_294, value_295)
                                    _stmt_stack[-1].append(value_296)
                                    local_t2p_l973_88efa1536a_296 = value_296
                                    _roots.scopes[-1].append(local_t2p_l973_88efa1536a_296)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_298 = local_t2p_l973_88efa1536a_296
                                    value_299 = _Cell(value_298)
                                    _stmt_stack[-1].append(value_299)
                                    value_300 = "union"
                                    value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_300,))
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = _Cell(value_301)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_299, value_302)
                                    _stmt_stack[-1].append(value_303)
                                    local_t2p_l974_6c445a6902_303 = value_303
                                    _roots.scopes[-1].append(local_t2p_l974_6c445a6902_303)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_305 = local_t2p_l973_88efa1536a_296
                                    value_306 = _Cell(value_305)
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = local_t2p_l974_6c445a6902_303
                                    value_308 = _Cell(value_307)
                                    _stmt_stack[-1].append(value_308)
                                    value_309 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_306, value_308)
                                    _stmt_stack[-1].append(value_309)
                                    local_t2p_l975_343ca477a0_309 = value_309
                                    _roots.scopes[-1].append(local_t2p_l975_343ca477a0_309)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_311 = local_t2p_l975_343ca477a0_309
                                value_312 = _Cell(value_311)
                                _stmt_stack[-1].append(value_312)
                                value_313 = local_t2p_l973_88efa1536a_296
                                value_314 = _Cell(value_313)
                                _stmt_stack[-1].append(value_314)
                                value_315 = local_t2p_l974_6c445a6902_303
                                value_316 = _Cell(value_315)
                                _stmt_stack[-1].append(value_316)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_317 = local_t2p_l967_d5ebaad8cd_235
                                        value_318 = _Cell(value_317)
                                        _stmt_stack[-1].append(value_318)
                                        value_319 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_318)
                                        _stmt_stack[-1].append(value_319)
                                        value_320 = _Cell(value_319)
                                        _stmt_stack[-1].append(value_320)
                                        value_321 = _roots.keep(_Vector([value_320], 1))
                                        local_t2p_l976_f1addb610b_321 = _roots.bind(_Cell(value_321))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_323 = _roots.keep(local_t2p_l976_f1addb610b_321)
                                    value_324 = value_323
                                value_325 = _Cell(value_324)
                                _stmt_stack[-1].append(value_325)
                                value_326 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_312, value_314, value_316, value_325)
                                _stmt_stack[-1].append(value_326)
                                value_327 = value_326
                            value_328 = _Cell(value_327)
                            _stmt_stack[-1].append(value_328)
                            value_329 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_292, value_328)
                        except (_Return, _Thrown) as _stmt_error:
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
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_330 = local_t2p_l948_6a49b6293e_12
                                        value_331 = _Cell(value_330)
                                        _stmt_stack[-1].append(value_331)
                                        value_332 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_331)
                                        _stmt_stack[-1].append(value_332)
                                        value_333 = _Cell(value_332)
                                        _stmt_stack[-1].append(value_333)
                                        value_334 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_333)
                                        if value_334:
                                            def value_336():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_337 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588.get()
                                                        _stmt_stack[-1].append(value_337)
                                                        value_338 = _Cell(value_337)
                                                        _stmt_stack[-1].append(value_338)
                                                        value_339 = _Cell("z")
                                                        _stmt_stack[-1].append(value_339)
                                                        value_340 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_338, value_339)
                                                        _stmt_stack[-1].append(value_340)
                                                        local_t2p_l977_5ddcbbd744_340 = value_340
                                                        _roots.scopes[-1].append(local_t2p_l977_5ddcbbd744_340)
                                                    with _roots.heap.statement_context:
                                                        value_342 = local_t2p_l977_5ddcbbd744_340
                                                        value_343 = _Cell(value_342)
                                                        _stmt_stack[-1].append(value_343)
                                                        value_344 = "intersection"
                                                        value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_344,))
                                                        _stmt_stack[-1].append(value_345)
                                                        value_346 = _Cell(value_345)
                                                        _stmt_stack[-1].append(value_346)
                                                        value_347 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_343, value_346)
                                                        _stmt_stack[-1].append(value_347)
                                                        local_t2p_l978_83591d0c96_347 = value_347
                                                        _roots.scopes[-1].append(local_t2p_l978_83591d0c96_347)
                                                    with _roots.heap.statement_context:
                                                        value_349 = local_t2p_l977_5ddcbbd744_340
                                                        value_350 = _Cell(value_349)
                                                        _stmt_stack[-1].append(value_350)
                                                        value_351 = local_t2p_l978_83591d0c96_347
                                                        value_352 = _Cell(value_351)
                                                        _stmt_stack[-1].append(value_352)
                                                        value_353 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_350, value_352)
                                                        _stmt_stack[-1].append(value_353)
                                                        local_t2p_l979_34bd622c05_353 = value_353
                                                        _roots.scopes[-1].append(local_t2p_l979_34bd622c05_353)
                                                    value_355 = local_t2p_l979_34bd622c05_353
                                                    value_356 = _Cell(value_355)
                                                    _stmt_stack[-1].append(value_356)
                                                    value_357 = local_t2p_l977_5ddcbbd744_340
                                                    value_358 = _Cell(value_357)
                                                    _stmt_stack[-1].append(value_358)
                                                    value_359 = local_t2p_l978_83591d0c96_347
                                                    value_360 = _Cell(value_359)
                                                    _stmt_stack[-1].append(value_360)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_361 = local_t2p_l947_dfaeb78d22_8.get()
                                                            _stmt_stack[-1].append(value_361)
                                                            value_362 = _Cell(value_361)
                                                            _stmt_stack[-1].append(value_362)
                                                            value_363 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_362)
                                                            _stmt_stack[-1].append(value_363)
                                                            value_364 = _Cell(value_363)
                                                            _stmt_stack[-1].append(value_364)
                                                            value_365 = local_t2p_l968_65a52202e9_239.get()
                                                            _stmt_stack[-1].append(value_365)
                                                            value_366 = _Cell(value_365)
                                                            _stmt_stack[-1].append(value_366)
                                                            value_367 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_366)
                                                            _stmt_stack[-1].append(value_367)
                                                            value_368 = _Cell(value_367)
                                                            _stmt_stack[-1].append(value_368)
                                                            value_369 = _roots.keep(_Vector([value_364, value_368], 2))
                                                            local_t2p_l980_a8ab78fe8b_369 = _roots.bind(_Cell(value_369))
                                                        value_371 = _roots.keep(local_t2p_l980_a8ab78fe8b_369)
                                                        value_372 = value_371
                                                    value_373 = _Cell(value_372)
                                                    _stmt_stack[-1].append(value_373)
                                                    value_374 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_356, value_358, value_360, value_373)
                                                    _stmt_stack[-1].append(value_374)
                                                    value_375 = value_374
                                                return value_375
                                            value_376 = _roots.keep(value_336())
                                            value_335 = value_376
                                        else:
                                            value_377 = local_t2p_l968_65a52202e9_239.get()
                                            _stmt_stack[-1].append(value_377)
                                            value_378 = _Cell(value_377)
                                            _stmt_stack[-1].append(value_378)
                                            value_379 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_378)
                                            _stmt_stack[-1].append(value_379)
                                            value_335 = value_379
                                        local_t2p_l981_fdcc19d9fb_379 = value_335
                                        _roots.scopes[-1].append(local_t2p_l981_fdcc19d9fb_379)
                                    _stmt_stack.append([])
                                    try:
                                        value_381 = local_t2p_l947_dfaeb78d22_8.get()
                                        _stmt_stack[-1].append(value_381)
                                        value_382 = _Cell(value_381)
                                        _stmt_stack[-1].append(value_382)
                                        value_383 = local_t2p_l981_fdcc19d9fb_379
                                        value_384 = _Cell(value_383)
                                        _stmt_stack[-1].append(value_384)
                                        value_385 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_382, value_384)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_386 = local_t2p_l981_fdcc19d9fb_379
                                    value_387 = value_386
                                value_388 = _roots.keep(value_387)
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_389 = local_t2p_l945_8ae1cd3c16_3.get()
                        _stmt_stack[-1].append(value_389)
                        value_390 = _Cell(value_389)
                        _stmt_stack[-1].append(value_390)
                        value_391 = _Cell("oneOf")
                        _stmt_stack[-1].append(value_391)
                        value_392 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_390, value_391)
                        _stmt_stack[-1].append(value_392)
                        local_t2p_l982_9f3ce3e41f_392 = value_392
                        _roots.scopes[-1].append(local_t2p_l982_9f3ce3e41f_392)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_394 = local_t2p_l982_9f3ce3e41f_392
                    value_395 = _Cell(value_394)
                    _stmt_stack[-1].append(value_395)
                    value_396 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_395)
                    if value_396:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_398 = _Cell("Array")
                                _stmt_stack[-1].append(value_398)
                                value_399 = _Cell(True)
                                _stmt_stack[-1].append(value_399)
                                value_400 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_398, value_399)
                                _stmt_stack[-1].append(value_400)
                                local_t2p_l983_a39571ced0_400 = value_400
                                _roots.scopes[-1].append(local_t2p_l983_a39571ced0_400)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_402 = local_t2p_l983_a39571ced0_400
                                value_403 = _Cell(value_402)
                                _stmt_stack[-1].append(value_403)
                                value_404 = "isArray"
                                value_405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_404,))
                                _stmt_stack[-1].append(value_405)
                                value_406 = _Cell(value_405)
                                _stmt_stack[-1].append(value_406)
                                value_407 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_403, value_406)
                                _stmt_stack[-1].append(value_407)
                                local_t2p_l984_4cbc439eff_407 = value_407
                                _roots.scopes[-1].append(local_t2p_l984_4cbc439eff_407)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_409 = local_t2p_l983_a39571ced0_400
                                value_410 = _Cell(value_409)
                                _stmt_stack[-1].append(value_410)
                                value_411 = local_t2p_l984_4cbc439eff_407
                                value_412 = _Cell(value_411)
                                _stmt_stack[-1].append(value_412)
                                value_413 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_410, value_412)
                                _stmt_stack[-1].append(value_413)
                                local_t2p_l985_b7ab385b8e_413 = value_413
                                _roots.scopes[-1].append(local_t2p_l985_b7ab385b8e_413)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_415 = local_t2p_l985_b7ab385b8e_413
                            value_416 = _Cell(value_415)
                            _stmt_stack[-1].append(value_416)
                            value_417 = local_t2p_l983_a39571ced0_400
                            value_418 = _Cell(value_417)
                            _stmt_stack[-1].append(value_418)
                            value_419 = local_t2p_l984_4cbc439eff_407
                            value_420 = _Cell(value_419)
                            _stmt_stack[-1].append(value_420)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_421 = local_t2p_l945_8ae1cd3c16_3.get()
                                    _stmt_stack[-1].append(value_421)
                                    value_422 = _Cell(value_421)
                                    _stmt_stack[-1].append(value_422)
                                    value_423 = _Cell("oneOf")
                                    _stmt_stack[-1].append(value_423)
                                    value_424 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_422, value_423)
                                    _stmt_stack[-1].append(value_424)
                                    value_425 = _Cell(value_424)
                                    _stmt_stack[-1].append(value_425)
                                    value_426 = _roots.keep(_Vector([value_425], 1))
                                    local_t2p_l986_7abf4359b2_426 = _roots.bind(_Cell(value_426))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_428 = _roots.keep(local_t2p_l986_7abf4359b2_426)
                                value_429 = value_428
                            value_430 = _Cell(value_429)
                            _stmt_stack[-1].append(value_430)
                            value_431 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_416, value_418, value_420, value_430)
                            _stmt_stack[-1].append(value_431)
                            value_432 = value_431
                        value_397 = value_432
                    else:
                        value_433 = local_t2p_l982_9f3ce3e41f_392
                        value_397 = value_433
                    value_434 = _roots.keep(value_397)
                value_435 = _Cell(value_434)
                _stmt_stack[-1].append(value_435)
                value_436 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_435)
                if value_436:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_437 = _Cell("options")
                            _stmt_stack[-1].append(value_437)
                            value_438 = _Cell(False)
                            _stmt_stack[-1].append(value_438)
                            value_439 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_437, value_438)
                            _stmt_stack[-1].append(value_439)
                            local_t2p_l987_128bf4d0e4_439 = value_439
                            _roots.scopes[-1].append(local_t2p_l987_128bf4d0e4_439)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_441 = _Cell("oneOfUnion")
                            _stmt_stack[-1].append(value_441)
                            value_442 = _Cell(False)
                            _stmt_stack[-1].append(value_442)
                            value_443 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_441, value_442)
                            _stmt_stack[-1].append(value_443)
                            local_t2p_l988_22dce53925_443 = _roots.bind(_Cell(value_443))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_445 = local_t2p_l987_128bf4d0e4_439
                            value_446 = _Cell(value_445)
                            _stmt_stack[-1].append(value_446)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_447 = local_t2p_l945_8ae1cd3c16_3.get()
                                    _stmt_stack[-1].append(value_447)
                                    value_448 = _Cell(value_447)
                                    _stmt_stack[-1].append(value_448)
                                    value_449 = _Cell("oneOf")
                                    _stmt_stack[-1].append(value_449)
                                    value_450 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_448, value_449)
                                    _stmt_stack[-1].append(value_450)
                                    local_t2p_l989_7163d6439f_450 = value_450
                                    _roots.scopes[-1].append(local_t2p_l989_7163d6439f_450)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_452 = local_t2p_l989_7163d6439f_450
                                    value_453 = _Cell(value_452)
                                    _stmt_stack[-1].append(value_453)
                                    value_454 = "map"
                                    value_455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_454,))
                                    _stmt_stack[-1].append(value_455)
                                    value_456 = _Cell(value_455)
                                    _stmt_stack[-1].append(value_456)
                                    value_457 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_453, value_456)
                                    _stmt_stack[-1].append(value_457)
                                    local_t2p_l990_71e5d6f3a1_457 = value_457
                                    _roots.scopes[-1].append(local_t2p_l990_71e5d6f3a1_457)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_459 = local_t2p_l989_7163d6439f_450
                                    value_460 = _Cell(value_459)
                                    _stmt_stack[-1].append(value_460)
                                    value_461 = local_t2p_l990_71e5d6f3a1_457
                                    value_462 = _Cell(value_461)
                                    _stmt_stack[-1].append(value_462)
                                    value_463 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_460, value_462)
                                    _stmt_stack[-1].append(value_463)
                                    local_t2p_l991_c63456b38a_463 = value_463
                                    _roots.scopes[-1].append(local_t2p_l991_c63456b38a_463)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_465 = local_t2p_l991_c63456b38a_463
                                value_466 = _Cell(value_465)
                                _stmt_stack[-1].append(value_466)
                                value_467 = local_t2p_l989_7163d6439f_450
                                value_468 = _Cell(value_467)
                                _stmt_stack[-1].append(value_468)
                                value_469 = local_t2p_l990_71e5d6f3a1_457
                                value_470 = _Cell(value_469)
                                _stmt_stack[-1].append(value_470)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_471 = _Cell("")
                                        _stmt_stack[-1].append(value_471)
                                        value_472 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_472)
                                        value_473 = _Cell("(s) => convertSchema(s, ctx)")
                                        _stmt_stack[-1].append(value_473)
                                        value_474 = _Cell(False)
                                        _stmt_stack[-1].append(value_474)
                                        value_475 = _Cell(True)
                                        _stmt_stack[-1].append(value_475)
                                        value_476 = local_t2p_l946_98d75d0a2a_4.get()
                                        _stmt_stack[-1].append(value_476)
                                        value_477 = _Cell(value_476)
                                        _stmt_stack[-1].append(value_477)
                                        def value_478(capture0):
                                            def invoke(argument1, argument2, argument3, argument4):
                                                return unit_7295bc8043cf.fn____npm_cache_packages_e149b34141797f1bdf_1368ce8c6c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_479 = capture0.get()
                                                value_480 = _storage._copy_e18b50ad06c684(value_479, True)
                                                value_481 = _Cell(value_480)
                                                return value_478(value_481)
                                            return _Function(unit_7295bc8043cf.fn____npm_cache_packages_e149b34141797f1bdf_1368ce8c6c, invoke, clone, state._function_code(unit_7295bc8043cf.fn____npm_cache_packages_e149b34141797f1bdf_1368ce8c6c), (state, capture0,))
                                        value_482 = _roots.keep(value_478(value_477))
                                        value_483 = _Cell(value_482)
                                        _stmt_stack[-1].append(value_483)
                                        value_484 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_471, value_472, value_473, value_474, value_475, value_483)
                                        _stmt_stack[-1].append(value_484)
                                        value_485 = _Cell(value_484)
                                        _stmt_stack[-1].append(value_485)
                                        value_486 = _roots.keep(_Vector([value_485], 1))
                                        local_t2p_l992_84ffb169fd_486 = _roots.bind(_Cell(value_486))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_488 = _roots.keep(local_t2p_l992_84ffb169fd_486)
                                    value_489 = value_488
                                value_490 = _Cell(value_489)
                                _stmt_stack[-1].append(value_490)
                                value_491 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_466, value_468, value_470, value_490)
                                _stmt_stack[-1].append(value_491)
                                value_492 = value_491
                            value_493 = _Cell(value_492)
                            _stmt_stack[-1].append(value_493)
                            value_494 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_446, value_493)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_495 = local_t2p_l988_22dce53925_443.get()
                            _stmt_stack[-1].append(value_495)
                            value_496 = _Cell(value_495)
                            _stmt_stack[-1].append(value_496)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_497 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588.get()
                                    _stmt_stack[-1].append(value_497)
                                    value_498 = _Cell(value_497)
                                    _stmt_stack[-1].append(value_498)
                                    value_499 = _Cell("z")
                                    _stmt_stack[-1].append(value_499)
                                    value_500 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_498, value_499)
                                    _stmt_stack[-1].append(value_500)
                                    local_t2p_l993_41c02d6681_500 = value_500
                                    _roots.scopes[-1].append(local_t2p_l993_41c02d6681_500)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_502 = local_t2p_l993_41c02d6681_500
                                    value_503 = _Cell(value_502)
                                    _stmt_stack[-1].append(value_503)
                                    value_504 = "xor"
                                    value_505 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_504,))
                                    _stmt_stack[-1].append(value_505)
                                    value_506 = _Cell(value_505)
                                    _stmt_stack[-1].append(value_506)
                                    value_507 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_503, value_506)
                                    _stmt_stack[-1].append(value_507)
                                    local_t2p_l994_e408dcbc06_507 = value_507
                                    _roots.scopes[-1].append(local_t2p_l994_e408dcbc06_507)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_509 = local_t2p_l993_41c02d6681_500
                                    value_510 = _Cell(value_509)
                                    _stmt_stack[-1].append(value_510)
                                    value_511 = local_t2p_l994_e408dcbc06_507
                                    value_512 = _Cell(value_511)
                                    _stmt_stack[-1].append(value_512)
                                    value_513 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_510, value_512)
                                    _stmt_stack[-1].append(value_513)
                                    local_t2p_l995_e0740b51c7_513 = value_513
                                    _roots.scopes[-1].append(local_t2p_l995_e0740b51c7_513)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_515 = local_t2p_l995_e0740b51c7_513
                                value_516 = _Cell(value_515)
                                _stmt_stack[-1].append(value_516)
                                value_517 = local_t2p_l993_41c02d6681_500
                                value_518 = _Cell(value_517)
                                _stmt_stack[-1].append(value_518)
                                value_519 = local_t2p_l994_e408dcbc06_507
                                value_520 = _Cell(value_519)
                                _stmt_stack[-1].append(value_520)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_521 = local_t2p_l987_128bf4d0e4_439
                                        value_522 = _Cell(value_521)
                                        _stmt_stack[-1].append(value_522)
                                        value_523 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_522)
                                        _stmt_stack[-1].append(value_523)
                                        value_524 = _Cell(value_523)
                                        _stmt_stack[-1].append(value_524)
                                        value_525 = _roots.keep(_Vector([value_524], 1))
                                        local_t2p_l996_fe74c5e2ac_525 = _roots.bind(_Cell(value_525))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_527 = _roots.keep(local_t2p_l996_fe74c5e2ac_525)
                                    value_528 = value_527
                                value_529 = _Cell(value_528)
                                _stmt_stack[-1].append(value_529)
                                value_530 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_516, value_518, value_520, value_529)
                                _stmt_stack[-1].append(value_530)
                                value_531 = value_530
                            value_532 = _Cell(value_531)
                            _stmt_stack[-1].append(value_532)
                            value_533 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_496, value_532)
                        except (_Return, _Thrown) as _stmt_error:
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
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_534 = local_t2p_l948_6a49b6293e_12
                                        value_535 = _Cell(value_534)
                                        _stmt_stack[-1].append(value_535)
                                        value_536 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_535)
                                        _stmt_stack[-1].append(value_536)
                                        value_537 = _Cell(value_536)
                                        _stmt_stack[-1].append(value_537)
                                        value_538 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_537)
                                        if value_538:
                                            def value_540():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_541 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588.get()
                                                        _stmt_stack[-1].append(value_541)
                                                        value_542 = _Cell(value_541)
                                                        _stmt_stack[-1].append(value_542)
                                                        value_543 = _Cell("z")
                                                        _stmt_stack[-1].append(value_543)
                                                        value_544 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_542, value_543)
                                                        _stmt_stack[-1].append(value_544)
                                                        local_t2p_l997_2b492acdb8_544 = value_544
                                                        _roots.scopes[-1].append(local_t2p_l997_2b492acdb8_544)
                                                    with _roots.heap.statement_context:
                                                        value_546 = local_t2p_l997_2b492acdb8_544
                                                        value_547 = _Cell(value_546)
                                                        _stmt_stack[-1].append(value_547)
                                                        value_548 = "intersection"
                                                        value_549 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_548,))
                                                        _stmt_stack[-1].append(value_549)
                                                        value_550 = _Cell(value_549)
                                                        _stmt_stack[-1].append(value_550)
                                                        value_551 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_547, value_550)
                                                        _stmt_stack[-1].append(value_551)
                                                        local_t2p_l998_cf72a4614e_551 = value_551
                                                        _roots.scopes[-1].append(local_t2p_l998_cf72a4614e_551)
                                                    with _roots.heap.statement_context:
                                                        value_553 = local_t2p_l997_2b492acdb8_544
                                                        value_554 = _Cell(value_553)
                                                        _stmt_stack[-1].append(value_554)
                                                        value_555 = local_t2p_l998_cf72a4614e_551
                                                        value_556 = _Cell(value_555)
                                                        _stmt_stack[-1].append(value_556)
                                                        value_557 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_554, value_556)
                                                        _stmt_stack[-1].append(value_557)
                                                        local_t2p_l999_3cd42adecc_557 = value_557
                                                        _roots.scopes[-1].append(local_t2p_l999_3cd42adecc_557)
                                                    value_559 = local_t2p_l999_3cd42adecc_557
                                                    value_560 = _Cell(value_559)
                                                    _stmt_stack[-1].append(value_560)
                                                    value_561 = local_t2p_l997_2b492acdb8_544
                                                    value_562 = _Cell(value_561)
                                                    _stmt_stack[-1].append(value_562)
                                                    value_563 = local_t2p_l998_cf72a4614e_551
                                                    value_564 = _Cell(value_563)
                                                    _stmt_stack[-1].append(value_564)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_565 = local_t2p_l947_dfaeb78d22_8.get()
                                                            _stmt_stack[-1].append(value_565)
                                                            value_566 = _Cell(value_565)
                                                            _stmt_stack[-1].append(value_566)
                                                            value_567 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_566)
                                                            _stmt_stack[-1].append(value_567)
                                                            value_568 = _Cell(value_567)
                                                            _stmt_stack[-1].append(value_568)
                                                            value_569 = local_t2p_l988_22dce53925_443.get()
                                                            _stmt_stack[-1].append(value_569)
                                                            value_570 = _Cell(value_569)
                                                            _stmt_stack[-1].append(value_570)
                                                            value_571 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_570)
                                                            _stmt_stack[-1].append(value_571)
                                                            value_572 = _Cell(value_571)
                                                            _stmt_stack[-1].append(value_572)
                                                            value_573 = _roots.keep(_Vector([value_568, value_572], 2))
                                                            local_t2p_l1000_690feb8b54_573 = _roots.bind(_Cell(value_573))
                                                        value_575 = _roots.keep(local_t2p_l1000_690feb8b54_573)
                                                        value_576 = value_575
                                                    value_577 = _Cell(value_576)
                                                    _stmt_stack[-1].append(value_577)
                                                    value_578 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_560, value_562, value_564, value_577)
                                                    _stmt_stack[-1].append(value_578)
                                                    value_579 = value_578
                                                return value_579
                                            value_580 = _roots.keep(value_540())
                                            value_539 = value_580
                                        else:
                                            value_581 = local_t2p_l988_22dce53925_443.get()
                                            _stmt_stack[-1].append(value_581)
                                            value_582 = _Cell(value_581)
                                            _stmt_stack[-1].append(value_582)
                                            value_583 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_582)
                                            _stmt_stack[-1].append(value_583)
                                            value_539 = value_583
                                        local_t2p_l1001_6a48753693_583 = value_539
                                        _roots.scopes[-1].append(local_t2p_l1001_6a48753693_583)
                                    _stmt_stack.append([])
                                    try:
                                        value_585 = local_t2p_l947_dfaeb78d22_8.get()
                                        _stmt_stack[-1].append(value_585)
                                        value_586 = _Cell(value_585)
                                        _stmt_stack[-1].append(value_586)
                                        value_587 = local_t2p_l1001_6a48753693_583
                                        value_588 = _Cell(value_587)
                                        _stmt_stack[-1].append(value_588)
                                        value_589 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_586, value_588)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_590 = local_t2p_l1001_6a48753693_583
                                    value_591 = value_590
                                value_592 = _roots.keep(value_591)
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_593 = local_t2p_l945_8ae1cd3c16_3.get()
                        _stmt_stack[-1].append(value_593)
                        value_594 = _Cell(value_593)
                        _stmt_stack[-1].append(value_594)
                        value_595 = _Cell("allOf")
                        _stmt_stack[-1].append(value_595)
                        value_596 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_594, value_595)
                        _stmt_stack[-1].append(value_596)
                        local_t2p_l1002_a29de88e82_596 = value_596
                        _roots.scopes[-1].append(local_t2p_l1002_a29de88e82_596)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_598 = local_t2p_l1002_a29de88e82_596
                    value_599 = _Cell(value_598)
                    _stmt_stack[-1].append(value_599)
                    value_600 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_599)
                    if value_600:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_602 = _Cell("Array")
                                _stmt_stack[-1].append(value_602)
                                value_603 = _Cell(True)
                                _stmt_stack[-1].append(value_603)
                                value_604 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_602, value_603)
                                _stmt_stack[-1].append(value_604)
                                local_t2p_l1003_db9667e87b_604 = value_604
                                _roots.scopes[-1].append(local_t2p_l1003_db9667e87b_604)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_606 = local_t2p_l1003_db9667e87b_604
                                value_607 = _Cell(value_606)
                                _stmt_stack[-1].append(value_607)
                                value_608 = "isArray"
                                value_609 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_608,))
                                _stmt_stack[-1].append(value_609)
                                value_610 = _Cell(value_609)
                                _stmt_stack[-1].append(value_610)
                                value_611 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_607, value_610)
                                _stmt_stack[-1].append(value_611)
                                local_t2p_l1004_c427ada3bf_611 = value_611
                                _roots.scopes[-1].append(local_t2p_l1004_c427ada3bf_611)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_613 = local_t2p_l1003_db9667e87b_604
                                value_614 = _Cell(value_613)
                                _stmt_stack[-1].append(value_614)
                                value_615 = local_t2p_l1004_c427ada3bf_611
                                value_616 = _Cell(value_615)
                                _stmt_stack[-1].append(value_616)
                                value_617 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_614, value_616)
                                _stmt_stack[-1].append(value_617)
                                local_t2p_l1005_b9cccd6e93_617 = value_617
                                _roots.scopes[-1].append(local_t2p_l1005_b9cccd6e93_617)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_619 = local_t2p_l1005_b9cccd6e93_617
                            value_620 = _Cell(value_619)
                            _stmt_stack[-1].append(value_620)
                            value_621 = local_t2p_l1003_db9667e87b_604
                            value_622 = _Cell(value_621)
                            _stmt_stack[-1].append(value_622)
                            value_623 = local_t2p_l1004_c427ada3bf_611
                            value_624 = _Cell(value_623)
                            _stmt_stack[-1].append(value_624)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_625 = local_t2p_l945_8ae1cd3c16_3.get()
                                    _stmt_stack[-1].append(value_625)
                                    value_626 = _Cell(value_625)
                                    _stmt_stack[-1].append(value_626)
                                    value_627 = _Cell("allOf")
                                    _stmt_stack[-1].append(value_627)
                                    value_628 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_626, value_627)
                                    _stmt_stack[-1].append(value_628)
                                    value_629 = _Cell(value_628)
                                    _stmt_stack[-1].append(value_629)
                                    value_630 = _roots.keep(_Vector([value_629], 1))
                                    local_t2p_l1006_14395d4aad_630 = _roots.bind(_Cell(value_630))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_632 = _roots.keep(local_t2p_l1006_14395d4aad_630)
                                value_633 = value_632
                            value_634 = _Cell(value_633)
                            _stmt_stack[-1].append(value_634)
                            value_635 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_620, value_622, value_624, value_634)
                            _stmt_stack[-1].append(value_635)
                            value_636 = value_635
                        value_601 = value_636
                    else:
                        value_637 = local_t2p_l1002_a29de88e82_596
                        value_601 = value_637
                    value_638 = _roots.keep(value_601)
                value_639 = _Cell(value_638)
                _stmt_stack[-1].append(value_639)
                value_640 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_639)
                if value_640:
                    with _roots.heap.statement_context:
                        value_641 = local_t2p_l945_8ae1cd3c16_3.get()
                        _stmt_stack[-1].append(value_641)
                        value_642 = _Cell(value_641)
                        _stmt_stack[-1].append(value_642)
                        value_643 = _Cell("allOf")
                        _stmt_stack[-1].append(value_643)
                        value_644 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_642, value_643)
                        _stmt_stack[-1].append(value_644)
                        value_645 = _Cell(value_644)
                        _stmt_stack[-1].append(value_645)
                        value_646 = _Cell("length")
                        _stmt_stack[-1].append(value_646)
                        value_647 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_645, value_646)
                        _stmt_stack[-1].append(value_647)
                        value_648 = _Cell(value_647)
                        _stmt_stack[-1].append(value_648)
                        value_649 = 0.0
                        value_650 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_649,))
                        _stmt_stack[-1].append(value_650)
                        value_651 = _Cell(value_650)
                        _stmt_stack[-1].append(value_651)
                        value_652 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_648, value_651)
                        value_653 = value_652
                        value_654 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_653,))
                        _stmt_stack[-1].append(value_654)
                        value_655 = _Cell(value_654)
                        _stmt_stack[-1].append(value_655)
                        value_656 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_655)
                        if value_656:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_657 = local_t2p_l948_6a49b6293e_12
                                            value_658 = _Cell(value_657)
                                            _stmt_stack[-1].append(value_658)
                                            value_659 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_658)
                                            _stmt_stack[-1].append(value_659)
                                            value_660 = _Cell(value_659)
                                            _stmt_stack[-1].append(value_660)
                                            value_661 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_660)
                                            if value_661:
                                                value_663 = local_t2p_l947_dfaeb78d22_8.get()
                                                _stmt_stack[-1].append(value_663)
                                                value_664 = _Cell(value_663)
                                                _stmt_stack[-1].append(value_664)
                                                value_665 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_664)
                                                _stmt_stack[-1].append(value_665)
                                                value_662 = value_665
                                            else:
                                                def value_666():
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_667 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588.get()
                                                            _stmt_stack[-1].append(value_667)
                                                            value_668 = _Cell(value_667)
                                                            _stmt_stack[-1].append(value_668)
                                                            value_669 = _Cell("z")
                                                            _stmt_stack[-1].append(value_669)
                                                            value_670 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_668, value_669)
                                                            _stmt_stack[-1].append(value_670)
                                                            local_t2p_l1007_cf393ce8a8_670 = value_670
                                                            _roots.scopes[-1].append(local_t2p_l1007_cf393ce8a8_670)
                                                        with _roots.heap.statement_context:
                                                            value_672 = local_t2p_l1007_cf393ce8a8_670
                                                            value_673 = _Cell(value_672)
                                                            _stmt_stack[-1].append(value_673)
                                                            value_674 = "any"
                                                            value_675 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_674,))
                                                            _stmt_stack[-1].append(value_675)
                                                            value_676 = _Cell(value_675)
                                                            _stmt_stack[-1].append(value_676)
                                                            value_677 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_673, value_676)
                                                            _stmt_stack[-1].append(value_677)
                                                            local_t2p_l1008_bf0a245b94_677 = value_677
                                                            _roots.scopes[-1].append(local_t2p_l1008_bf0a245b94_677)
                                                        with _roots.heap.statement_context:
                                                            value_679 = local_t2p_l1007_cf393ce8a8_670
                                                            value_680 = _Cell(value_679)
                                                            _stmt_stack[-1].append(value_680)
                                                            value_681 = local_t2p_l1008_bf0a245b94_677
                                                            value_682 = _Cell(value_681)
                                                            _stmt_stack[-1].append(value_682)
                                                            value_683 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_680, value_682)
                                                            _stmt_stack[-1].append(value_683)
                                                            local_t2p_l1009_59750beb02_683 = value_683
                                                            _roots.scopes[-1].append(local_t2p_l1009_59750beb02_683)
                                                        value_685 = local_t2p_l1009_59750beb02_683
                                                        value_686 = _Cell(value_685)
                                                        _stmt_stack[-1].append(value_686)
                                                        value_687 = local_t2p_l1007_cf393ce8a8_670
                                                        value_688 = _Cell(value_687)
                                                        _stmt_stack[-1].append(value_688)
                                                        value_689 = local_t2p_l1008_bf0a245b94_677
                                                        value_690 = _Cell(value_689)
                                                        _stmt_stack[-1].append(value_690)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_691 = _Vector([], 0)
                                                                local_t2p_l1010_9d06159309_691 = _roots.bind(_Cell(value_691))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_693 = _roots.keep(local_t2p_l1010_9d06159309_691)
                                                            value_694 = value_693
                                                        value_695 = _Cell(value_694)
                                                        _stmt_stack[-1].append(value_695)
                                                        value_696 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_686, value_688, value_690, value_695)
                                                        _stmt_stack[-1].append(value_696)
                                                        value_697 = value_696
                                                    return value_697
                                                value_698 = _roots.keep(value_666())
                                                value_662 = value_698
                                            local_t2p_l1011_0b8148a55f_698 = value_662
                                            _roots.scopes[-1].append(local_t2p_l1011_0b8148a55f_698)
                                        _stmt_stack.append([])
                                        try:
                                            value_700 = local_t2p_l947_dfaeb78d22_8.get()
                                            _stmt_stack[-1].append(value_700)
                                            value_701 = _Cell(value_700)
                                            _stmt_stack[-1].append(value_701)
                                            value_702 = local_t2p_l1011_0b8148a55f_698
                                            value_703 = _Cell(value_702)
                                            _stmt_stack[-1].append(value_703)
                                            value_704 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_701, value_703)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_705 = local_t2p_l1011_0b8148a55f_698
                                        value_706 = value_705
                                    value_707 = _roots.keep(value_706)
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_708 = _Cell("result")
                                    _stmt_stack[-1].append(value_708)
                                    value_709 = _Cell(True)
                                    _stmt_stack[-1].append(value_709)
                                    value_710 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_708, value_709)
                                    _stmt_stack[-1].append(value_710)
                                    local_t2p_l1012_d9641f60b9_710 = _roots.bind(_Cell(value_710))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_712 = _Cell("startIdx")
                                    _stmt_stack[-1].append(value_712)
                                    value_713 = _Cell(False)
                                    _stmt_stack[-1].append(value_713)
                                    value_714 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_712, value_713)
                                    _stmt_stack[-1].append(value_714)
                                    local_t2p_l1013_78f7c393d1_714 = value_714
                                    _roots.scopes[-1].append(local_t2p_l1013_78f7c393d1_714)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_716 = local_t2p_l1012_d9641f60b9_710.get()
                                    _stmt_stack[-1].append(value_716)
                                    value_717 = _Cell(value_716)
                                    _stmt_stack[-1].append(value_717)
                                    value_718 = local_t2p_l948_6a49b6293e_12
                                    value_719 = _Cell(value_718)
                                    _stmt_stack[-1].append(value_719)
                                    value_720 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_719)
                                    _stmt_stack[-1].append(value_720)
                                    value_721 = _Cell(value_720)
                                    _stmt_stack[-1].append(value_721)
                                    value_722 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_721)
                                    if value_722:
                                        value_724 = local_t2p_l947_dfaeb78d22_8.get()
                                        _stmt_stack[-1].append(value_724)
                                        value_725 = _Cell(value_724)
                                        _stmt_stack[-1].append(value_725)
                                        value_726 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_725)
                                        _stmt_stack[-1].append(value_726)
                                        value_723 = value_726
                                    else:
                                        value_727 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:32198")
                                        _stmt_stack[-1].append(value_727)
                                        value_728 = _Cell("convertSchema")
                                        _stmt_stack[-1].append(value_728)
                                        value_729 = _Cell(2.0)
                                        _stmt_stack[-1].append(value_729)
                                        value_730 = _Cell("function convertSchema(schema, ctx) {\n    if (typeof schema === \"boolean\") {\n        return schema ? z.any() : z.never();\n    }\n    // Convert base schema first (ignoring composition keywords)\n    let baseSchema = convertBaseSchema(schema, ctx);\n    const hasExplicitType = schema.type || schema.enum !== undefined || schema.const !== undefined;\n    // Process composition keywords LAST (they can appear together)\n    // Handle anyOf - wrap base schema with union\n    if (schema.anyOf && Array.isArray(schema.anyOf)) {\n        const options = schema.anyOf.map((s) => convertSchema(s, ctx));\n        const anyOfUnion = z.union(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, anyOfUnion) : anyOfUnion;\n    }\n    // Handle oneOf - exclusive union (exactly one must match)\n    if (schema.oneOf && Array.isArray(schema.oneOf)) {\n        const options = schema.oneOf.map((s) => convertSchema(s, ctx));\n        const oneOfUnion = z.xor(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, oneOfUnion) : oneOfUnion;\n    }\n    // Handle allOf - wrap base schema with intersection\n    if (schema.allOf && Array.isArray(schema.allOf)) {\n        if (schema.allOf.length === 0) {\n            baseSchema = hasExplicitType ? baseSchema : z.any();\n        }\n        else {\n            let result = hasExplicitType ? baseSchema : convertSchema(schema.allOf[0], ctx);\n            const startIdx = hasExplicitType ? 0 : 1;\n            for (let i = startIdx; i < schema.allOf.length; i++) {\n                result = z.intersection(result, convertSchema(schema.allOf[i], ctx));\n            }\n            baseSchema = result;\n        }\n    }\n    // Handle nullable (OpenAPI 3.0)\n    if (schema.nullable === true && ctx.version === \"openapi-3.0\") {\n        baseSchema = z.nullable(baseSchema);\n    }\n    // Handle readOnly\n    if (schema.readOnly === true) {\n        baseSchema = z.readonly(baseSchema);\n    }\n    // Apply `default` so it wraps the fully-composed schema. This ensures `parse(undefined) -> default` works regardless of which branch of `convertBaseSchema` produced the inner schema (enum/const/not/typed/etc.).\n    if (schema.default !== undefined) {\n        baseSchema = baseSchema.default(schema.default);\n    }\n    // Collect non-description annotation metadata into the user-supplied registry. Description is handled separately below via `.describe()` to preserve the contract that `schema.description` reads from globalRegistry.\n    const extraMeta = {};\n    const coreMetadataKeys = [\"$id\", \"id\", \"$comment\", \"$anchor\", \"$vocabulary\", \"$dynamicRef\", \"$dynamicAnchor\"];\n    for (const key of coreMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    const contentMetadataKeys = [\"contentEncoding\", \"contentMediaType\", \"contentSchema\"];\n    for (const key of contentMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    // `propertyNames` and `contains` are enforced by a guard, which `toJSONSchema` cannot infer, so the original keyword is carried as metadata to keep the round-trip lossless. Only where it was actually applied: on any other type it is inert, and on a `$ref` the metadata would land on the target every reference shares. A carried subschema is copied verbatim while the root `$defs` stay behind, so one holding a `$ref` is dropped rather than emitted as a dangling reference.\n    if (schema.type === \"object\" && schema.$ref === undefined) {\n        if (schema.propertyNames !== undefined && !containsRef(schema.propertyNames)) {\n            extraMeta.propertyNames = schema.propertyNames;\n        }\n        for (const key of [\"minProperties\", \"maxProperties\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    if (schema.type === \"array\" && schema.$ref === undefined) {\n        if (schema.contains !== undefined && !containsRef(schema.contains)) {\n            extraMeta.contains = schema.contains;\n        }\n        for (const key of [\"uniqueItems\", \"minContains\", \"maxContains\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    for (const key of Object.keys(schema)) {\n        if (!RECOGNIZED_KEYS.has(key)) {\n            assignProp(extraMeta, key, schema[key]);\n        }\n    }\n    if (Object.keys(extraMeta).length > 0) {\n        ctx.registry.add(baseSchema, extraMeta);\n    }\n    // Apply description last. `.describe()` clones the schema and sets `_zod.parent` on the clone, so registry lookups on the returned reference still resolve `extraMeta` via parent inheritance.\n    if (schema.description) {\n        baseSchema = baseSchema.describe(schema.description);\n    }\n    return baseSchema;\n}")
                                        _stmt_stack[-1].append(value_730)
                                        value_731 = _Cell(True)
                                        _stmt_stack[-1].append(value_731)
                                        value_732 = _Cell(True)
                                        _stmt_stack[-1].append(value_732)
                                        def value_733():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_733()
                                            return _Function(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee, invoke, clone, state._function_code(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee), (state, ))
                                        value_734 = _roots.keep(value_733())
                                        value_735 = _Cell(value_734)
                                        _stmt_stack[-1].append(value_735)
                                        value_736 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_727, value_728, value_729, value_730, value_731, value_732, value_735)
                                        _stmt_stack[-1].append(value_736)
                                        value_737 = _Cell(value_736)
                                        _stmt_stack[-1].append(value_737)
                                        value_738 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_738)
                                        value_739 = _Cell(value_738)
                                        _stmt_stack[-1].append(value_739)
                                        def value_740():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_741 = local_t2p_l945_8ae1cd3c16_3.get()
                                                    _stmt_stack[-1].append(value_741)
                                                    value_742 = _Cell(value_741)
                                                    _stmt_stack[-1].append(value_742)
                                                    value_743 = _Cell("allOf")
                                                    _stmt_stack[-1].append(value_743)
                                                    value_744 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_742, value_743)
                                                    _stmt_stack[-1].append(value_744)
                                                    value_745 = _Cell(value_744)
                                                    _stmt_stack[-1].append(value_745)
                                                    value_746 = 0.0
                                                    value_747 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_746,))
                                                    _stmt_stack[-1].append(value_747)
                                                    value_748 = _Cell(value_747)
                                                    _stmt_stack[-1].append(value_748)
                                                    value_749 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_745, value_748)
                                                    _stmt_stack[-1].append(value_749)
                                                    value_750 = _Cell(value_749)
                                                    _stmt_stack[-1].append(value_750)
                                                    value_751 = local_t2p_l946_98d75d0a2a_4.get()
                                                    _stmt_stack[-1].append(value_751)
                                                    value_752 = _Cell(value_751)
                                                    _stmt_stack[-1].append(value_752)
                                                    value_753 = _roots.keep(_Vector([value_750, value_752], 2))
                                                    local_t2p_l1014_c613cca9a6_753 = _roots.bind(_Cell(value_753))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_755 = _roots.keep(local_t2p_l1014_c613cca9a6_753)
                                                value_756 = value_755
                                            return value_756
                                        value_757 = _roots.keep(value_740())
                                        value_758 = _Cell(value_757)
                                        _stmt_stack[-1].append(value_758)
                                        value_759 = _Cell("convertSchema")
                                        _stmt_stack[-1].append(value_759)
                                        value_760 = _Cell(True)
                                        _stmt_stack[-1].append(value_760)
                                        value_761 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_737, value_739, value_758, value_759, value_760)
                                        _stmt_stack[-1].append(value_761)
                                        value_723 = value_761
                                    value_762 = _Cell(value_723)
                                    _stmt_stack[-1].append(value_762)
                                    value_763 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_717, value_762)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_764 = local_t2p_l1013_78f7c393d1_714
                                    value_765 = _Cell(value_764)
                                    _stmt_stack[-1].append(value_765)
                                    value_766 = local_t2p_l948_6a49b6293e_12
                                    value_767 = _Cell(value_766)
                                    _stmt_stack[-1].append(value_767)
                                    value_768 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_767)
                                    _stmt_stack[-1].append(value_768)
                                    value_769 = _Cell(value_768)
                                    _stmt_stack[-1].append(value_769)
                                    value_770 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_769)
                                    if value_770:
                                        value_772 = 0.0
                                        value_773 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_772,))
                                        _stmt_stack[-1].append(value_773)
                                        value_771 = value_773
                                    else:
                                        value_774 = 1.0
                                        value_775 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_774,))
                                        _stmt_stack[-1].append(value_775)
                                        value_771 = value_775
                                    value_776 = _Cell(value_771)
                                    _stmt_stack[-1].append(value_776)
                                    value_777 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_765, value_776)
                                except (_Return, _Thrown) as _stmt_error:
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
                                            value_778 = _Cell("i")
                                            _stmt_stack[-1].append(value_778)
                                            value_779 = _Cell(True)
                                            _stmt_stack[-1].append(value_779)
                                            value_780 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_778, value_779)
                                            _stmt_stack[-1].append(value_780)
                                            local_t2p_l1015_0e45ce844a_780 = _roots.bind(_Cell(value_780))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_782 = local_t2p_l1015_0e45ce844a_780.get()
                                            _stmt_stack[-1].append(value_782)
                                            value_783 = _Cell(value_782)
                                            _stmt_stack[-1].append(value_783)
                                            value_784 = local_t2p_l1013_78f7c393d1_714
                                            value_785 = _Cell(value_784)
                                            _stmt_stack[-1].append(value_785)
                                            value_786 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_785)
                                            _stmt_stack[-1].append(value_786)
                                            value_787 = _Cell(value_786)
                                            _stmt_stack[-1].append(value_787)
                                            value_788 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_783, value_787)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_789 = local_t2p_l1015_0e45ce844a_780.get()
                                            _stmt_stack[-1].append(value_789)
                                            value_790 = _Cell(value_789)
                                            _stmt_stack[-1].append(value_790)
                                            value_791 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_790)
                                            _stmt_stack[-1].append(value_791)
                                            local_t2p_l1015_0e45ce844a_780.value = value_791
                                        except (_Return, _Thrown) as _stmt_error:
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
                                                    value_792 = local_t2p_l1015_0e45ce844a_780.get()
                                                    _stmt_stack[-1].append(value_792)
                                                    value_793 = _Cell(value_792)
                                                    _stmt_stack[-1].append(value_793)
                                                    value_794 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_793)
                                                    _stmt_stack[-1].append(value_794)
                                                    value_795 = _Cell(value_794)
                                                    _stmt_stack[-1].append(value_795)
                                                    value_796 = local_t2p_l945_8ae1cd3c16_3.get()
                                                    _stmt_stack[-1].append(value_796)
                                                    value_797 = _Cell(value_796)
                                                    _stmt_stack[-1].append(value_797)
                                                    value_798 = _Cell("allOf")
                                                    _stmt_stack[-1].append(value_798)
                                                    value_799 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_797, value_798)
                                                    _stmt_stack[-1].append(value_799)
                                                    value_800 = _Cell(value_799)
                                                    _stmt_stack[-1].append(value_800)
                                                    value_801 = _Cell("length")
                                                    _stmt_stack[-1].append(value_801)
                                                    value_802 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_800, value_801)
                                                    _stmt_stack[-1].append(value_802)
                                                    value_803 = _Cell(value_802)
                                                    _stmt_stack[-1].append(value_803)
                                                    value_804 = _Cell("Lt")
                                                    _stmt_stack[-1].append(value_804)
                                                    value_805 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_795, value_803, value_804)
                                                    value_806 = value_805
                                                    value_807 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_806,))
                                                    _stmt_stack[-1].append(value_807)
                                                    value_808 = _Cell(value_807)
                                                    _stmt_stack[-1].append(value_808)
                                                    value_809 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_808)
                                                    value_810 = value_809
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                if not value_810:
                                                    break
                                                try:
                                                    def value_811():
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_812 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588.get()
                                                                                _stmt_stack[-1].append(value_812)
                                                                                value_813 = _Cell(value_812)
                                                                                _stmt_stack[-1].append(value_813)
                                                                                value_814 = _Cell("z")
                                                                                _stmt_stack[-1].append(value_814)
                                                                                value_815 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_813, value_814)
                                                                                _stmt_stack[-1].append(value_815)
                                                                                local_t2p_l1016_c31e294762_815 = value_815
                                                                                _roots.scopes[-1].append(local_t2p_l1016_c31e294762_815)
                                                                            with _roots.heap.statement_context:
                                                                                value_817 = local_t2p_l1016_c31e294762_815
                                                                                value_818 = _Cell(value_817)
                                                                                _stmt_stack[-1].append(value_818)
                                                                                value_819 = "intersection"
                                                                                value_820 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_819,))
                                                                                _stmt_stack[-1].append(value_820)
                                                                                value_821 = _Cell(value_820)
                                                                                _stmt_stack[-1].append(value_821)
                                                                                value_822 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_818, value_821)
                                                                                _stmt_stack[-1].append(value_822)
                                                                                local_t2p_l1017_9476119c8e_822 = value_822
                                                                                _roots.scopes[-1].append(local_t2p_l1017_9476119c8e_822)
                                                                            with _roots.heap.statement_context:
                                                                                value_824 = local_t2p_l1016_c31e294762_815
                                                                                value_825 = _Cell(value_824)
                                                                                _stmt_stack[-1].append(value_825)
                                                                                value_826 = local_t2p_l1017_9476119c8e_822
                                                                                value_827 = _Cell(value_826)
                                                                                _stmt_stack[-1].append(value_827)
                                                                                value_828 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_825, value_827)
                                                                                _stmt_stack[-1].append(value_828)
                                                                                local_t2p_l1018_14cb2ba68c_828 = value_828
                                                                                _roots.scopes[-1].append(local_t2p_l1018_14cb2ba68c_828)
                                                                            value_830 = local_t2p_l1018_14cb2ba68c_828
                                                                            value_831 = _Cell(value_830)
                                                                            _stmt_stack[-1].append(value_831)
                                                                            value_832 = local_t2p_l1016_c31e294762_815
                                                                            value_833 = _Cell(value_832)
                                                                            _stmt_stack[-1].append(value_833)
                                                                            value_834 = local_t2p_l1017_9476119c8e_822
                                                                            value_835 = _Cell(value_834)
                                                                            _stmt_stack[-1].append(value_835)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_836 = local_t2p_l1012_d9641f60b9_710.get()
                                                                                    _stmt_stack[-1].append(value_836)
                                                                                    value_837 = _Cell(value_836)
                                                                                    _stmt_stack[-1].append(value_837)
                                                                                    value_838 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_837)
                                                                                    _stmt_stack[-1].append(value_838)
                                                                                    value_839 = _Cell(value_838)
                                                                                    _stmt_stack[-1].append(value_839)
                                                                                    value_840 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:32198")
                                                                                    _stmt_stack[-1].append(value_840)
                                                                                    value_841 = _Cell("convertSchema")
                                                                                    _stmt_stack[-1].append(value_841)
                                                                                    value_842 = _Cell(2.0)
                                                                                    _stmt_stack[-1].append(value_842)
                                                                                    value_843 = _Cell("function convertSchema(schema, ctx) {\n    if (typeof schema === \"boolean\") {\n        return schema ? z.any() : z.never();\n    }\n    // Convert base schema first (ignoring composition keywords)\n    let baseSchema = convertBaseSchema(schema, ctx);\n    const hasExplicitType = schema.type || schema.enum !== undefined || schema.const !== undefined;\n    // Process composition keywords LAST (they can appear together)\n    // Handle anyOf - wrap base schema with union\n    if (schema.anyOf && Array.isArray(schema.anyOf)) {\n        const options = schema.anyOf.map((s) => convertSchema(s, ctx));\n        const anyOfUnion = z.union(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, anyOfUnion) : anyOfUnion;\n    }\n    // Handle oneOf - exclusive union (exactly one must match)\n    if (schema.oneOf && Array.isArray(schema.oneOf)) {\n        const options = schema.oneOf.map((s) => convertSchema(s, ctx));\n        const oneOfUnion = z.xor(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, oneOfUnion) : oneOfUnion;\n    }\n    // Handle allOf - wrap base schema with intersection\n    if (schema.allOf && Array.isArray(schema.allOf)) {\n        if (schema.allOf.length === 0) {\n            baseSchema = hasExplicitType ? baseSchema : z.any();\n        }\n        else {\n            let result = hasExplicitType ? baseSchema : convertSchema(schema.allOf[0], ctx);\n            const startIdx = hasExplicitType ? 0 : 1;\n            for (let i = startIdx; i < schema.allOf.length; i++) {\n                result = z.intersection(result, convertSchema(schema.allOf[i], ctx));\n            }\n            baseSchema = result;\n        }\n    }\n    // Handle nullable (OpenAPI 3.0)\n    if (schema.nullable === true && ctx.version === \"openapi-3.0\") {\n        baseSchema = z.nullable(baseSchema);\n    }\n    // Handle readOnly\n    if (schema.readOnly === true) {\n        baseSchema = z.readonly(baseSchema);\n    }\n    // Apply `default` so it wraps the fully-composed schema. This ensures `parse(undefined) -> default` works regardless of which branch of `convertBaseSchema` produced the inner schema (enum/const/not/typed/etc.).\n    if (schema.default !== undefined) {\n        baseSchema = baseSchema.default(schema.default);\n    }\n    // Collect non-description annotation metadata into the user-supplied registry. Description is handled separately below via `.describe()` to preserve the contract that `schema.description` reads from globalRegistry.\n    const extraMeta = {};\n    const coreMetadataKeys = [\"$id\", \"id\", \"$comment\", \"$anchor\", \"$vocabulary\", \"$dynamicRef\", \"$dynamicAnchor\"];\n    for (const key of coreMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    const contentMetadataKeys = [\"contentEncoding\", \"contentMediaType\", \"contentSchema\"];\n    for (const key of contentMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    // `propertyNames` and `contains` are enforced by a guard, which `toJSONSchema` cannot infer, so the original keyword is carried as metadata to keep the round-trip lossless. Only where it was actually applied: on any other type it is inert, and on a `$ref` the metadata would land on the target every reference shares. A carried subschema is copied verbatim while the root `$defs` stay behind, so one holding a `$ref` is dropped rather than emitted as a dangling reference.\n    if (schema.type === \"object\" && schema.$ref === undefined) {\n        if (schema.propertyNames !== undefined && !containsRef(schema.propertyNames)) {\n            extraMeta.propertyNames = schema.propertyNames;\n        }\n        for (const key of [\"minProperties\", \"maxProperties\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    if (schema.type === \"array\" && schema.$ref === undefined) {\n        if (schema.contains !== undefined && !containsRef(schema.contains)) {\n            extraMeta.contains = schema.contains;\n        }\n        for (const key of [\"uniqueItems\", \"minContains\", \"maxContains\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    for (const key of Object.keys(schema)) {\n        if (!RECOGNIZED_KEYS.has(key)) {\n            assignProp(extraMeta, key, schema[key]);\n        }\n    }\n    if (Object.keys(extraMeta).length > 0) {\n        ctx.registry.add(baseSchema, extraMeta);\n    }\n    // Apply description last. `.describe()` clones the schema and sets `_zod.parent` on the clone, so registry lookups on the returned reference still resolve `extraMeta` via parent inheritance.\n    if (schema.description) {\n        baseSchema = baseSchema.describe(schema.description);\n    }\n    return baseSchema;\n}")
                                                                                    _stmt_stack[-1].append(value_843)
                                                                                    value_844 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_844)
                                                                                    value_845 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_845)
                                                                                    def value_846():
                                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                                            return unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                        def clone():
                                                                                            return value_846()
                                                                                        return _Function(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee, invoke, clone, state._function_code(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee), (state, ))
                                                                                    value_847 = _roots.keep(value_846())
                                                                                    value_848 = _Cell(value_847)
                                                                                    _stmt_stack[-1].append(value_848)
                                                                                    value_849 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_840, value_841, value_842, value_843, value_844, value_845, value_848)
                                                                                    _stmt_stack[-1].append(value_849)
                                                                                    value_850 = _Cell(value_849)
                                                                                    _stmt_stack[-1].append(value_850)
                                                                                    value_851 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                    _stmt_stack[-1].append(value_851)
                                                                                    value_852 = _Cell(value_851)
                                                                                    _stmt_stack[-1].append(value_852)
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_853 = local_t2p_l945_8ae1cd3c16_3.get()
                                                                                            _stmt_stack[-1].append(value_853)
                                                                                            value_854 = _Cell(value_853)
                                                                                            _stmt_stack[-1].append(value_854)
                                                                                            value_855 = _Cell("allOf")
                                                                                            _stmt_stack[-1].append(value_855)
                                                                                            value_856 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_854, value_855)
                                                                                            _stmt_stack[-1].append(value_856)
                                                                                            value_857 = _Cell(value_856)
                                                                                            _stmt_stack[-1].append(value_857)
                                                                                            value_858 = local_t2p_l1015_0e45ce844a_780.get()
                                                                                            _stmt_stack[-1].append(value_858)
                                                                                            value_859 = _Cell(value_858)
                                                                                            _stmt_stack[-1].append(value_859)
                                                                                            value_860 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_859)
                                                                                            _stmt_stack[-1].append(value_860)
                                                                                            value_861 = _Cell(value_860)
                                                                                            _stmt_stack[-1].append(value_861)
                                                                                            value_862 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_857, value_861)
                                                                                            _stmt_stack[-1].append(value_862)
                                                                                            value_863 = _Cell(value_862)
                                                                                            _stmt_stack[-1].append(value_863)
                                                                                            value_864 = local_t2p_l946_98d75d0a2a_4.get()
                                                                                            _stmt_stack[-1].append(value_864)
                                                                                            value_865 = _Cell(value_864)
                                                                                            _stmt_stack[-1].append(value_865)
                                                                                            value_866 = _roots.keep(_Vector([value_863, value_865], 2))
                                                                                            local_t2p_l1019_ac9ed1027f_866 = _roots.bind(_Cell(value_866))
                                                                                        value_868 = _roots.keep(local_t2p_l1019_ac9ed1027f_866)
                                                                                        value_869 = value_868
                                                                                    value_870 = _Cell(value_869)
                                                                                    _stmt_stack[-1].append(value_870)
                                                                                    value_871 = _Cell("convertSchema")
                                                                                    _stmt_stack[-1].append(value_871)
                                                                                    value_872 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_872)
                                                                                    value_873 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_850, value_852, value_870, value_871, value_872)
                                                                                    _stmt_stack[-1].append(value_873)
                                                                                    value_874 = _Cell(value_873)
                                                                                    _stmt_stack[-1].append(value_874)
                                                                                    value_875 = _roots.keep(_Vector([value_839, value_874], 2))
                                                                                    local_t2p_l1020_1030a3f7bd_875 = _roots.bind(_Cell(value_875))
                                                                                value_877 = _roots.keep(local_t2p_l1020_1030a3f7bd_875)
                                                                                value_878 = value_877
                                                                            value_879 = _Cell(value_878)
                                                                            _stmt_stack[-1].append(value_879)
                                                                            value_880 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_831, value_833, value_835, value_879)
                                                                            _stmt_stack[-1].append(value_880)
                                                                            value_881 = value_880
                                                                        local_t2p_l1021_4bcb4f8976_881 = value_881
                                                                        _roots.scopes[-1].append(local_t2p_l1021_4bcb4f8976_881)
                                                                    with _roots.heap.statement_context:
                                                                        value_883 = local_t2p_l1012_d9641f60b9_710.get()
                                                                        _stmt_stack[-1].append(value_883)
                                                                        value_884 = _Cell(value_883)
                                                                        _stmt_stack[-1].append(value_884)
                                                                        value_885 = local_t2p_l1021_4bcb4f8976_881
                                                                        value_886 = _Cell(value_885)
                                                                        _stmt_stack[-1].append(value_886)
                                                                        value_887 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_884, value_886)
                                                                    value_888 = local_t2p_l1021_4bcb4f8976_881
                                                                    value_889 = value_888
                                                                value_890 = _roots.keep(value_889)
                                                    value_811()
                                                except _Continue:
                                                    pass
                                                except _Break:
                                                    break
                                                try:
                                                    def value_891():
                                                        with _roots.heap.statement_context:
                                                            value_892 = local_t2p_l1015_0e45ce844a_780.get()
                                                            _stmt_stack[-1].append(value_892)
                                                            value_893 = _Cell(value_892)
                                                            _stmt_stack[-1].append(value_893)
                                                            value_894 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_893)
                                                            _stmt_stack[-1].append(value_894)
                                                            local_t2p_l1015_0e45ce844a_780.value = value_894
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_895 = local_t2p_l1015_0e45ce844a_780.get()
                                                                    _stmt_stack[-1].append(value_895)
                                                                    value_896 = _Cell(value_895)
                                                                    _stmt_stack[-1].append(value_896)
                                                                    value_897 = _Cell("i")
                                                                    _stmt_stack[-1].append(value_897)
                                                                    value_898 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_896, value_897)
                                                                    _stmt_stack[-1].append(value_898)
                                                                    value_899 = _Cell(value_898)
                                                                    _stmt_stack[-1].append(value_899)
                                                                    value_900 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_899)
                                                                    _stmt_stack[-1].append(value_900)
                                                                    local_t2p_l1022_a0269abee9_900 = value_900
                                                                    _roots.scopes[-1].append(local_t2p_l1022_a0269abee9_900)
                                                                with _roots.heap.statement_context:
                                                                    value_902 = local_t2p_l1022_a0269abee9_900
                                                                    value_903 = _Cell(value_902)
                                                                    _stmt_stack[-1].append(value_903)
                                                                    value_904 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_904)
                                                                    value_905 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_903, value_904)
                                                                    _stmt_stack[-1].append(value_905)
                                                                    local_t2p_l1023_c295018892_905 = value_905
                                                                    _roots.scopes[-1].append(local_t2p_l1023_c295018892_905)
                                                                with _roots.heap.statement_context:
                                                                    value_907 = local_t2p_l1015_0e45ce844a_780.get()
                                                                    _stmt_stack[-1].append(value_907)
                                                                    value_908 = _Cell(value_907)
                                                                    _stmt_stack[-1].append(value_908)
                                                                    value_909 = local_t2p_l1023_c295018892_905
                                                                    value_910 = _Cell(value_909)
                                                                    _stmt_stack[-1].append(value_910)
                                                                    value_911 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_908, value_910)
                                                                value_912 = local_t2p_l1022_a0269abee9_900
                                                                value_913 = value_912
                                                    value_891()
                                                except _Continue:
                                                    continue
                                                except _Break:
                                                    break
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        def value_914():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_915 = local_t2p_l1012_d9641f60b9_710.get()
                                                    _stmt_stack[-1].append(value_915)
                                                    value_916 = _Cell(value_915)
                                                    _stmt_stack[-1].append(value_916)
                                                    value_917 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_916)
                                                    _stmt_stack[-1].append(value_917)
                                                    local_t2p_l1024_b77f686448_917 = value_917
                                                    _roots.scopes[-1].append(local_t2p_l1024_b77f686448_917)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_919 = local_t2p_l947_dfaeb78d22_8.get()
                                                    _stmt_stack[-1].append(value_919)
                                                    value_920 = _Cell(value_919)
                                                    _stmt_stack[-1].append(value_920)
                                                    value_921 = local_t2p_l1024_b77f686448_917
                                                    value_922 = _Cell(value_921)
                                                    _stmt_stack[-1].append(value_922)
                                                    value_923 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_920, value_922)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_924 = local_t2p_l1024_b77f686448_917
                                                value_925 = value_924
                                            return value_925
                                        value_926 = _roots.keep(value_914())
                                        value_927 = value_926
                                except (_Return, _Thrown) as _stmt_error:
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_928 = local_t2p_l945_8ae1cd3c16_3.get()
                        _stmt_stack[-1].append(value_928)
                        value_929 = _Cell(value_928)
                        _stmt_stack[-1].append(value_929)
                        value_930 = _Cell("nullable")
                        _stmt_stack[-1].append(value_930)
                        value_931 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_929, value_930)
                        _stmt_stack[-1].append(value_931)
                        value_932 = _Cell(value_931)
                        _stmt_stack[-1].append(value_932)
                        value_933 = True
                        value_934 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_933,))
                        _stmt_stack[-1].append(value_934)
                        value_935 = _Cell(value_934)
                        _stmt_stack[-1].append(value_935)
                        value_936 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_932, value_935)
                        value_937 = value_936
                        value_938 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_937,))
                        _stmt_stack[-1].append(value_938)
                        local_t2p_l1025_d9659c70bd_938 = value_938
                        _roots.scopes[-1].append(local_t2p_l1025_d9659c70bd_938)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_940 = local_t2p_l1025_d9659c70bd_938
                    value_941 = _Cell(value_940)
                    _stmt_stack[-1].append(value_941)
                    value_942 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_941)
                    if value_942:
                        value_944 = local_t2p_l946_98d75d0a2a_4.get()
                        _stmt_stack[-1].append(value_944)
                        value_945 = _Cell(value_944)
                        _stmt_stack[-1].append(value_945)
                        value_946 = _Cell("version")
                        _stmt_stack[-1].append(value_946)
                        value_947 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_945, value_946)
                        _stmt_stack[-1].append(value_947)
                        value_948 = _Cell(value_947)
                        _stmt_stack[-1].append(value_948)
                        value_949 = "openapi-3.0"
                        value_950 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_949,))
                        _stmt_stack[-1].append(value_950)
                        value_951 = _Cell(value_950)
                        _stmt_stack[-1].append(value_951)
                        value_952 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_948, value_951)
                        value_953 = value_952
                        value_954 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_953,))
                        _stmt_stack[-1].append(value_954)
                        value_943 = value_954
                    else:
                        value_955 = local_t2p_l1025_d9659c70bd_938
                        value_943 = value_955
                    value_956 = _roots.keep(value_943)
                value_957 = _Cell(value_956)
                _stmt_stack[-1].append(value_957)
                value_958 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_957)
                if value_958:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_959 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588.get()
                                            _stmt_stack[-1].append(value_959)
                                            value_960 = _Cell(value_959)
                                            _stmt_stack[-1].append(value_960)
                                            value_961 = _Cell("z")
                                            _stmt_stack[-1].append(value_961)
                                            value_962 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_960, value_961)
                                            _stmt_stack[-1].append(value_962)
                                            local_t2p_l1026_e9986fd524_962 = value_962
                                            _roots.scopes[-1].append(local_t2p_l1026_e9986fd524_962)
                                        with _roots.heap.statement_context:
                                            value_964 = local_t2p_l1026_e9986fd524_962
                                            value_965 = _Cell(value_964)
                                            _stmt_stack[-1].append(value_965)
                                            value_966 = "nullable"
                                            value_967 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_966,))
                                            _stmt_stack[-1].append(value_967)
                                            value_968 = _Cell(value_967)
                                            _stmt_stack[-1].append(value_968)
                                            value_969 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_965, value_968)
                                            _stmt_stack[-1].append(value_969)
                                            local_t2p_l1027_13f322c0dc_969 = value_969
                                            _roots.scopes[-1].append(local_t2p_l1027_13f322c0dc_969)
                                        with _roots.heap.statement_context:
                                            value_971 = local_t2p_l1026_e9986fd524_962
                                            value_972 = _Cell(value_971)
                                            _stmt_stack[-1].append(value_972)
                                            value_973 = local_t2p_l1027_13f322c0dc_969
                                            value_974 = _Cell(value_973)
                                            _stmt_stack[-1].append(value_974)
                                            value_975 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_972, value_974)
                                            _stmt_stack[-1].append(value_975)
                                            local_t2p_l1028_479a90378c_975 = value_975
                                            _roots.scopes[-1].append(local_t2p_l1028_479a90378c_975)
                                        value_977 = local_t2p_l1028_479a90378c_975
                                        value_978 = _Cell(value_977)
                                        _stmt_stack[-1].append(value_978)
                                        value_979 = local_t2p_l1026_e9986fd524_962
                                        value_980 = _Cell(value_979)
                                        _stmt_stack[-1].append(value_980)
                                        value_981 = local_t2p_l1027_13f322c0dc_969
                                        value_982 = _Cell(value_981)
                                        _stmt_stack[-1].append(value_982)
                                        def value_983():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_984 = local_t2p_l947_dfaeb78d22_8.get()
                                                    _stmt_stack[-1].append(value_984)
                                                    value_985 = _Cell(value_984)
                                                    _stmt_stack[-1].append(value_985)
                                                    value_986 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_985)
                                                    _stmt_stack[-1].append(value_986)
                                                    value_987 = _Cell(value_986)
                                                    _stmt_stack[-1].append(value_987)
                                                    value_988 = _roots.keep(_Vector([value_987], 1))
                                                    local_t2p_l1029_2426763fb3_988 = _roots.bind(_Cell(value_988))
                                                value_990 = _roots.keep(local_t2p_l1029_2426763fb3_988)
                                                value_991 = value_990
                                            return value_991
                                        value_992 = _roots.keep(value_983())
                                        value_993 = _Cell(value_992)
                                        _stmt_stack[-1].append(value_993)
                                        value_994 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_978, value_980, value_982, value_993)
                                        _stmt_stack[-1].append(value_994)
                                        value_995 = value_994
                                    local_t2p_l1030_27ce635381_995 = value_995
                                    _roots.scopes[-1].append(local_t2p_l1030_27ce635381_995)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_997 = local_t2p_l947_dfaeb78d22_8.get()
                                    _stmt_stack[-1].append(value_997)
                                    value_998 = _Cell(value_997)
                                    _stmt_stack[-1].append(value_998)
                                    value_999 = local_t2p_l1030_27ce635381_995
                                    value_1000 = _Cell(value_999)
                                    _stmt_stack[-1].append(value_1000)
                                    value_1001 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_998, value_1000)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1002 = local_t2p_l1030_27ce635381_995
                                value_1003 = value_1002
                            value_1004 = _roots.keep(value_1003)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1005 = local_t2p_l945_8ae1cd3c16_3.get()
                _stmt_stack[-1].append(value_1005)
                value_1006 = _Cell(value_1005)
                _stmt_stack[-1].append(value_1006)
                value_1007 = _Cell("readOnly")
                _stmt_stack[-1].append(value_1007)
                value_1008 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1006, value_1007)
                _stmt_stack[-1].append(value_1008)
                value_1009 = _Cell(value_1008)
                _stmt_stack[-1].append(value_1009)
                value_1010 = True
                value_1011 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1010,))
                _stmt_stack[-1].append(value_1011)
                value_1012 = _Cell(value_1011)
                _stmt_stack[-1].append(value_1012)
                value_1013 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1009, value_1012)
                value_1014 = value_1013
                value_1015 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1014,))
                _stmt_stack[-1].append(value_1015)
                value_1016 = _Cell(value_1015)
                _stmt_stack[-1].append(value_1016)
                value_1017 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1016)
                if value_1017:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1018 = state.global____npm_cache_packages_e149b34141797f1bdf_d538e77588.get()
                                            _stmt_stack[-1].append(value_1018)
                                            value_1019 = _Cell(value_1018)
                                            _stmt_stack[-1].append(value_1019)
                                            value_1020 = _Cell("z")
                                            _stmt_stack[-1].append(value_1020)
                                            value_1021 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1019, value_1020)
                                            _stmt_stack[-1].append(value_1021)
                                            local_t2p_l1031_6529ea265b_1021 = value_1021
                                            _roots.scopes[-1].append(local_t2p_l1031_6529ea265b_1021)
                                        with _roots.heap.statement_context:
                                            value_1023 = local_t2p_l1031_6529ea265b_1021
                                            value_1024 = _Cell(value_1023)
                                            _stmt_stack[-1].append(value_1024)
                                            value_1025 = "readonly"
                                            value_1026 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1025,))
                                            _stmt_stack[-1].append(value_1026)
                                            value_1027 = _Cell(value_1026)
                                            _stmt_stack[-1].append(value_1027)
                                            value_1028 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1024, value_1027)
                                            _stmt_stack[-1].append(value_1028)
                                            local_t2p_l1032_ef2c76b35d_1028 = value_1028
                                            _roots.scopes[-1].append(local_t2p_l1032_ef2c76b35d_1028)
                                        with _roots.heap.statement_context:
                                            value_1030 = local_t2p_l1031_6529ea265b_1021
                                            value_1031 = _Cell(value_1030)
                                            _stmt_stack[-1].append(value_1031)
                                            value_1032 = local_t2p_l1032_ef2c76b35d_1028
                                            value_1033 = _Cell(value_1032)
                                            _stmt_stack[-1].append(value_1033)
                                            value_1034 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1031, value_1033)
                                            _stmt_stack[-1].append(value_1034)
                                            local_t2p_l1033_2226c52d3e_1034 = value_1034
                                            _roots.scopes[-1].append(local_t2p_l1033_2226c52d3e_1034)
                                        value_1036 = local_t2p_l1033_2226c52d3e_1034
                                        value_1037 = _Cell(value_1036)
                                        _stmt_stack[-1].append(value_1037)
                                        value_1038 = local_t2p_l1031_6529ea265b_1021
                                        value_1039 = _Cell(value_1038)
                                        _stmt_stack[-1].append(value_1039)
                                        value_1040 = local_t2p_l1032_ef2c76b35d_1028
                                        value_1041 = _Cell(value_1040)
                                        _stmt_stack[-1].append(value_1041)
                                        def value_1042():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_1043 = local_t2p_l947_dfaeb78d22_8.get()
                                                    _stmt_stack[-1].append(value_1043)
                                                    value_1044 = _Cell(value_1043)
                                                    _stmt_stack[-1].append(value_1044)
                                                    value_1045 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1044)
                                                    _stmt_stack[-1].append(value_1045)
                                                    value_1046 = _Cell(value_1045)
                                                    _stmt_stack[-1].append(value_1046)
                                                    value_1047 = _roots.keep(_Vector([value_1046], 1))
                                                    local_t2p_l1034_89709077ed_1047 = _roots.bind(_Cell(value_1047))
                                                value_1049 = _roots.keep(local_t2p_l1034_89709077ed_1047)
                                                value_1050 = value_1049
                                            return value_1050
                                        value_1051 = _roots.keep(value_1042())
                                        value_1052 = _Cell(value_1051)
                                        _stmt_stack[-1].append(value_1052)
                                        value_1053 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1037, value_1039, value_1041, value_1052)
                                        _stmt_stack[-1].append(value_1053)
                                        value_1054 = value_1053
                                    local_t2p_l1035_96afe2a29e_1054 = value_1054
                                    _roots.scopes[-1].append(local_t2p_l1035_96afe2a29e_1054)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1056 = local_t2p_l947_dfaeb78d22_8.get()
                                    _stmt_stack[-1].append(value_1056)
                                    value_1057 = _Cell(value_1056)
                                    _stmt_stack[-1].append(value_1057)
                                    value_1058 = local_t2p_l1035_96afe2a29e_1054
                                    value_1059 = _Cell(value_1058)
                                    _stmt_stack[-1].append(value_1059)
                                    value_1060 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1057, value_1059)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1061 = local_t2p_l1035_96afe2a29e_1054
                                value_1062 = value_1061
                            value_1063 = _roots.keep(value_1062)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1064 = local_t2p_l945_8ae1cd3c16_3.get()
                _stmt_stack[-1].append(value_1064)
                value_1065 = _Cell(value_1064)
                _stmt_stack[-1].append(value_1065)
                value_1066 = _Cell("default")
                _stmt_stack[-1].append(value_1066)
                value_1067 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1065, value_1066)
                _stmt_stack[-1].append(value_1067)
                value_1068 = _Cell(value_1067)
                _stmt_stack[-1].append(value_1068)
                value_1069 = _Cell("undefined")
                _stmt_stack[-1].append(value_1069)
                value_1070 = _Cell(True)
                _stmt_stack[-1].append(value_1070)
                value_1071 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1069, value_1070)
                _stmt_stack[-1].append(value_1071)
                value_1072 = _Cell(value_1071)
                _stmt_stack[-1].append(value_1072)
                value_1073 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1068, value_1072)
                value_1074 = not (value_1073)
                value_1075 = value_1074
                value_1076 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1075,))
                _stmt_stack[-1].append(value_1076)
                value_1077 = _Cell(value_1076)
                _stmt_stack[-1].append(value_1077)
                value_1078 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1077)
                if value_1078:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1079 = local_t2p_l947_dfaeb78d22_8.get()
                                            _stmt_stack[-1].append(value_1079)
                                            value_1080 = _Cell(value_1079)
                                            _stmt_stack[-1].append(value_1080)
                                            value_1081 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1080)
                                            _stmt_stack[-1].append(value_1081)
                                            local_t2p_l1036_fc230e2556_1081 = value_1081
                                            _roots.scopes[-1].append(local_t2p_l1036_fc230e2556_1081)
                                        with _roots.heap.statement_context:
                                            value_1083 = local_t2p_l1036_fc230e2556_1081
                                            value_1084 = _Cell(value_1083)
                                            _stmt_stack[-1].append(value_1084)
                                            value_1085 = "default"
                                            value_1086 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1085,))
                                            _stmt_stack[-1].append(value_1086)
                                            value_1087 = _Cell(value_1086)
                                            _stmt_stack[-1].append(value_1087)
                                            value_1088 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1084, value_1087)
                                            _stmt_stack[-1].append(value_1088)
                                            local_t2p_l1037_810c09e7d3_1088 = value_1088
                                            _roots.scopes[-1].append(local_t2p_l1037_810c09e7d3_1088)
                                        with _roots.heap.statement_context:
                                            value_1090 = local_t2p_l1036_fc230e2556_1081
                                            value_1091 = _Cell(value_1090)
                                            _stmt_stack[-1].append(value_1091)
                                            value_1092 = local_t2p_l1037_810c09e7d3_1088
                                            value_1093 = _Cell(value_1092)
                                            _stmt_stack[-1].append(value_1093)
                                            value_1094 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1091, value_1093)
                                            _stmt_stack[-1].append(value_1094)
                                            local_t2p_l1038_e517f62b16_1094 = value_1094
                                            _roots.scopes[-1].append(local_t2p_l1038_e517f62b16_1094)
                                        value_1096 = local_t2p_l1038_e517f62b16_1094
                                        value_1097 = _Cell(value_1096)
                                        _stmt_stack[-1].append(value_1097)
                                        value_1098 = local_t2p_l1036_fc230e2556_1081
                                        value_1099 = _Cell(value_1098)
                                        _stmt_stack[-1].append(value_1099)
                                        value_1100 = local_t2p_l1037_810c09e7d3_1088
                                        value_1101 = _Cell(value_1100)
                                        _stmt_stack[-1].append(value_1101)
                                        def value_1102():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_1103 = local_t2p_l945_8ae1cd3c16_3.get()
                                                    _stmt_stack[-1].append(value_1103)
                                                    value_1104 = _Cell(value_1103)
                                                    _stmt_stack[-1].append(value_1104)
                                                    value_1105 = _Cell("default")
                                                    _stmt_stack[-1].append(value_1105)
                                                    value_1106 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1104, value_1105)
                                                    _stmt_stack[-1].append(value_1106)
                                                    value_1107 = _Cell(value_1106)
                                                    _stmt_stack[-1].append(value_1107)
                                                    value_1108 = _roots.keep(_Vector([value_1107], 1))
                                                    local_t2p_l1039_1785849b0e_1108 = _roots.bind(_Cell(value_1108))
                                                value_1110 = _roots.keep(local_t2p_l1039_1785849b0e_1108)
                                                value_1111 = value_1110
                                            return value_1111
                                        value_1112 = _roots.keep(value_1102())
                                        value_1113 = _Cell(value_1112)
                                        _stmt_stack[-1].append(value_1113)
                                        value_1114 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1097, value_1099, value_1101, value_1113)
                                        _stmt_stack[-1].append(value_1114)
                                        value_1115 = value_1114
                                    local_t2p_l1040_4a3a623d6b_1115 = value_1115
                                    _roots.scopes[-1].append(local_t2p_l1040_4a3a623d6b_1115)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1117 = local_t2p_l947_dfaeb78d22_8.get()
                                    _stmt_stack[-1].append(value_1117)
                                    value_1118 = _Cell(value_1117)
                                    _stmt_stack[-1].append(value_1118)
                                    value_1119 = local_t2p_l1040_4a3a623d6b_1115
                                    value_1120 = _Cell(value_1119)
                                    _stmt_stack[-1].append(value_1120)
                                    value_1121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1118, value_1120)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1122 = local_t2p_l1040_4a3a623d6b_1115
                                value_1123 = value_1122
                            value_1124 = _roots.keep(value_1123)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1125 = local_t2p_l949_8b2ab5495f_16.get()
                _stmt_stack[-1].append(value_1125)
                value_1126 = _Cell(value_1125)
                _stmt_stack[-1].append(value_1126)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1127 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_1127)
                        local_t2p_l1041_ac7d1b4b58_1127 = value_1127
                        _roots.scopes[-1].append(local_t2p_l1041_ac7d1b4b58_1127)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1129 = local_t2p_l1041_ac7d1b4b58_1127
                    value_1130 = value_1129
                value_1131 = _Cell(value_1130)
                _stmt_stack[-1].append(value_1131)
                value_1132 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1126, value_1131)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1133 = local_t2p_l950_7de07bd2bf_20
                value_1134 = _Cell(value_1133)
                _stmt_stack[-1].append(value_1134)
                with _roots.heap.scope_context:
                    try:
                        value_1135 = "$id"
                        value_1136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1135,))
                        value_1137 = _Cell(value_1136)
                        value_1138 = "id"
                        value_1139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1138,))
                        value_1140 = _Cell(value_1139)
                        value_1141 = "$comment"
                        value_1142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1141,))
                        value_1143 = _Cell(value_1142)
                        value_1144 = "$anchor"
                        value_1145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1144,))
                        value_1146 = _Cell(value_1145)
                        value_1147 = "$vocabulary"
                        value_1148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1147,))
                        value_1149 = _Cell(value_1148)
                        value_1150 = "$dynamicRef"
                        value_1151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1150,))
                        value_1152 = _Cell(value_1151)
                        value_1153 = "$dynamicAnchor"
                        value_1154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1153,))
                        value_1155 = _Cell(value_1154)
                        value_1156 = _Vector([value_1137, value_1140, value_1143, value_1146, value_1149, value_1152, value_1155], 7)
                        local_t2p_l1042_a61ab5391d_1156 = _roots.bind(_Cell(value_1156))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1158 = _roots.keep(local_t2p_l1042_a61ab5391d_1156)
                    value_1159 = value_1158
                value_1160 = _Cell(value_1159)
                _stmt_stack[-1].append(value_1160)
                value_1161 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_1160)
                _stmt_stack[-1].append(value_1161)
                value_1162 = _Cell(value_1161)
                _stmt_stack[-1].append(value_1162)
                value_1163 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1134, value_1162)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_1164 = local_t2p_l950_7de07bd2bf_20
                        value_1165 = _Cell(value_1164)
                        _stmt_stack[-1].append(value_1165)
                        value_1166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1165)
                        _stmt_stack[-1].append(value_1166)
                        value_1167 = _Cell(value_1166)
                        _stmt_stack[-1].append(value_1167)
                        value_1168 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_1167)
                        _stmt_stack[-1].append(value_1168)
                        local_t2p_l1043_5ebca06a31_1168 = _roots.bind(_Cell(value_1168))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1170 = local_t2p_l1043_5ebca06a31_1168.get()
                        _stmt_stack[-1].append(value_1170)
                        value_1171 = _Cell(value_1170)
                        _stmt_stack[-1].append(value_1171)
                        value_1172 = _Cell(0.0)
                        _stmt_stack[-1].append(value_1172)
                        value_1173 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1171, value_1172)
                        local_t2p_l1044_8a09be45bd_1173 = value_1173
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1175 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_1177 = local_t2p_l1044_8a09be45bd_1173
                                            value_1178 = value_1177 >= 0.0
                                            value_1179 = value_1178
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_1179:
                                            break
                                        try:
                                            def value_1180():
                                                nonlocal local_t2p_l1044_8a09be45bd_1173
                                                _stmt_stack.append([])
                                                try:
                                                    value_1181 = local_t2p_l1043_5ebca06a31_1168.get()
                                                    _stmt_stack[-1].append(value_1181)
                                                    value_1182 = _Cell(value_1181)
                                                    _stmt_stack[-1].append(value_1182)
                                                    value_1183 = local_t2p_l1044_8a09be45bd_1173
                                                    value_1184 = _Cell(value_1183)
                                                    _stmt_stack[-1].append(value_1184)
                                                    value_1185 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_1182, value_1184)
                                                    _stmt_stack[-1].append(value_1185)
                                                    value_1186 = _Cell(value_1185)
                                                    _stmt_stack[-1].append(value_1186)
                                                    value_1187 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_1186)
                                                    local_t2p_l1045_ab2d5a769b_1187 = value_1187
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_1189 = local_t2p_l945_8ae1cd3c16_3.get()
                                                    _stmt_stack[-1].append(value_1189)
                                                    value_1190 = _Cell(value_1189)
                                                    _stmt_stack[-1].append(value_1190)
                                                    value_1191 = local_t2p_l1045_ab2d5a769b_1187
                                                    value_1192 = value_1191
                                                    value_1193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1192,))
                                                    _stmt_stack[-1].append(value_1193)
                                                    value_1194 = _Cell(value_1193)
                                                    _stmt_stack[-1].append(value_1194)
                                                    value_1195 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_1190, value_1194)
                                                    value_1196 = value_1195
                                                    value_1197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1196,))
                                                    _stmt_stack[-1].append(value_1197)
                                                    value_1198 = _Cell(value_1197)
                                                    _stmt_stack[-1].append(value_1198)
                                                    value_1199 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1198)
                                                    if value_1199:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1200 = local_t2p_l949_8b2ab5495f_16.get()
                                                                    _stmt_stack[-1].append(value_1200)
                                                                    value_1201 = _Cell(value_1200)
                                                                    _stmt_stack[-1].append(value_1201)
                                                                    value_1202 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1201)
                                                                    _stmt_stack[-1].append(value_1202)
                                                                    local_t2p_l1046_8a5979f102_1202 = value_1202
                                                                    _roots.scopes[-1].append(local_t2p_l1046_8a5979f102_1202)
                                                                try:
                                                                    value_1204 = local_t2p_l1045_ab2d5a769b_1187
                                                                    value_1205 = value_1204
                                                                    value_1206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1205,))
                                                                    local_t2p_l1047_ebda1aa032_1206 = value_1206
                                                                    _roots.scopes[-1].append(local_t2p_l1047_ebda1aa032_1206)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1208 = local_t2p_l945_8ae1cd3c16_3.get()
                                                                        _stmt_stack[-1].append(value_1208)
                                                                        value_1209 = _Cell(value_1208)
                                                                        _stmt_stack[-1].append(value_1209)
                                                                        value_1210 = local_t2p_l1045_ab2d5a769b_1187
                                                                        value_1211 = value_1210
                                                                        value_1212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1211,))
                                                                        _stmt_stack[-1].append(value_1212)
                                                                        value_1213 = _Cell(value_1212)
                                                                        _stmt_stack[-1].append(value_1213)
                                                                        value_1214 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1209, value_1213)
                                                                        _stmt_stack[-1].append(value_1214)
                                                                        local_t2p_l1048_766e164b27_1214 = value_1214
                                                                        _roots.scopes[-1].append(local_t2p_l1048_766e164b27_1214)
                                                                    with _roots.heap.statement_context:
                                                                        value_1216 = local_t2p_l1046_8a5979f102_1202
                                                                        value_1217 = _Cell(value_1216)
                                                                        _stmt_stack[-1].append(value_1217)
                                                                        value_1218 = local_t2p_l1047_ebda1aa032_1206
                                                                        value_1219 = _Cell(value_1218)
                                                                        _stmt_stack[-1].append(value_1219)
                                                                        value_1220 = local_t2p_l1048_766e164b27_1214
                                                                        value_1221 = _Cell(value_1220)
                                                                        _stmt_stack[-1].append(value_1221)
                                                                        value_1222 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_1222)
                                                                        value_1223 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1217, value_1219, value_1221, value_1222)
                                                                    value_1224 = local_t2p_l1048_766e164b27_1214
                                                                    value_1225 = value_1224
                                                                value_1226 = _roots.keep(value_1225)
                                                    else:
                                                        pass
                                            value_1180()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_1227():
                                                nonlocal local_t2p_l1044_8a09be45bd_1173
                                                _stmt_stack.append([])
                                                try:
                                                    value_1228 = local_t2p_l1043_5ebca06a31_1168.get()
                                                    _stmt_stack[-1].append(value_1228)
                                                    value_1229 = _Cell(value_1228)
                                                    _stmt_stack[-1].append(value_1229)
                                                    value_1230 = local_t2p_l1044_8a09be45bd_1173
                                                    value_1231 = value_1230 + 1.0
                                                    value_1232 = _Cell(value_1231)
                                                    _stmt_stack[-1].append(value_1232)
                                                    value_1233 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1229, value_1232)
                                                    local_t2p_l1044_8a09be45bd_1173 = value_1233
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_1227()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_1176:
                                if value_1176.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1049_1a0bc7ea77_1233 = _roots.bind(_Cell(value_1176.value))
                                        with _roots.heap.statement_context:
                                            value_1235 = None
                                            try:
                                                try:
                                                    def value_1237():
                                                        nonlocal local_t2p_l1044_8a09be45bd_1173
                                                        with _roots.heap.statement_context:
                                                            value_1238 = local_t2p_l1043_5ebca06a31_1168.get()
                                                            _stmt_stack[-1].append(value_1238)
                                                            value_1239 = _Cell(value_1238)
                                                            _stmt_stack[-1].append(value_1239)
                                                            value_1240 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1239)
                                                    value_1237()
                                                except _Thrown as value_1236:
                                                    if value_1236.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1050_c6e972a369_1240 = _roots.bind(_Cell(value_1236.value))
                                                    else:
                                                        raise
                                            except BaseException as value_1236:
                                                value_1235 = value_1236
                                            if not isinstance(value_1235, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_1235):
                                                        pass
                                                except BaseException as value_1236:
                                                    value_1235 = value_1236
                                            if value_1235 is not None:
                                                raise value_1235
                                        _stmt_stack.append([])
                                        try:
                                            value_1242 = local_t2p_l1049_1a0bc7ea77_1233.get()
                                            _stmt_stack[-1].append(value_1242)
                                            raise _Thrown("_exception_e18b50ad06c684", value_1242, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_1176:
                            value_1175 = value_1176
                        if not isinstance(value_1175, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_1175):
                                    _stmt_stack.append([])
                                    try:
                                        value_1243 = local_t2p_l1043_5ebca06a31_1168.get()
                                        _stmt_stack[-1].append(value_1243)
                                        value_1244 = _Cell(value_1243)
                                        _stmt_stack[-1].append(value_1244)
                                        value_1245 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1244)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_1176:
                                value_1175 = value_1176
                        if value_1175 is not None:
                            raise value_1175
            _stmt_stack.append([])
            try:
                value_1246 = local_t2p_l951_11288e5c97_24
                value_1247 = _Cell(value_1246)
                _stmt_stack[-1].append(value_1247)
                with _roots.heap.scope_context:
                    try:
                        value_1248 = "contentEncoding"
                        value_1249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1248,))
                        value_1250 = _Cell(value_1249)
                        value_1251 = "contentMediaType"
                        value_1252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1251,))
                        value_1253 = _Cell(value_1252)
                        value_1254 = "contentSchema"
                        value_1255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1254,))
                        value_1256 = _Cell(value_1255)
                        value_1257 = _Vector([value_1250, value_1253, value_1256], 3)
                        local_t2p_l1051_c275c7fbfe_1257 = _roots.bind(_Cell(value_1257))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1259 = _roots.keep(local_t2p_l1051_c275c7fbfe_1257)
                    value_1260 = value_1259
                value_1261 = _Cell(value_1260)
                _stmt_stack[-1].append(value_1261)
                value_1262 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_1261)
                _stmt_stack[-1].append(value_1262)
                value_1263 = _Cell(value_1262)
                _stmt_stack[-1].append(value_1263)
                value_1264 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1247, value_1263)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_1265 = local_t2p_l951_11288e5c97_24
                        value_1266 = _Cell(value_1265)
                        _stmt_stack[-1].append(value_1266)
                        value_1267 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1266)
                        _stmt_stack[-1].append(value_1267)
                        value_1268 = _Cell(value_1267)
                        _stmt_stack[-1].append(value_1268)
                        value_1269 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_1268)
                        _stmt_stack[-1].append(value_1269)
                        local_t2p_l1052_78b45c0cec_1269 = _roots.bind(_Cell(value_1269))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1271 = local_t2p_l1052_78b45c0cec_1269.get()
                        _stmt_stack[-1].append(value_1271)
                        value_1272 = _Cell(value_1271)
                        _stmt_stack[-1].append(value_1272)
                        value_1273 = _Cell(0.0)
                        _stmt_stack[-1].append(value_1273)
                        value_1274 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1272, value_1273)
                        local_t2p_l1053_2918442e62_1274 = value_1274
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1276 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_1278 = local_t2p_l1053_2918442e62_1274
                                            value_1279 = value_1278 >= 0.0
                                            value_1280 = value_1279
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_1280:
                                            break
                                        try:
                                            def value_1281():
                                                nonlocal local_t2p_l1053_2918442e62_1274
                                                _stmt_stack.append([])
                                                try:
                                                    value_1282 = local_t2p_l1052_78b45c0cec_1269.get()
                                                    _stmt_stack[-1].append(value_1282)
                                                    value_1283 = _Cell(value_1282)
                                                    _stmt_stack[-1].append(value_1283)
                                                    value_1284 = local_t2p_l1053_2918442e62_1274
                                                    value_1285 = _Cell(value_1284)
                                                    _stmt_stack[-1].append(value_1285)
                                                    value_1286 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_1283, value_1285)
                                                    _stmt_stack[-1].append(value_1286)
                                                    value_1287 = _Cell(value_1286)
                                                    _stmt_stack[-1].append(value_1287)
                                                    value_1288 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_1287)
                                                    local_t2p_l1054_6d22659b4b_1288 = value_1288
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_1290 = local_t2p_l945_8ae1cd3c16_3.get()
                                                    _stmt_stack[-1].append(value_1290)
                                                    value_1291 = _Cell(value_1290)
                                                    _stmt_stack[-1].append(value_1291)
                                                    value_1292 = local_t2p_l1054_6d22659b4b_1288
                                                    value_1293 = value_1292
                                                    value_1294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1293,))
                                                    _stmt_stack[-1].append(value_1294)
                                                    value_1295 = _Cell(value_1294)
                                                    _stmt_stack[-1].append(value_1295)
                                                    value_1296 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_1291, value_1295)
                                                    value_1297 = value_1296
                                                    value_1298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1297,))
                                                    _stmt_stack[-1].append(value_1298)
                                                    value_1299 = _Cell(value_1298)
                                                    _stmt_stack[-1].append(value_1299)
                                                    value_1300 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1299)
                                                    if value_1300:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1301 = local_t2p_l949_8b2ab5495f_16.get()
                                                                    _stmt_stack[-1].append(value_1301)
                                                                    value_1302 = _Cell(value_1301)
                                                                    _stmt_stack[-1].append(value_1302)
                                                                    value_1303 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1302)
                                                                    _stmt_stack[-1].append(value_1303)
                                                                    local_t2p_l1055_c754651b30_1303 = value_1303
                                                                    _roots.scopes[-1].append(local_t2p_l1055_c754651b30_1303)
                                                                try:
                                                                    value_1305 = local_t2p_l1054_6d22659b4b_1288
                                                                    value_1306 = value_1305
                                                                    value_1307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1306,))
                                                                    local_t2p_l1056_07a6cac437_1307 = value_1307
                                                                    _roots.scopes[-1].append(local_t2p_l1056_07a6cac437_1307)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1309 = local_t2p_l945_8ae1cd3c16_3.get()
                                                                        _stmt_stack[-1].append(value_1309)
                                                                        value_1310 = _Cell(value_1309)
                                                                        _stmt_stack[-1].append(value_1310)
                                                                        value_1311 = local_t2p_l1054_6d22659b4b_1288
                                                                        value_1312 = value_1311
                                                                        value_1313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1312,))
                                                                        _stmt_stack[-1].append(value_1313)
                                                                        value_1314 = _Cell(value_1313)
                                                                        _stmt_stack[-1].append(value_1314)
                                                                        value_1315 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1310, value_1314)
                                                                        _stmt_stack[-1].append(value_1315)
                                                                        local_t2p_l1057_38a370793d_1315 = value_1315
                                                                        _roots.scopes[-1].append(local_t2p_l1057_38a370793d_1315)
                                                                    with _roots.heap.statement_context:
                                                                        value_1317 = local_t2p_l1055_c754651b30_1303
                                                                        value_1318 = _Cell(value_1317)
                                                                        _stmt_stack[-1].append(value_1318)
                                                                        value_1319 = local_t2p_l1056_07a6cac437_1307
                                                                        value_1320 = _Cell(value_1319)
                                                                        _stmt_stack[-1].append(value_1320)
                                                                        value_1321 = local_t2p_l1057_38a370793d_1315
                                                                        value_1322 = _Cell(value_1321)
                                                                        _stmt_stack[-1].append(value_1322)
                                                                        value_1323 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_1323)
                                                                        value_1324 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1318, value_1320, value_1322, value_1323)
                                                                    value_1325 = local_t2p_l1057_38a370793d_1315
                                                                    value_1326 = value_1325
                                                                value_1327 = _roots.keep(value_1326)
                                                    else:
                                                        pass
                                            value_1281()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_1328():
                                                nonlocal local_t2p_l1053_2918442e62_1274
                                                _stmt_stack.append([])
                                                try:
                                                    value_1329 = local_t2p_l1052_78b45c0cec_1269.get()
                                                    _stmt_stack[-1].append(value_1329)
                                                    value_1330 = _Cell(value_1329)
                                                    _stmt_stack[-1].append(value_1330)
                                                    value_1331 = local_t2p_l1053_2918442e62_1274
                                                    value_1332 = value_1331 + 1.0
                                                    value_1333 = _Cell(value_1332)
                                                    _stmt_stack[-1].append(value_1333)
                                                    value_1334 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1330, value_1333)
                                                    local_t2p_l1053_2918442e62_1274 = value_1334
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_1328()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_1277:
                                if value_1277.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1058_45c2ad1b1e_1334 = _roots.bind(_Cell(value_1277.value))
                                        with _roots.heap.statement_context:
                                            value_1336 = None
                                            try:
                                                try:
                                                    def value_1338():
                                                        nonlocal local_t2p_l1053_2918442e62_1274
                                                        with _roots.heap.statement_context:
                                                            value_1339 = local_t2p_l1052_78b45c0cec_1269.get()
                                                            _stmt_stack[-1].append(value_1339)
                                                            value_1340 = _Cell(value_1339)
                                                            _stmt_stack[-1].append(value_1340)
                                                            value_1341 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1340)
                                                    value_1338()
                                                except _Thrown as value_1337:
                                                    if value_1337.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1059_28710943fe_1341 = _roots.bind(_Cell(value_1337.value))
                                                    else:
                                                        raise
                                            except BaseException as value_1337:
                                                value_1336 = value_1337
                                            if not isinstance(value_1336, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_1336):
                                                        pass
                                                except BaseException as value_1337:
                                                    value_1336 = value_1337
                                            if value_1336 is not None:
                                                raise value_1336
                                        _stmt_stack.append([])
                                        try:
                                            value_1343 = local_t2p_l1058_45c2ad1b1e_1334.get()
                                            _stmt_stack[-1].append(value_1343)
                                            raise _Thrown("_exception_e18b50ad06c684", value_1343, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_1277:
                            value_1276 = value_1277
                        if not isinstance(value_1276, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_1276):
                                    _stmt_stack.append([])
                                    try:
                                        value_1344 = local_t2p_l1052_78b45c0cec_1269.get()
                                        _stmt_stack[-1].append(value_1344)
                                        value_1345 = _Cell(value_1344)
                                        _stmt_stack[-1].append(value_1345)
                                        value_1346 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1345)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_1277:
                                value_1276 = value_1277
                        if value_1276 is not None:
                            raise value_1276
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1347 = local_t2p_l945_8ae1cd3c16_3.get()
                        _stmt_stack[-1].append(value_1347)
                        value_1348 = _Cell(value_1347)
                        _stmt_stack[-1].append(value_1348)
                        value_1349 = _Cell("type")
                        _stmt_stack[-1].append(value_1349)
                        value_1350 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1348, value_1349)
                        _stmt_stack[-1].append(value_1350)
                        value_1351 = _Cell(value_1350)
                        _stmt_stack[-1].append(value_1351)
                        value_1352 = "object"
                        value_1353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1352,))
                        _stmt_stack[-1].append(value_1353)
                        value_1354 = _Cell(value_1353)
                        _stmt_stack[-1].append(value_1354)
                        value_1355 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1351, value_1354)
                        value_1356 = value_1355
                        value_1357 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1356,))
                        _stmt_stack[-1].append(value_1357)
                        local_t2p_l1060_b52a25be5c_1357 = value_1357
                        _roots.scopes[-1].append(local_t2p_l1060_b52a25be5c_1357)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1359 = local_t2p_l1060_b52a25be5c_1357
                    value_1360 = _Cell(value_1359)
                    _stmt_stack[-1].append(value_1360)
                    value_1361 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1360)
                    if value_1361:
                        value_1363 = local_t2p_l945_8ae1cd3c16_3.get()
                        _stmt_stack[-1].append(value_1363)
                        value_1364 = _Cell(value_1363)
                        _stmt_stack[-1].append(value_1364)
                        value_1365 = _Cell("$ref")
                        _stmt_stack[-1].append(value_1365)
                        value_1366 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1364, value_1365)
                        _stmt_stack[-1].append(value_1366)
                        value_1367 = _Cell(value_1366)
                        _stmt_stack[-1].append(value_1367)
                        value_1368 = _Cell("undefined")
                        _stmt_stack[-1].append(value_1368)
                        value_1369 = _Cell(True)
                        _stmt_stack[-1].append(value_1369)
                        value_1370 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1368, value_1369)
                        _stmt_stack[-1].append(value_1370)
                        value_1371 = _Cell(value_1370)
                        _stmt_stack[-1].append(value_1371)
                        value_1372 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1367, value_1371)
                        value_1373 = value_1372
                        value_1374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1373,))
                        _stmt_stack[-1].append(value_1374)
                        value_1362 = value_1374
                    else:
                        value_1375 = local_t2p_l1060_b52a25be5c_1357
                        value_1362 = value_1375
                    value_1376 = _roots.keep(value_1362)
                value_1377 = _Cell(value_1376)
                _stmt_stack[-1].append(value_1377)
                value_1378 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1377)
                if value_1378:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_1379 = local_t2p_l945_8ae1cd3c16_3.get()
                                _stmt_stack[-1].append(value_1379)
                                value_1380 = _Cell(value_1379)
                                _stmt_stack[-1].append(value_1380)
                                value_1381 = _Cell("propertyNames")
                                _stmt_stack[-1].append(value_1381)
                                value_1382 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1380, value_1381)
                                _stmt_stack[-1].append(value_1382)
                                value_1383 = _Cell(value_1382)
                                _stmt_stack[-1].append(value_1383)
                                value_1384 = _Cell("undefined")
                                _stmt_stack[-1].append(value_1384)
                                value_1385 = _Cell(True)
                                _stmt_stack[-1].append(value_1385)
                                value_1386 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1384, value_1385)
                                _stmt_stack[-1].append(value_1386)
                                value_1387 = _Cell(value_1386)
                                _stmt_stack[-1].append(value_1387)
                                value_1388 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1383, value_1387)
                                value_1389 = not (value_1388)
                                value_1390 = value_1389
                                value_1391 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1390,))
                                _stmt_stack[-1].append(value_1391)
                                local_t2p_l1061_5e89641294_1391 = value_1391
                                _roots.scopes[-1].append(local_t2p_l1061_5e89641294_1391)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1393 = local_t2p_l1061_5e89641294_1391
                            value_1394 = _Cell(value_1393)
                            _stmt_stack[-1].append(value_1394)
                            value_1395 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1394)
                            if value_1395:
                                value_1397 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:8247")
                                _stmt_stack[-1].append(value_1397)
                                value_1398 = _Cell("containsRef")
                                _stmt_stack[-1].append(value_1398)
                                value_1399 = _Cell(1.0)
                                _stmt_stack[-1].append(value_1399)
                                value_1400 = _Cell("function containsRef(value) {\n    if (typeof value !== \"object\" || value === null)\n        return false;\n    if (Array.isArray(value))\n        return value.some(containsRef);\n    if (typeof value.$ref === \"string\")\n        return true;\n    return Object.entries(value).some(([key, sub]) => {\n        if (SCHEMA_KEYWORDS.has(key))\n            return containsRef(sub);\n        if (!SCHEMA_MAP_KEYWORDS.has(key) || typeof sub !== \"object\" || sub === null)\n            return false;\n        return Object.values(sub).some(containsRef);\n    });\n}")
                                _stmt_stack[-1].append(value_1400)
                                value_1401 = _Cell(True)
                                _stmt_stack[-1].append(value_1401)
                                value_1402 = _Cell(True)
                                _stmt_stack[-1].append(value_1402)
                                def value_1403():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_1403()
                                    return _Function(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4, invoke, clone, state._function_code(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4), (state, ))
                                value_1404 = _roots.keep(value_1403())
                                value_1405 = _Cell(value_1404)
                                _stmt_stack[-1].append(value_1405)
                                value_1406 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1397, value_1398, value_1399, value_1400, value_1401, value_1402, value_1405)
                                _stmt_stack[-1].append(value_1406)
                                value_1407 = _Cell(value_1406)
                                _stmt_stack[-1].append(value_1407)
                                value_1408 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_1408)
                                value_1409 = _Cell(value_1408)
                                _stmt_stack[-1].append(value_1409)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_1410 = local_t2p_l945_8ae1cd3c16_3.get()
                                        _stmt_stack[-1].append(value_1410)
                                        value_1411 = _Cell(value_1410)
                                        _stmt_stack[-1].append(value_1411)
                                        value_1412 = _Cell("propertyNames")
                                        _stmt_stack[-1].append(value_1412)
                                        value_1413 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1411, value_1412)
                                        _stmt_stack[-1].append(value_1413)
                                        value_1414 = _Cell(value_1413)
                                        _stmt_stack[-1].append(value_1414)
                                        value_1415 = _roots.keep(_Vector([value_1414], 1))
                                        local_t2p_l1062_6b4fc901c6_1415 = _roots.bind(_Cell(value_1415))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1417 = _roots.keep(local_t2p_l1062_6b4fc901c6_1415)
                                    value_1418 = value_1417
                                value_1419 = _Cell(value_1418)
                                _stmt_stack[-1].append(value_1419)
                                value_1420 = _Cell("containsRef")
                                _stmt_stack[-1].append(value_1420)
                                value_1421 = _Cell(True)
                                _stmt_stack[-1].append(value_1421)
                                value_1422 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1407, value_1409, value_1419, value_1420, value_1421)
                                _stmt_stack[-1].append(value_1422)
                                value_1423 = _Cell(value_1422)
                                _stmt_stack[-1].append(value_1423)
                                value_1424 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1423)
                                value_1425 = not (value_1424)
                                value_1426 = value_1425
                                value_1427 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1426,))
                                _stmt_stack[-1].append(value_1427)
                                value_1396 = value_1427
                            else:
                                value_1428 = local_t2p_l1061_5e89641294_1391
                                value_1396 = value_1428
                            value_1429 = _roots.keep(value_1396)
                        value_1430 = _Cell(value_1429)
                        _stmt_stack[-1].append(value_1430)
                        value_1431 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1430)
                        if value_1431:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_1432 = local_t2p_l949_8b2ab5495f_16.get()
                                        _stmt_stack[-1].append(value_1432)
                                        value_1433 = _Cell(value_1432)
                                        _stmt_stack[-1].append(value_1433)
                                        value_1434 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1433)
                                        _stmt_stack[-1].append(value_1434)
                                        local_t2p_l1063_0832bcb60b_1434 = value_1434
                                        _roots.scopes[-1].append(local_t2p_l1063_0832bcb60b_1434)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_1436 = "propertyNames"
                                        value_1437 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1436,))
                                        local_t2p_l1064_86bb99a3f7_1437 = value_1437
                                        _roots.scopes[-1].append(local_t2p_l1064_86bb99a3f7_1437)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_1439 = local_t2p_l945_8ae1cd3c16_3.get()
                                            _stmt_stack[-1].append(value_1439)
                                            value_1440 = _Cell(value_1439)
                                            _stmt_stack[-1].append(value_1440)
                                            value_1441 = _Cell("propertyNames")
                                            _stmt_stack[-1].append(value_1441)
                                            value_1442 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1440, value_1441)
                                            _stmt_stack[-1].append(value_1442)
                                            local_t2p_l1065_b6437e2bdf_1442 = value_1442
                                            _roots.scopes[-1].append(local_t2p_l1065_b6437e2bdf_1442)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_1444 = local_t2p_l1063_0832bcb60b_1434
                                            value_1445 = _Cell(value_1444)
                                            _stmt_stack[-1].append(value_1445)
                                            value_1446 = local_t2p_l1064_86bb99a3f7_1437
                                            value_1447 = _Cell(value_1446)
                                            _stmt_stack[-1].append(value_1447)
                                            value_1448 = local_t2p_l1065_b6437e2bdf_1442
                                            value_1449 = _Cell(value_1448)
                                            _stmt_stack[-1].append(value_1449)
                                            value_1450 = _Cell(True)
                                            _stmt_stack[-1].append(value_1450)
                                            value_1451 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1445, value_1447, value_1449, value_1450)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_1452 = local_t2p_l1065_b6437e2bdf_1442
                                        value_1453 = value_1452
                                    value_1454 = _roots.keep(value_1453)
                            except (_Return, _Thrown) as _stmt_error:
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
                                        value_1455 = "minProperties"
                                        value_1456 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1455,))
                                        value_1457 = _Cell(value_1456)
                                        value_1458 = "maxProperties"
                                        value_1459 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1458,))
                                        value_1460 = _Cell(value_1459)
                                        value_1461 = _Vector([value_1457, value_1460], 2)
                                        local_t2p_l1066_a9cef2f0ee_1461 = _roots.bind(_Cell(value_1461))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1463 = _roots.keep(local_t2p_l1066_a9cef2f0ee_1461)
                                    value_1464 = value_1463
                                value_1465 = _Cell(value_1464)
                                _stmt_stack[-1].append(value_1465)
                                value_1466 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_1465)
                                _stmt_stack[-1].append(value_1466)
                                value_1467 = _Cell(value_1466)
                                _stmt_stack[-1].append(value_1467)
                                value_1468 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_1467)
                                _stmt_stack[-1].append(value_1468)
                                local_t2p_l1067_c3e4b71e2a_1468 = _roots.bind(_Cell(value_1468))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1470 = local_t2p_l1067_c3e4b71e2a_1468.get()
                                _stmt_stack[-1].append(value_1470)
                                value_1471 = _Cell(value_1470)
                                _stmt_stack[-1].append(value_1471)
                                value_1472 = _Cell(0.0)
                                _stmt_stack[-1].append(value_1472)
                                value_1473 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1471, value_1472)
                                local_t2p_l1068_9c6f4a6a20_1473 = value_1473
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_1475 = None
                                try:
                                    try:
                                        def value_1477():
                                            nonlocal local_t2p_l1068_9c6f4a6a20_1473
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_1478 = local_t2p_l1068_9c6f4a6a20_1473
                                                        value_1479 = value_1478 >= 0.0
                                                        value_1480 = value_1479
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_1480:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_1481 = local_t2p_l1067_c3e4b71e2a_1468.get()
                                                            _stmt_stack[-1].append(value_1481)
                                                            value_1482 = _Cell(value_1481)
                                                            _stmt_stack[-1].append(value_1482)
                                                            value_1483 = local_t2p_l1068_9c6f4a6a20_1473
                                                            value_1484 = _Cell(value_1483)
                                                            _stmt_stack[-1].append(value_1484)
                                                            value_1485 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_1482, value_1484)
                                                            _stmt_stack[-1].append(value_1485)
                                                            value_1486 = _Cell(value_1485)
                                                            _stmt_stack[-1].append(value_1486)
                                                            value_1487 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_1486)
                                                            local_t2p_l1069_35e641afb9_1487 = value_1487
                                                        with _roots.heap.statement_context:
                                                            value_1489 = local_t2p_l945_8ae1cd3c16_3.get()
                                                            _stmt_stack[-1].append(value_1489)
                                                            value_1490 = _Cell(value_1489)
                                                            _stmt_stack[-1].append(value_1490)
                                                            value_1491 = local_t2p_l1069_35e641afb9_1487
                                                            value_1492 = value_1491
                                                            value_1493 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1492,))
                                                            _stmt_stack[-1].append(value_1493)
                                                            value_1494 = _Cell(value_1493)
                                                            _stmt_stack[-1].append(value_1494)
                                                            value_1495 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1490, value_1494)
                                                            _stmt_stack[-1].append(value_1495)
                                                            value_1496 = _Cell(value_1495)
                                                            _stmt_stack[-1].append(value_1496)
                                                            value_1497 = _Cell("undefined")
                                                            _stmt_stack[-1].append(value_1497)
                                                            value_1498 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1498)
                                                            value_1499 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1497, value_1498)
                                                            _stmt_stack[-1].append(value_1499)
                                                            value_1500 = _Cell(value_1499)
                                                            _stmt_stack[-1].append(value_1500)
                                                            value_1501 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1496, value_1500)
                                                            value_1502 = not (value_1501)
                                                            value_1503 = value_1502
                                                            value_1504 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1503,))
                                                            _stmt_stack[-1].append(value_1504)
                                                            value_1505 = _Cell(value_1504)
                                                            _stmt_stack[-1].append(value_1505)
                                                            value_1506 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1505)
                                                            if value_1506:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1507 = local_t2p_l949_8b2ab5495f_16.get()
                                                                            _stmt_stack[-1].append(value_1507)
                                                                            value_1508 = _Cell(value_1507)
                                                                            _stmt_stack[-1].append(value_1508)
                                                                            value_1509 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1508)
                                                                            _stmt_stack[-1].append(value_1509)
                                                                            local_t2p_l1070_222e61ecf2_1509 = value_1509
                                                                            _roots.scopes[-1].append(local_t2p_l1070_222e61ecf2_1509)
                                                                        try:
                                                                            value_1511 = local_t2p_l1069_35e641afb9_1487
                                                                            value_1512 = value_1511
                                                                            value_1513 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1512,))
                                                                            local_t2p_l1071_f0f9021633_1513 = value_1513
                                                                            _roots.scopes[-1].append(local_t2p_l1071_f0f9021633_1513)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_1515 = local_t2p_l945_8ae1cd3c16_3.get()
                                                                                _stmt_stack[-1].append(value_1515)
                                                                                value_1516 = _Cell(value_1515)
                                                                                _stmt_stack[-1].append(value_1516)
                                                                                value_1517 = local_t2p_l1069_35e641afb9_1487
                                                                                value_1518 = value_1517
                                                                                value_1519 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1518,))
                                                                                _stmt_stack[-1].append(value_1519)
                                                                                value_1520 = _Cell(value_1519)
                                                                                _stmt_stack[-1].append(value_1520)
                                                                                value_1521 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1516, value_1520)
                                                                                _stmt_stack[-1].append(value_1521)
                                                                                local_t2p_l1072_381d99d455_1521 = value_1521
                                                                                _roots.scopes[-1].append(local_t2p_l1072_381d99d455_1521)
                                                                            with _roots.heap.statement_context:
                                                                                value_1523 = local_t2p_l1070_222e61ecf2_1509
                                                                                value_1524 = _Cell(value_1523)
                                                                                _stmt_stack[-1].append(value_1524)
                                                                                value_1525 = local_t2p_l1071_f0f9021633_1513
                                                                                value_1526 = _Cell(value_1525)
                                                                                _stmt_stack[-1].append(value_1526)
                                                                                value_1527 = local_t2p_l1072_381d99d455_1521
                                                                                value_1528 = _Cell(value_1527)
                                                                                _stmt_stack[-1].append(value_1528)
                                                                                value_1529 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_1529)
                                                                                value_1530 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1524, value_1526, value_1528, value_1529)
                                                                            value_1531 = local_t2p_l1072_381d99d455_1521
                                                                            value_1532 = value_1531
                                                                        value_1533 = _roots.keep(value_1532)
                                                            else:
                                                                pass
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_1534 = local_t2p_l1067_c3e4b71e2a_1468.get()
                                                            _stmt_stack[-1].append(value_1534)
                                                            value_1535 = _Cell(value_1534)
                                                            _stmt_stack[-1].append(value_1535)
                                                            value_1536 = local_t2p_l1068_9c6f4a6a20_1473
                                                            value_1537 = value_1536 + 1.0
                                                            value_1538 = _Cell(value_1537)
                                                            _stmt_stack[-1].append(value_1538)
                                                            value_1539 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1535, value_1538)
                                                            local_t2p_l1068_9c6f4a6a20_1473 = value_1539
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_1477()
                                    except _Thrown as value_1476:
                                        if value_1476.type_key == "_exception_e18b50ad06c684":
                                            with _roots.heap.scope_context:
                                                local_t2p_l1073_d3f4cd62d8_1539 = _roots.bind(_Cell(value_1476.value))
                                                with _roots.heap.statement_context:
                                                    value_1541 = None
                                                    try:
                                                        try:
                                                            def value_1543():
                                                                nonlocal local_t2p_l1068_9c6f4a6a20_1473
                                                                with _roots.heap.statement_context:
                                                                    value_1544 = local_t2p_l1067_c3e4b71e2a_1468.get()
                                                                    _stmt_stack[-1].append(value_1544)
                                                                    value_1545 = _Cell(value_1544)
                                                                    _stmt_stack[-1].append(value_1545)
                                                                    value_1546 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1545)
                                                            value_1543()
                                                        except _Thrown as value_1542:
                                                            if value_1542.type_key == "_exception_e18b50ad06c684":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l1074_a84142884e_1546 = _roots.bind(_Cell(value_1542.value))
                                                            else:
                                                                raise
                                                    except BaseException as value_1542:
                                                        value_1541 = value_1542
                                                    if not isinstance(value_1541, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_1541):
                                                                pass
                                                        except BaseException as value_1542:
                                                            value_1541 = value_1542
                                                    if value_1541 is not None:
                                                        raise value_1541
                                                _stmt_stack.append([])
                                                try:
                                                    value_1548 = local_t2p_l1073_d3f4cd62d8_1539.get()
                                                    _stmt_stack[-1].append(value_1548)
                                                    raise _Thrown("_exception_e18b50ad06c684", value_1548, True)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                except BaseException as value_1476:
                                    value_1475 = value_1476
                                if not isinstance(value_1475, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_1475):
                                            def value_1549():
                                                nonlocal local_t2p_l1068_9c6f4a6a20_1473
                                                _stmt_stack.append([])
                                                try:
                                                    value_1550 = local_t2p_l1067_c3e4b71e2a_1468.get()
                                                    _stmt_stack[-1].append(value_1550)
                                                    value_1551 = _Cell(value_1550)
                                                    _stmt_stack[-1].append(value_1551)
                                                    value_1552 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1551)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_1549()
                                    except BaseException as value_1476:
                                        value_1475 = value_1476
                                if value_1475 is not None:
                                    raise value_1475
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1553 = local_t2p_l945_8ae1cd3c16_3.get()
                        _stmt_stack[-1].append(value_1553)
                        value_1554 = _Cell(value_1553)
                        _stmt_stack[-1].append(value_1554)
                        value_1555 = _Cell("type")
                        _stmt_stack[-1].append(value_1555)
                        value_1556 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1554, value_1555)
                        _stmt_stack[-1].append(value_1556)
                        value_1557 = _Cell(value_1556)
                        _stmt_stack[-1].append(value_1557)
                        value_1558 = "array"
                        value_1559 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1558,))
                        _stmt_stack[-1].append(value_1559)
                        value_1560 = _Cell(value_1559)
                        _stmt_stack[-1].append(value_1560)
                        value_1561 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1557, value_1560)
                        value_1562 = value_1561
                        value_1563 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1562,))
                        _stmt_stack[-1].append(value_1563)
                        local_t2p_l1075_ffeb29e619_1563 = value_1563
                        _roots.scopes[-1].append(local_t2p_l1075_ffeb29e619_1563)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1565 = local_t2p_l1075_ffeb29e619_1563
                    value_1566 = _Cell(value_1565)
                    _stmt_stack[-1].append(value_1566)
                    value_1567 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1566)
                    if value_1567:
                        value_1569 = local_t2p_l945_8ae1cd3c16_3.get()
                        _stmt_stack[-1].append(value_1569)
                        value_1570 = _Cell(value_1569)
                        _stmt_stack[-1].append(value_1570)
                        value_1571 = _Cell("$ref")
                        _stmt_stack[-1].append(value_1571)
                        value_1572 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1570, value_1571)
                        _stmt_stack[-1].append(value_1572)
                        value_1573 = _Cell(value_1572)
                        _stmt_stack[-1].append(value_1573)
                        value_1574 = _Cell("undefined")
                        _stmt_stack[-1].append(value_1574)
                        value_1575 = _Cell(True)
                        _stmt_stack[-1].append(value_1575)
                        value_1576 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1574, value_1575)
                        _stmt_stack[-1].append(value_1576)
                        value_1577 = _Cell(value_1576)
                        _stmt_stack[-1].append(value_1577)
                        value_1578 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1573, value_1577)
                        value_1579 = value_1578
                        value_1580 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1579,))
                        _stmt_stack[-1].append(value_1580)
                        value_1568 = value_1580
                    else:
                        value_1581 = local_t2p_l1075_ffeb29e619_1563
                        value_1568 = value_1581
                    value_1582 = _roots.keep(value_1568)
                value_1583 = _Cell(value_1582)
                _stmt_stack[-1].append(value_1583)
                value_1584 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1583)
                if value_1584:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_1585 = local_t2p_l945_8ae1cd3c16_3.get()
                                _stmt_stack[-1].append(value_1585)
                                value_1586 = _Cell(value_1585)
                                _stmt_stack[-1].append(value_1586)
                                value_1587 = _Cell("contains")
                                _stmt_stack[-1].append(value_1587)
                                value_1588 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1586, value_1587)
                                _stmt_stack[-1].append(value_1588)
                                value_1589 = _Cell(value_1588)
                                _stmt_stack[-1].append(value_1589)
                                value_1590 = _Cell("undefined")
                                _stmt_stack[-1].append(value_1590)
                                value_1591 = _Cell(True)
                                _stmt_stack[-1].append(value_1591)
                                value_1592 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1590, value_1591)
                                _stmt_stack[-1].append(value_1592)
                                value_1593 = _Cell(value_1592)
                                _stmt_stack[-1].append(value_1593)
                                value_1594 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1589, value_1593)
                                value_1595 = not (value_1594)
                                value_1596 = value_1595
                                value_1597 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1596,))
                                _stmt_stack[-1].append(value_1597)
                                local_t2p_l1076_f52cbb6b74_1597 = value_1597
                                _roots.scopes[-1].append(local_t2p_l1076_f52cbb6b74_1597)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1599 = local_t2p_l1076_f52cbb6b74_1597
                            value_1600 = _Cell(value_1599)
                            _stmt_stack[-1].append(value_1600)
                            value_1601 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1600)
                            if value_1601:
                                value_1603 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:8247")
                                _stmt_stack[-1].append(value_1603)
                                value_1604 = _Cell("containsRef")
                                _stmt_stack[-1].append(value_1604)
                                value_1605 = _Cell(1.0)
                                _stmt_stack[-1].append(value_1605)
                                value_1606 = _Cell("function containsRef(value) {\n    if (typeof value !== \"object\" || value === null)\n        return false;\n    if (Array.isArray(value))\n        return value.some(containsRef);\n    if (typeof value.$ref === \"string\")\n        return true;\n    return Object.entries(value).some(([key, sub]) => {\n        if (SCHEMA_KEYWORDS.has(key))\n            return containsRef(sub);\n        if (!SCHEMA_MAP_KEYWORDS.has(key) || typeof sub !== \"object\" || sub === null)\n            return false;\n        return Object.values(sub).some(containsRef);\n    });\n}")
                                _stmt_stack[-1].append(value_1606)
                                value_1607 = _Cell(True)
                                _stmt_stack[-1].append(value_1607)
                                value_1608 = _Cell(True)
                                _stmt_stack[-1].append(value_1608)
                                def value_1609():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_1609()
                                    return _Function(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4, invoke, clone, state._function_code(unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_0f15f322d4), (state, ))
                                value_1610 = _roots.keep(value_1609())
                                value_1611 = _Cell(value_1610)
                                _stmt_stack[-1].append(value_1611)
                                value_1612 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1603, value_1604, value_1605, value_1606, value_1607, value_1608, value_1611)
                                _stmt_stack[-1].append(value_1612)
                                value_1613 = _Cell(value_1612)
                                _stmt_stack[-1].append(value_1613)
                                value_1614 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_1614)
                                value_1615 = _Cell(value_1614)
                                _stmt_stack[-1].append(value_1615)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_1616 = local_t2p_l945_8ae1cd3c16_3.get()
                                        _stmt_stack[-1].append(value_1616)
                                        value_1617 = _Cell(value_1616)
                                        _stmt_stack[-1].append(value_1617)
                                        value_1618 = _Cell("contains")
                                        _stmt_stack[-1].append(value_1618)
                                        value_1619 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1617, value_1618)
                                        _stmt_stack[-1].append(value_1619)
                                        value_1620 = _Cell(value_1619)
                                        _stmt_stack[-1].append(value_1620)
                                        value_1621 = _roots.keep(_Vector([value_1620], 1))
                                        local_t2p_l1077_62f6da52b6_1621 = _roots.bind(_Cell(value_1621))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1623 = _roots.keep(local_t2p_l1077_62f6da52b6_1621)
                                    value_1624 = value_1623
                                value_1625 = _Cell(value_1624)
                                _stmt_stack[-1].append(value_1625)
                                value_1626 = _Cell("containsRef")
                                _stmt_stack[-1].append(value_1626)
                                value_1627 = _Cell(True)
                                _stmt_stack[-1].append(value_1627)
                                value_1628 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1613, value_1615, value_1625, value_1626, value_1627)
                                _stmt_stack[-1].append(value_1628)
                                value_1629 = _Cell(value_1628)
                                _stmt_stack[-1].append(value_1629)
                                value_1630 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1629)
                                value_1631 = not (value_1630)
                                value_1632 = value_1631
                                value_1633 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1632,))
                                _stmt_stack[-1].append(value_1633)
                                value_1602 = value_1633
                            else:
                                value_1634 = local_t2p_l1076_f52cbb6b74_1597
                                value_1602 = value_1634
                            value_1635 = _roots.keep(value_1602)
                        value_1636 = _Cell(value_1635)
                        _stmt_stack[-1].append(value_1636)
                        value_1637 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1636)
                        if value_1637:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_1638 = local_t2p_l949_8b2ab5495f_16.get()
                                        _stmt_stack[-1].append(value_1638)
                                        value_1639 = _Cell(value_1638)
                                        _stmt_stack[-1].append(value_1639)
                                        value_1640 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1639)
                                        _stmt_stack[-1].append(value_1640)
                                        local_t2p_l1078_67d9741ce8_1640 = value_1640
                                        _roots.scopes[-1].append(local_t2p_l1078_67d9741ce8_1640)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_1642 = "contains"
                                        value_1643 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1642,))
                                        local_t2p_l1079_9cc8432b89_1643 = value_1643
                                        _roots.scopes[-1].append(local_t2p_l1079_9cc8432b89_1643)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_1645 = local_t2p_l945_8ae1cd3c16_3.get()
                                            _stmt_stack[-1].append(value_1645)
                                            value_1646 = _Cell(value_1645)
                                            _stmt_stack[-1].append(value_1646)
                                            value_1647 = _Cell("contains")
                                            _stmt_stack[-1].append(value_1647)
                                            value_1648 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1646, value_1647)
                                            _stmt_stack[-1].append(value_1648)
                                            local_t2p_l1080_1e6d6bb388_1648 = value_1648
                                            _roots.scopes[-1].append(local_t2p_l1080_1e6d6bb388_1648)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_1650 = local_t2p_l1078_67d9741ce8_1640
                                            value_1651 = _Cell(value_1650)
                                            _stmt_stack[-1].append(value_1651)
                                            value_1652 = local_t2p_l1079_9cc8432b89_1643
                                            value_1653 = _Cell(value_1652)
                                            _stmt_stack[-1].append(value_1653)
                                            value_1654 = local_t2p_l1080_1e6d6bb388_1648
                                            value_1655 = _Cell(value_1654)
                                            _stmt_stack[-1].append(value_1655)
                                            value_1656 = _Cell(True)
                                            _stmt_stack[-1].append(value_1656)
                                            value_1657 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1651, value_1653, value_1655, value_1656)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_1658 = local_t2p_l1080_1e6d6bb388_1648
                                        value_1659 = value_1658
                                    value_1660 = _roots.keep(value_1659)
                            except (_Return, _Thrown) as _stmt_error:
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
                                        value_1661 = "uniqueItems"
                                        value_1662 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1661,))
                                        value_1663 = _Cell(value_1662)
                                        value_1664 = "minContains"
                                        value_1665 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1664,))
                                        value_1666 = _Cell(value_1665)
                                        value_1667 = "maxContains"
                                        value_1668 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1667,))
                                        value_1669 = _Cell(value_1668)
                                        value_1670 = _Vector([value_1663, value_1666, value_1669], 3)
                                        local_t2p_l1081_3a73078b19_1670 = _roots.bind(_Cell(value_1670))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1672 = _roots.keep(local_t2p_l1081_3a73078b19_1670)
                                    value_1673 = value_1672
                                value_1674 = _Cell(value_1673)
                                _stmt_stack[-1].append(value_1674)
                                value_1675 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_1674)
                                _stmt_stack[-1].append(value_1675)
                                value_1676 = _Cell(value_1675)
                                _stmt_stack[-1].append(value_1676)
                                value_1677 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_1676)
                                _stmt_stack[-1].append(value_1677)
                                local_t2p_l1082_f5e6d694dc_1677 = _roots.bind(_Cell(value_1677))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1679 = local_t2p_l1082_f5e6d694dc_1677.get()
                                _stmt_stack[-1].append(value_1679)
                                value_1680 = _Cell(value_1679)
                                _stmt_stack[-1].append(value_1680)
                                value_1681 = _Cell(0.0)
                                _stmt_stack[-1].append(value_1681)
                                value_1682 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1680, value_1681)
                                local_t2p_l1083_5432959034_1682 = value_1682
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_1684 = None
                                try:
                                    try:
                                        def value_1686():
                                            nonlocal local_t2p_l1083_5432959034_1682
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_1687 = local_t2p_l1083_5432959034_1682
                                                        value_1688 = value_1687 >= 0.0
                                                        value_1689 = value_1688
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_1689:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_1690 = local_t2p_l1082_f5e6d694dc_1677.get()
                                                            _stmt_stack[-1].append(value_1690)
                                                            value_1691 = _Cell(value_1690)
                                                            _stmt_stack[-1].append(value_1691)
                                                            value_1692 = local_t2p_l1083_5432959034_1682
                                                            value_1693 = _Cell(value_1692)
                                                            _stmt_stack[-1].append(value_1693)
                                                            value_1694 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_1691, value_1693)
                                                            _stmt_stack[-1].append(value_1694)
                                                            value_1695 = _Cell(value_1694)
                                                            _stmt_stack[-1].append(value_1695)
                                                            value_1696 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_1695)
                                                            local_t2p_l1084_e30b5e190e_1696 = value_1696
                                                        with _roots.heap.statement_context:
                                                            value_1698 = local_t2p_l945_8ae1cd3c16_3.get()
                                                            _stmt_stack[-1].append(value_1698)
                                                            value_1699 = _Cell(value_1698)
                                                            _stmt_stack[-1].append(value_1699)
                                                            value_1700 = local_t2p_l1084_e30b5e190e_1696
                                                            value_1701 = value_1700
                                                            value_1702 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1701,))
                                                            _stmt_stack[-1].append(value_1702)
                                                            value_1703 = _Cell(value_1702)
                                                            _stmt_stack[-1].append(value_1703)
                                                            value_1704 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1699, value_1703)
                                                            _stmt_stack[-1].append(value_1704)
                                                            value_1705 = _Cell(value_1704)
                                                            _stmt_stack[-1].append(value_1705)
                                                            value_1706 = _Cell("undefined")
                                                            _stmt_stack[-1].append(value_1706)
                                                            value_1707 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1707)
                                                            value_1708 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1706, value_1707)
                                                            _stmt_stack[-1].append(value_1708)
                                                            value_1709 = _Cell(value_1708)
                                                            _stmt_stack[-1].append(value_1709)
                                                            value_1710 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1705, value_1709)
                                                            value_1711 = not (value_1710)
                                                            value_1712 = value_1711
                                                            value_1713 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1712,))
                                                            _stmt_stack[-1].append(value_1713)
                                                            value_1714 = _Cell(value_1713)
                                                            _stmt_stack[-1].append(value_1714)
                                                            value_1715 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1714)
                                                            if value_1715:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1716 = local_t2p_l949_8b2ab5495f_16.get()
                                                                            _stmt_stack[-1].append(value_1716)
                                                                            value_1717 = _Cell(value_1716)
                                                                            _stmt_stack[-1].append(value_1717)
                                                                            value_1718 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1717)
                                                                            _stmt_stack[-1].append(value_1718)
                                                                            local_t2p_l1085_1218bcd9c5_1718 = value_1718
                                                                            _roots.scopes[-1].append(local_t2p_l1085_1218bcd9c5_1718)
                                                                        try:
                                                                            value_1720 = local_t2p_l1084_e30b5e190e_1696
                                                                            value_1721 = value_1720
                                                                            value_1722 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1721,))
                                                                            local_t2p_l1086_57a3be4a1d_1722 = value_1722
                                                                            _roots.scopes[-1].append(local_t2p_l1086_57a3be4a1d_1722)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_1724 = local_t2p_l945_8ae1cd3c16_3.get()
                                                                                _stmt_stack[-1].append(value_1724)
                                                                                value_1725 = _Cell(value_1724)
                                                                                _stmt_stack[-1].append(value_1725)
                                                                                value_1726 = local_t2p_l1084_e30b5e190e_1696
                                                                                value_1727 = value_1726
                                                                                value_1728 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1727,))
                                                                                _stmt_stack[-1].append(value_1728)
                                                                                value_1729 = _Cell(value_1728)
                                                                                _stmt_stack[-1].append(value_1729)
                                                                                value_1730 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1725, value_1729)
                                                                                _stmt_stack[-1].append(value_1730)
                                                                                local_t2p_l1087_3316335c97_1730 = value_1730
                                                                                _roots.scopes[-1].append(local_t2p_l1087_3316335c97_1730)
                                                                            with _roots.heap.statement_context:
                                                                                value_1732 = local_t2p_l1085_1218bcd9c5_1718
                                                                                value_1733 = _Cell(value_1732)
                                                                                _stmt_stack[-1].append(value_1733)
                                                                                value_1734 = local_t2p_l1086_57a3be4a1d_1722
                                                                                value_1735 = _Cell(value_1734)
                                                                                _stmt_stack[-1].append(value_1735)
                                                                                value_1736 = local_t2p_l1087_3316335c97_1730
                                                                                value_1737 = _Cell(value_1736)
                                                                                _stmt_stack[-1].append(value_1737)
                                                                                value_1738 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_1738)
                                                                                value_1739 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1733, value_1735, value_1737, value_1738)
                                                                            value_1740 = local_t2p_l1087_3316335c97_1730
                                                                            value_1741 = value_1740
                                                                        value_1742 = _roots.keep(value_1741)
                                                            else:
                                                                pass
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_1743 = local_t2p_l1082_f5e6d694dc_1677.get()
                                                            _stmt_stack[-1].append(value_1743)
                                                            value_1744 = _Cell(value_1743)
                                                            _stmt_stack[-1].append(value_1744)
                                                            value_1745 = local_t2p_l1083_5432959034_1682
                                                            value_1746 = value_1745 + 1.0
                                                            value_1747 = _Cell(value_1746)
                                                            _stmt_stack[-1].append(value_1747)
                                                            value_1748 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1744, value_1747)
                                                            local_t2p_l1083_5432959034_1682 = value_1748
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_1686()
                                    except _Thrown as value_1685:
                                        if value_1685.type_key == "_exception_e18b50ad06c684":
                                            with _roots.heap.scope_context:
                                                local_t2p_l1088_6ec90a5108_1748 = _roots.bind(_Cell(value_1685.value))
                                                with _roots.heap.statement_context:
                                                    value_1750 = None
                                                    try:
                                                        try:
                                                            def value_1752():
                                                                nonlocal local_t2p_l1083_5432959034_1682
                                                                with _roots.heap.statement_context:
                                                                    value_1753 = local_t2p_l1082_f5e6d694dc_1677.get()
                                                                    _stmt_stack[-1].append(value_1753)
                                                                    value_1754 = _Cell(value_1753)
                                                                    _stmt_stack[-1].append(value_1754)
                                                                    value_1755 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1754)
                                                            value_1752()
                                                        except _Thrown as value_1751:
                                                            if value_1751.type_key == "_exception_e18b50ad06c684":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l1089_a8052eb324_1755 = _roots.bind(_Cell(value_1751.value))
                                                            else:
                                                                raise
                                                    except BaseException as value_1751:
                                                        value_1750 = value_1751
                                                    if not isinstance(value_1750, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_1750):
                                                                pass
                                                        except BaseException as value_1751:
                                                            value_1750 = value_1751
                                                    if value_1750 is not None:
                                                        raise value_1750
                                                _stmt_stack.append([])
                                                try:
                                                    value_1757 = local_t2p_l1088_6ec90a5108_1748.get()
                                                    _stmt_stack[-1].append(value_1757)
                                                    raise _Thrown("_exception_e18b50ad06c684", value_1757, True)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                except BaseException as value_1685:
                                    value_1684 = value_1685
                                if not isinstance(value_1684, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_1684):
                                            def value_1758():
                                                nonlocal local_t2p_l1083_5432959034_1682
                                                _stmt_stack.append([])
                                                try:
                                                    value_1759 = local_t2p_l1082_f5e6d694dc_1677.get()
                                                    _stmt_stack[-1].append(value_1759)
                                                    value_1760 = _Cell(value_1759)
                                                    _stmt_stack[-1].append(value_1760)
                                                    value_1761 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1760)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_1758()
                                    except BaseException as value_1685:
                                        value_1684 = value_1685
                                if value_1684 is not None:
                                    raise value_1684
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_1762 = _Cell("Object")
                                _stmt_stack[-1].append(value_1762)
                                value_1763 = _Cell(True)
                                _stmt_stack[-1].append(value_1763)
                                value_1764 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1762, value_1763)
                                _stmt_stack[-1].append(value_1764)
                                local_t2p_l1090_04032e6ced_1764 = value_1764
                                _roots.scopes[-1].append(local_t2p_l1090_04032e6ced_1764)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1766 = local_t2p_l1090_04032e6ced_1764
                                value_1767 = _Cell(value_1766)
                                _stmt_stack[-1].append(value_1767)
                                value_1768 = "keys"
                                value_1769 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1768,))
                                _stmt_stack[-1].append(value_1769)
                                value_1770 = _Cell(value_1769)
                                _stmt_stack[-1].append(value_1770)
                                value_1771 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1767, value_1770)
                                _stmt_stack[-1].append(value_1771)
                                local_t2p_l1091_b2f5ec971b_1771 = value_1771
                                _roots.scopes[-1].append(local_t2p_l1091_b2f5ec971b_1771)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1773 = local_t2p_l1090_04032e6ced_1764
                                value_1774 = _Cell(value_1773)
                                _stmt_stack[-1].append(value_1774)
                                value_1775 = local_t2p_l1091_b2f5ec971b_1771
                                value_1776 = _Cell(value_1775)
                                _stmt_stack[-1].append(value_1776)
                                value_1777 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1774, value_1776)
                                _stmt_stack[-1].append(value_1777)
                                local_t2p_l1092_b1d9b8ff39_1777 = value_1777
                                _roots.scopes[-1].append(local_t2p_l1092_b1d9b8ff39_1777)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1779 = local_t2p_l1092_b1d9b8ff39_1777
                            value_1780 = _Cell(value_1779)
                            _stmt_stack[-1].append(value_1780)
                            value_1781 = local_t2p_l1090_04032e6ced_1764
                            value_1782 = _Cell(value_1781)
                            _stmt_stack[-1].append(value_1782)
                            value_1783 = local_t2p_l1091_b2f5ec971b_1771
                            value_1784 = _Cell(value_1783)
                            _stmt_stack[-1].append(value_1784)
                            with _roots.heap.scope_context:
                                try:
                                    value_1785 = local_t2p_l945_8ae1cd3c16_3.get()
                                    value_1786 = _Cell(value_1785)
                                    value_1787 = _Vector([value_1786], 1)
                                    local_t2p_l1093_c475a4fb51_1787 = _roots.bind(_Cell(value_1787))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1789 = _roots.keep(local_t2p_l1093_c475a4fb51_1787)
                                value_1790 = value_1789
                            value_1791 = _Cell(value_1790)
                            _stmt_stack[-1].append(value_1791)
                            value_1792 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1780, value_1782, value_1784, value_1791)
                            _stmt_stack[-1].append(value_1792)
                            value_1793 = value_1792
                        value_1794 = _Cell(value_1793)
                        _stmt_stack[-1].append(value_1794)
                        value_1795 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_1794)
                        _stmt_stack[-1].append(value_1795)
                        local_t2p_l1094_94c0690383_1795 = _roots.bind(_Cell(value_1795))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1797 = local_t2p_l1094_94c0690383_1795.get()
                        _stmt_stack[-1].append(value_1797)
                        value_1798 = _Cell(value_1797)
                        _stmt_stack[-1].append(value_1798)
                        value_1799 = _Cell(0.0)
                        _stmt_stack[-1].append(value_1799)
                        value_1800 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1798, value_1799)
                        local_t2p_l1095_baf5403672_1800 = value_1800
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_1802 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_1804 = local_t2p_l1095_baf5403672_1800
                                            value_1805 = value_1804 >= 0.0
                                            value_1806 = value_1805
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_1806:
                                            break
                                        try:
                                            def value_1807():
                                                nonlocal local_t2p_l1095_baf5403672_1800
                                                _stmt_stack.append([])
                                                try:
                                                    value_1808 = local_t2p_l1094_94c0690383_1795.get()
                                                    _stmt_stack[-1].append(value_1808)
                                                    value_1809 = _Cell(value_1808)
                                                    _stmt_stack[-1].append(value_1809)
                                                    value_1810 = local_t2p_l1095_baf5403672_1800
                                                    value_1811 = _Cell(value_1810)
                                                    _stmt_stack[-1].append(value_1811)
                                                    value_1812 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_1809, value_1811)
                                                    _stmt_stack[-1].append(value_1812)
                                                    value_1813 = _Cell(value_1812)
                                                    _stmt_stack[-1].append(value_1813)
                                                    value_1814 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_1813)
                                                    local_t2p_l1096_5d05e007d6_1814 = value_1814
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                            value_1816 = state.global____npm_cache_packages_e149b34141797f1bdf_a5883a048e.get()
                                                            _stmt_stack[-1].append(value_1816)
                                                            value_1817 = _Cell(value_1816)
                                                            _stmt_stack[-1].append(value_1817)
                                                            value_1818 = _Cell("RECOGNIZED_KEYS")
                                                            _stmt_stack[-1].append(value_1818)
                                                            value_1819 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1817, value_1818)
                                                            _stmt_stack[-1].append(value_1819)
                                                            local_t2p_l1097_e0f447ecb2_1819 = value_1819
                                                            _roots.scopes[-1].append(local_t2p_l1097_e0f447ecb2_1819)
                                                        with _roots.heap.statement_context:
                                                            value_1821 = local_t2p_l1097_e0f447ecb2_1819
                                                            value_1822 = _Cell(value_1821)
                                                            _stmt_stack[-1].append(value_1822)
                                                            value_1823 = "has"
                                                            value_1824 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1823,))
                                                            _stmt_stack[-1].append(value_1824)
                                                            value_1825 = _Cell(value_1824)
                                                            _stmt_stack[-1].append(value_1825)
                                                            value_1826 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1822, value_1825)
                                                            _stmt_stack[-1].append(value_1826)
                                                            local_t2p_l1098_5d247c8d0c_1826 = value_1826
                                                            _roots.scopes[-1].append(local_t2p_l1098_5d247c8d0c_1826)
                                                        with _roots.heap.statement_context:
                                                            value_1828 = local_t2p_l1097_e0f447ecb2_1819
                                                            value_1829 = _Cell(value_1828)
                                                            _stmt_stack[-1].append(value_1829)
                                                            value_1830 = local_t2p_l1098_5d247c8d0c_1826
                                                            value_1831 = _Cell(value_1830)
                                                            _stmt_stack[-1].append(value_1831)
                                                            value_1832 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1829, value_1831)
                                                            _stmt_stack[-1].append(value_1832)
                                                            local_t2p_l1099_8ad209721c_1832 = value_1832
                                                            _roots.scopes[-1].append(local_t2p_l1099_8ad209721c_1832)
                                                        value_1834 = local_t2p_l1099_8ad209721c_1832
                                                        value_1835 = _Cell(value_1834)
                                                        _stmt_stack[-1].append(value_1835)
                                                        value_1836 = local_t2p_l1097_e0f447ecb2_1819
                                                        value_1837 = _Cell(value_1836)
                                                        _stmt_stack[-1].append(value_1837)
                                                        value_1838 = local_t2p_l1098_5d247c8d0c_1826
                                                        value_1839 = _Cell(value_1838)
                                                        _stmt_stack[-1].append(value_1839)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_1840 = local_t2p_l1096_5d05e007d6_1814
                                                                value_1841 = value_1840
                                                                value_1842 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1841,))
                                                                value_1843 = _Cell(value_1842)
                                                                value_1844 = _Vector([value_1843], 1)
                                                                local_t2p_l1100_f951e1fb31_1844 = _roots.bind(_Cell(value_1844))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_1846 = _roots.keep(local_t2p_l1100_f951e1fb31_1844)
                                                            value_1847 = value_1846
                                                        value_1848 = _Cell(value_1847)
                                                        _stmt_stack[-1].append(value_1848)
                                                        value_1849 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1835, value_1837, value_1839, value_1848)
                                                        _stmt_stack[-1].append(value_1849)
                                                        value_1850 = value_1849
                                                    value_1851 = _Cell(value_1850)
                                                    _stmt_stack[-1].append(value_1851)
                                                    value_1852 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1851)
                                                    value_1853 = not (value_1852)
                                                    value_1854 = value_1853
                                                    value_1855 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1854,))
                                                    _stmt_stack[-1].append(value_1855)
                                                    value_1856 = _Cell(value_1855)
                                                    _stmt_stack[-1].append(value_1856)
                                                    value_1857 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1856)
                                                    if value_1857:
                                                        with _roots.heap.statement_context:
                                                            value_1858 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                            _stmt_stack[-1].append(value_1858)
                                                            value_1859 = _Cell(value_1858)
                                                            _stmt_stack[-1].append(value_1859)
                                                            value_1860 = _Cell("assignProp")
                                                            _stmt_stack[-1].append(value_1860)
                                                            value_1861 = _Cell("assignProp")
                                                            _stmt_stack[-1].append(value_1861)
                                                            value_1862 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_1859, value_1860, value_1861)
                                                            _stmt_stack[-1].append(value_1862)
                                                            value_1863 = _Cell(value_1862)
                                                            _stmt_stack[-1].append(value_1863)
                                                            value_1864 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1864)
                                                            value_1865 = _Cell(value_1864)
                                                            _stmt_stack[-1].append(value_1865)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1866 = local_t2p_l949_8b2ab5495f_16.get()
                                                                    _stmt_stack[-1].append(value_1866)
                                                                    value_1867 = _Cell(value_1866)
                                                                    _stmt_stack[-1].append(value_1867)
                                                                    value_1868 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1867)
                                                                    _stmt_stack[-1].append(value_1868)
                                                                    value_1869 = _Cell(value_1868)
                                                                    _stmt_stack[-1].append(value_1869)
                                                                    value_1870 = local_t2p_l1096_5d05e007d6_1814
                                                                    value_1871 = value_1870
                                                                    value_1872 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1871,))
                                                                    _stmt_stack[-1].append(value_1872)
                                                                    value_1873 = _Cell(value_1872)
                                                                    _stmt_stack[-1].append(value_1873)
                                                                    value_1874 = local_t2p_l945_8ae1cd3c16_3.get()
                                                                    _stmt_stack[-1].append(value_1874)
                                                                    value_1875 = _Cell(value_1874)
                                                                    _stmt_stack[-1].append(value_1875)
                                                                    value_1876 = local_t2p_l1096_5d05e007d6_1814
                                                                    value_1877 = value_1876
                                                                    value_1878 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1877,))
                                                                    _stmt_stack[-1].append(value_1878)
                                                                    value_1879 = _Cell(value_1878)
                                                                    _stmt_stack[-1].append(value_1879)
                                                                    value_1880 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1875, value_1879)
                                                                    _stmt_stack[-1].append(value_1880)
                                                                    value_1881 = _Cell(value_1880)
                                                                    _stmt_stack[-1].append(value_1881)
                                                                    value_1882 = _roots.keep(_Vector([value_1869, value_1873, value_1881], 3))
                                                                    local_t2p_l1101_34f40f1705_1882 = _roots.bind(_Cell(value_1882))
                                                                value_1884 = _roots.keep(local_t2p_l1101_34f40f1705_1882)
                                                                value_1885 = value_1884
                                                            value_1886 = _Cell(value_1885)
                                                            _stmt_stack[-1].append(value_1886)
                                                            value_1887 = _Cell("assignProp")
                                                            _stmt_stack[-1].append(value_1887)
                                                            value_1888 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1888)
                                                            value_1889 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1863, value_1865, value_1886, value_1887, value_1888)
                                                            _stmt_stack[-1].append(value_1889)
                                                    else:
                                                        pass
                                            value_1807()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_1890():
                                                nonlocal local_t2p_l1095_baf5403672_1800
                                                _stmt_stack.append([])
                                                try:
                                                    value_1891 = local_t2p_l1094_94c0690383_1795.get()
                                                    _stmt_stack[-1].append(value_1891)
                                                    value_1892 = _Cell(value_1891)
                                                    _stmt_stack[-1].append(value_1892)
                                                    value_1893 = local_t2p_l1095_baf5403672_1800
                                                    value_1894 = value_1893 + 1.0
                                                    value_1895 = _Cell(value_1894)
                                                    _stmt_stack[-1].append(value_1895)
                                                    value_1896 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1892, value_1895)
                                                    local_t2p_l1095_baf5403672_1800 = value_1896
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_1890()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_1803:
                                if value_1803.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1102_f3c56e2d52_1896 = _roots.bind(_Cell(value_1803.value))
                                        with _roots.heap.statement_context:
                                            value_1898 = None
                                            try:
                                                try:
                                                    def value_1900():
                                                        nonlocal local_t2p_l1095_baf5403672_1800
                                                        with _roots.heap.statement_context:
                                                            value_1901 = local_t2p_l1094_94c0690383_1795.get()
                                                            _stmt_stack[-1].append(value_1901)
                                                            value_1902 = _Cell(value_1901)
                                                            _stmt_stack[-1].append(value_1902)
                                                            value_1903 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1902)
                                                    value_1900()
                                                except _Thrown as value_1899:
                                                    if value_1899.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1103_a74c1398dc_1903 = _roots.bind(_Cell(value_1899.value))
                                                    else:
                                                        raise
                                            except BaseException as value_1899:
                                                value_1898 = value_1899
                                            if not isinstance(value_1898, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_1898):
                                                        pass
                                                except BaseException as value_1899:
                                                    value_1898 = value_1899
                                            if value_1898 is not None:
                                                raise value_1898
                                        _stmt_stack.append([])
                                        try:
                                            value_1905 = local_t2p_l1102_f3c56e2d52_1896.get()
                                            _stmt_stack[-1].append(value_1905)
                                            raise _Thrown("_exception_e18b50ad06c684", value_1905, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_1803:
                            value_1802 = value_1803
                        if not isinstance(value_1802, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_1802):
                                    _stmt_stack.append([])
                                    try:
                                        value_1906 = local_t2p_l1094_94c0690383_1795.get()
                                        _stmt_stack[-1].append(value_1906)
                                        value_1907 = _Cell(value_1906)
                                        _stmt_stack[-1].append(value_1907)
                                        value_1908 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1907)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_1803:
                                value_1802 = value_1803
                        if value_1802 is not None:
                            raise value_1802
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1909 = _Cell("Object")
                        _stmt_stack[-1].append(value_1909)
                        value_1910 = _Cell(True)
                        _stmt_stack[-1].append(value_1910)
                        value_1911 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1909, value_1910)
                        _stmt_stack[-1].append(value_1911)
                        local_t2p_l1104_b2e9ccb814_1911 = value_1911
                        _roots.scopes[-1].append(local_t2p_l1104_b2e9ccb814_1911)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1913 = local_t2p_l1104_b2e9ccb814_1911
                        value_1914 = _Cell(value_1913)
                        _stmt_stack[-1].append(value_1914)
                        value_1915 = "keys"
                        value_1916 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1915,))
                        _stmt_stack[-1].append(value_1916)
                        value_1917 = _Cell(value_1916)
                        _stmt_stack[-1].append(value_1917)
                        value_1918 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1914, value_1917)
                        _stmt_stack[-1].append(value_1918)
                        local_t2p_l1105_9b84fb5548_1918 = value_1918
                        _roots.scopes[-1].append(local_t2p_l1105_9b84fb5548_1918)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1920 = local_t2p_l1104_b2e9ccb814_1911
                        value_1921 = _Cell(value_1920)
                        _stmt_stack[-1].append(value_1921)
                        value_1922 = local_t2p_l1105_9b84fb5548_1918
                        value_1923 = _Cell(value_1922)
                        _stmt_stack[-1].append(value_1923)
                        value_1924 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1921, value_1923)
                        _stmt_stack[-1].append(value_1924)
                        local_t2p_l1106_9c8d00aa3c_1924 = value_1924
                        _roots.scopes[-1].append(local_t2p_l1106_9c8d00aa3c_1924)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1926 = local_t2p_l1106_9c8d00aa3c_1924
                    value_1927 = _Cell(value_1926)
                    _stmt_stack[-1].append(value_1927)
                    value_1928 = local_t2p_l1104_b2e9ccb814_1911
                    value_1929 = _Cell(value_1928)
                    _stmt_stack[-1].append(value_1929)
                    value_1930 = local_t2p_l1105_9b84fb5548_1918
                    value_1931 = _Cell(value_1930)
                    _stmt_stack[-1].append(value_1931)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1932 = local_t2p_l949_8b2ab5495f_16.get()
                            _stmt_stack[-1].append(value_1932)
                            value_1933 = _Cell(value_1932)
                            _stmt_stack[-1].append(value_1933)
                            value_1934 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1933)
                            _stmt_stack[-1].append(value_1934)
                            value_1935 = _Cell(value_1934)
                            _stmt_stack[-1].append(value_1935)
                            value_1936 = _roots.keep(_Vector([value_1935], 1))
                            local_t2p_l1107_9cec19b6df_1936 = _roots.bind(_Cell(value_1936))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1938 = _roots.keep(local_t2p_l1107_9cec19b6df_1936)
                        value_1939 = value_1938
                    value_1940 = _Cell(value_1939)
                    _stmt_stack[-1].append(value_1940)
                    value_1941 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1927, value_1929, value_1931, value_1940)
                    _stmt_stack[-1].append(value_1941)
                    value_1942 = value_1941
                value_1943 = _Cell(value_1942)
                _stmt_stack[-1].append(value_1943)
                value_1944 = _Cell("length")
                _stmt_stack[-1].append(value_1944)
                value_1945 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1943, value_1944)
                _stmt_stack[-1].append(value_1945)
                value_1946 = _Cell(value_1945)
                _stmt_stack[-1].append(value_1946)
                value_1947 = 0.0
                value_1948 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1947,))
                _stmt_stack[-1].append(value_1948)
                value_1949 = _Cell(value_1948)
                _stmt_stack[-1].append(value_1949)
                value_1950 = _Cell("Gt")
                _stmt_stack[-1].append(value_1950)
                value_1951 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1946, value_1949, value_1950)
                value_1952 = value_1951
                value_1953 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1952,))
                _stmt_stack[-1].append(value_1953)
                value_1954 = _Cell(value_1953)
                _stmt_stack[-1].append(value_1954)
                value_1955 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1954)
                if value_1955:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_1956 = local_t2p_l946_98d75d0a2a_4.get()
                                _stmt_stack[-1].append(value_1956)
                                value_1957 = _Cell(value_1956)
                                _stmt_stack[-1].append(value_1957)
                                value_1958 = _Cell("registry")
                                _stmt_stack[-1].append(value_1958)
                                value_1959 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1957, value_1958)
                                _stmt_stack[-1].append(value_1959)
                                local_t2p_l1108_afe448de57_1959 = value_1959
                                _roots.scopes[-1].append(local_t2p_l1108_afe448de57_1959)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1961 = local_t2p_l1108_afe448de57_1959
                                value_1962 = _Cell(value_1961)
                                _stmt_stack[-1].append(value_1962)
                                value_1963 = "add"
                                value_1964 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1963,))
                                _stmt_stack[-1].append(value_1964)
                                value_1965 = _Cell(value_1964)
                                _stmt_stack[-1].append(value_1965)
                                value_1966 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1962, value_1965)
                                _stmt_stack[-1].append(value_1966)
                                local_t2p_l1109_d7d3661532_1966 = value_1966
                                _roots.scopes[-1].append(local_t2p_l1109_d7d3661532_1966)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1968 = local_t2p_l1108_afe448de57_1959
                                value_1969 = _Cell(value_1968)
                                _stmt_stack[-1].append(value_1969)
                                value_1970 = local_t2p_l1109_d7d3661532_1966
                                value_1971 = _Cell(value_1970)
                                _stmt_stack[-1].append(value_1971)
                                value_1972 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1969, value_1971)
                                _stmt_stack[-1].append(value_1972)
                                local_t2p_l1110_fb1984120f_1972 = value_1972
                                _roots.scopes[-1].append(local_t2p_l1110_fb1984120f_1972)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1974 = local_t2p_l1110_fb1984120f_1972
                            value_1975 = _Cell(value_1974)
                            _stmt_stack[-1].append(value_1975)
                            value_1976 = local_t2p_l1108_afe448de57_1959
                            value_1977 = _Cell(value_1976)
                            _stmt_stack[-1].append(value_1977)
                            value_1978 = local_t2p_l1109_d7d3661532_1966
                            value_1979 = _Cell(value_1978)
                            _stmt_stack[-1].append(value_1979)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1980 = local_t2p_l947_dfaeb78d22_8.get()
                                    _stmt_stack[-1].append(value_1980)
                                    value_1981 = _Cell(value_1980)
                                    _stmt_stack[-1].append(value_1981)
                                    value_1982 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1981)
                                    _stmt_stack[-1].append(value_1982)
                                    value_1983 = _Cell(value_1982)
                                    _stmt_stack[-1].append(value_1983)
                                    value_1984 = local_t2p_l949_8b2ab5495f_16.get()
                                    _stmt_stack[-1].append(value_1984)
                                    value_1985 = _Cell(value_1984)
                                    _stmt_stack[-1].append(value_1985)
                                    value_1986 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1985)
                                    _stmt_stack[-1].append(value_1986)
                                    value_1987 = _Cell(value_1986)
                                    _stmt_stack[-1].append(value_1987)
                                    value_1988 = _roots.keep(_Vector([value_1983, value_1987], 2))
                                    local_t2p_l1111_d7942d751b_1988 = _roots.bind(_Cell(value_1988))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1990 = _roots.keep(local_t2p_l1111_d7942d751b_1988)
                                value_1991 = value_1990
                            value_1992 = _Cell(value_1991)
                            _stmt_stack[-1].append(value_1992)
                            value_1993 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1975, value_1977, value_1979, value_1992)
                            _stmt_stack[-1].append(value_1993)
                            value_1994 = value_1993
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1995 = local_t2p_l945_8ae1cd3c16_3.get()
                _stmt_stack[-1].append(value_1995)
                value_1996 = _Cell(value_1995)
                _stmt_stack[-1].append(value_1996)
                value_1997 = _Cell("description")
                _stmt_stack[-1].append(value_1997)
                value_1998 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1996, value_1997)
                _stmt_stack[-1].append(value_1998)
                value_1999 = _Cell(value_1998)
                _stmt_stack[-1].append(value_1999)
                value_2000 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1999)
                if value_2000:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_2001 = local_t2p_l947_dfaeb78d22_8.get()
                                            _stmt_stack[-1].append(value_2001)
                                            value_2002 = _Cell(value_2001)
                                            _stmt_stack[-1].append(value_2002)
                                            value_2003 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2002)
                                            _stmt_stack[-1].append(value_2003)
                                            local_t2p_l1112_37cf3d75dc_2003 = value_2003
                                            _roots.scopes[-1].append(local_t2p_l1112_37cf3d75dc_2003)
                                        with _roots.heap.statement_context:
                                            value_2005 = local_t2p_l1112_37cf3d75dc_2003
                                            value_2006 = _Cell(value_2005)
                                            _stmt_stack[-1].append(value_2006)
                                            value_2007 = "describe"
                                            value_2008 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2007,))
                                            _stmt_stack[-1].append(value_2008)
                                            value_2009 = _Cell(value_2008)
                                            _stmt_stack[-1].append(value_2009)
                                            value_2010 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_2006, value_2009)
                                            _stmt_stack[-1].append(value_2010)
                                            local_t2p_l1113_b2a2107126_2010 = value_2010
                                            _roots.scopes[-1].append(local_t2p_l1113_b2a2107126_2010)
                                        with _roots.heap.statement_context:
                                            value_2012 = local_t2p_l1112_37cf3d75dc_2003
                                            value_2013 = _Cell(value_2012)
                                            _stmt_stack[-1].append(value_2013)
                                            value_2014 = local_t2p_l1113_b2a2107126_2010
                                            value_2015 = _Cell(value_2014)
                                            _stmt_stack[-1].append(value_2015)
                                            value_2016 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_2013, value_2015)
                                            _stmt_stack[-1].append(value_2016)
                                            local_t2p_l1114_b0fac9944d_2016 = value_2016
                                            _roots.scopes[-1].append(local_t2p_l1114_b0fac9944d_2016)
                                        value_2018 = local_t2p_l1114_b0fac9944d_2016
                                        value_2019 = _Cell(value_2018)
                                        _stmt_stack[-1].append(value_2019)
                                        value_2020 = local_t2p_l1112_37cf3d75dc_2003
                                        value_2021 = _Cell(value_2020)
                                        _stmt_stack[-1].append(value_2021)
                                        value_2022 = local_t2p_l1113_b2a2107126_2010
                                        value_2023 = _Cell(value_2022)
                                        _stmt_stack[-1].append(value_2023)
                                        def value_2024():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_2025 = local_t2p_l945_8ae1cd3c16_3.get()
                                                    _stmt_stack[-1].append(value_2025)
                                                    value_2026 = _Cell(value_2025)
                                                    _stmt_stack[-1].append(value_2026)
                                                    value_2027 = _Cell("description")
                                                    _stmt_stack[-1].append(value_2027)
                                                    value_2028 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_2026, value_2027)
                                                    _stmt_stack[-1].append(value_2028)
                                                    value_2029 = _Cell(value_2028)
                                                    _stmt_stack[-1].append(value_2029)
                                                    value_2030 = _roots.keep(_Vector([value_2029], 1))
                                                    local_t2p_l1115_dbd1b89ee8_2030 = _roots.bind(_Cell(value_2030))
                                                value_2032 = _roots.keep(local_t2p_l1115_dbd1b89ee8_2030)
                                                value_2033 = value_2032
                                            return value_2033
                                        value_2034 = _roots.keep(value_2024())
                                        value_2035 = _Cell(value_2034)
                                        _stmt_stack[-1].append(value_2035)
                                        value_2036 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_2019, value_2021, value_2023, value_2035)
                                        _stmt_stack[-1].append(value_2036)
                                        value_2037 = value_2036
                                    local_t2p_l1116_2736728410_2037 = value_2037
                                    _roots.scopes[-1].append(local_t2p_l1116_2736728410_2037)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_2039 = local_t2p_l947_dfaeb78d22_8.get()
                                    _stmt_stack[-1].append(value_2039)
                                    value_2040 = _Cell(value_2039)
                                    _stmt_stack[-1].append(value_2040)
                                    value_2041 = local_t2p_l1116_2736728410_2037
                                    value_2042 = _Cell(value_2041)
                                    _stmt_stack[-1].append(value_2042)
                                    value_2043 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_2040, value_2042)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_2044 = local_t2p_l1116_2736728410_2037
                                value_2045 = value_2044
                            value_2046 = _roots.keep(value_2045)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2047 = local_t2p_l947_dfaeb78d22_8.get()
                _stmt_stack[-1].append(value_2047)
                value_2048 = _Cell(value_2047)
                _stmt_stack[-1].append(value_2048)
                value_2049 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2048)
                _stmt_stack[-1].append(value_2049)
                raise _Return(value_2049)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_2050 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_2050)
                raise _Return(value_2050)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_21e356f7c6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_21e356f7c6(state, local_t2p_l1445_e3624a5e63_0, local_t2p_l1446_00fdbe6111_1, local_t2p_l1447_d40dc0db3a_2, local_t2p_l1448_57f6fbc394_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_21e356f7c6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_21e356f7c6, unit_c5fed1039dd5, unit_e027055a89dc
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_21e356f7c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_1 as unit_e027055a89dc
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_21e356f7c6 = True
    with state._heap.frame(state, (local_t2p_l1445_e3624a5e63_0, local_t2p_l1446_00fdbe6111_1, local_t2p_l1447_d40dc0db3a_2, local_t2p_l1448_57f6fbc394_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1446_00fdbe6111_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1448_57f6fbc394_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1445_e3624a5e63_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1448_57f6fbc394_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1448_57f6fbc394_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_e027055a89dc.fn____npm_cache_packages_e149b34141797f1bdf_178a193a75(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f76bc1dbb2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f76bc1dbb2(state, local_t2p_l1549_3e30524fd5_0, local_t2p_l1550_3ce6083f5f_1, local_t2p_l1551_ca47dee3aa_2, local_t2p_l1552_aea2c7e525_3, local_t2p_l1553_65593a3de1_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f76bc1dbb2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f76bc1dbb2, unit_232313f05355, unit_8bbb157562b1, unit_a30dd35574e2, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f76bc1dbb2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_e as unit_a30dd35574e2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f76bc1dbb2 = True
    with state._heap.frame(state, (local_t2p_l1549_3e30524fd5_0, local_t2p_l1550_3ce6083f5f_1, local_t2p_l1551_ca47dee3aa_2, local_t2p_l1552_aea2c7e525_3, local_t2p_l1553_65593a3de1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:32198")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("convertSchema")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(2.0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("function convertSchema(schema, ctx) {\n    if (typeof schema === \"boolean\") {\n        return schema ? z.any() : z.never();\n    }\n    // Convert base schema first (ignoring composition keywords)\n    let baseSchema = convertBaseSchema(schema, ctx);\n    const hasExplicitType = schema.type || schema.enum !== undefined || schema.const !== undefined;\n    // Process composition keywords LAST (they can appear together)\n    // Handle anyOf - wrap base schema with union\n    if (schema.anyOf && Array.isArray(schema.anyOf)) {\n        const options = schema.anyOf.map((s) => convertSchema(s, ctx));\n        const anyOfUnion = z.union(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, anyOfUnion) : anyOfUnion;\n    }\n    // Handle oneOf - exclusive union (exactly one must match)\n    if (schema.oneOf && Array.isArray(schema.oneOf)) {\n        const options = schema.oneOf.map((s) => convertSchema(s, ctx));\n        const oneOfUnion = z.xor(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, oneOfUnion) : oneOfUnion;\n    }\n    // Handle allOf - wrap base schema with intersection\n    if (schema.allOf && Array.isArray(schema.allOf)) {\n        if (schema.allOf.length === 0) {\n            baseSchema = hasExplicitType ? baseSchema : z.any();\n        }\n        else {\n            let result = hasExplicitType ? baseSchema : convertSchema(schema.allOf[0], ctx);\n            const startIdx = hasExplicitType ? 0 : 1;\n            for (let i = startIdx; i < schema.allOf.length; i++) {\n                result = z.intersection(result, convertSchema(schema.allOf[i], ctx));\n            }\n            baseSchema = result;\n        }\n    }\n    // Handle nullable (OpenAPI 3.0)\n    if (schema.nullable === true && ctx.version === \"openapi-3.0\") {\n        baseSchema = z.nullable(baseSchema);\n    }\n    // Handle readOnly\n    if (schema.readOnly === true) {\n        baseSchema = z.readonly(baseSchema);\n    }\n    // Apply `default` so it wraps the fully-composed schema. This ensures `parse(undefined) -> default` works regardless of which branch of `convertBaseSchema` produced the inner schema (enum/const/not/typed/etc.).\n    if (schema.default !== undefined) {\n        baseSchema = baseSchema.default(schema.default);\n    }\n    // Collect non-description annotation metadata into the user-supplied registry. Description is handled separately below via `.describe()` to preserve the contract that `schema.description` reads from globalRegistry.\n    const extraMeta = {};\n    const coreMetadataKeys = [\"$id\", \"id\", \"$comment\", \"$anchor\", \"$vocabulary\", \"$dynamicRef\", \"$dynamicAnchor\"];\n    for (const key of coreMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    const contentMetadataKeys = [\"contentEncoding\", \"contentMediaType\", \"contentSchema\"];\n    for (const key of contentMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    // `propertyNames` and `contains` are enforced by a guard, which `toJSONSchema` cannot infer, so the original keyword is carried as metadata to keep the round-trip lossless. Only where it was actually applied: on any other type it is inert, and on a `$ref` the metadata would land on the target every reference shares. A carried subschema is copied verbatim while the root `$defs` stay behind, so one holding a `$ref` is dropped rather than emitted as a dangling reference.\n    if (schema.type === \"object\" && schema.$ref === undefined) {\n        if (schema.propertyNames !== undefined && !containsRef(schema.propertyNames)) {\n            extraMeta.propertyNames = schema.propertyNames;\n        }\n        for (const key of [\"minProperties\", \"maxProperties\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    if (schema.type === \"array\" && schema.$ref === undefined) {\n        if (schema.contains !== undefined && !containsRef(schema.contains)) {\n            extraMeta.contains = schema.contains;\n        }\n        for (const key of [\"uniqueItems\", \"minContains\", \"maxContains\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    for (const key of Object.keys(schema)) {\n        if (!RECOGNIZED_KEYS.has(key)) {\n            assignProp(extraMeta, key, schema[key]);\n        }\n    }\n    if (Object.keys(extraMeta).length > 0) {\n        ctx.registry.add(baseSchema, extraMeta);\n    }\n    // Apply description last. `.describe()` clones the schema and sets `_zod.parent` on the clone, so registry lookups on the returned reference still resolve `extraMeta` via parent inheritance.\n    if (schema.description) {\n        baseSchema = baseSchema.describe(schema.description);\n    }\n    return baseSchema;\n}")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_12()
                    return _Function(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee, invoke, clone, state._function_code(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_6, value_7, value_8, value_9, value_10, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = local_t2p_l1553_65593a3de1_4.get()
                        value_20 = _Cell(value_19)
                        value_21 = local_t2p_l1549_3e30524fd5_0.get()
                        value_22 = _Cell(value_21)
                        value_23 = _Vector([value_20, value_22], 2)
                        local_t2p_l1554_cf2f9aaa97_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l1554_cf2f9aaa97_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("convertSchema")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_16, value_18, value_27, value_28, value_29)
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
