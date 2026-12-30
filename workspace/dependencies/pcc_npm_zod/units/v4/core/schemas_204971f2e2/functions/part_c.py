# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_34fa287eb9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_34fa287eb9(state, local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1, local_t2p_l91_73f9084c56_2, local_t2p_l92_887e886a3b_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_34fa287eb9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_34fa287eb9, unit_232313f05355, unit_267b7e6535c3, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_34fa287eb9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_34fa287eb9 = True
    with state._heap.frame(state, (local_t2p_l89_8ab40717a2_0, local_t2p_l90_7eadb0def4_1, local_t2p_l91_73f9084c56_2, local_t2p_l92_887e886a3b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_df9fa90c57.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("ipv6Alphabet")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l93_bae8f70828_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l93_bae8f70828_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l93_bae8f70828_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "test"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l94_457d2acd90_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l94_457d2acd90_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l93_bae8f70828_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l94_457d2acd90_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l95_83189293b8_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l95_83189293b8_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l95_83189293b8_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l93_bae8f70828_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l94_457d2acd90_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        try:
                            value_29 = local_t2p_l92_887e886a3b_3.get()
                            value_30 = _Cell(value_29)
                            value_31 = _Vector([value_30], 1)
                            local_t2p_l96_15cb31a92e_31 = _roots.bind(_Cell(value_31))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_33 = _roots.keep(local_t2p_l96_15cb31a92e_31)
                        value_34 = value_33
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = value_36
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_38)
                value_40 = not (value_39)
                value_41 = value_40
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_41,))
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_43)
                if value_44:
                    try:
                        value_45 = False
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
                        _roots.operands[0].append(value_46)
                        return value_46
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
                value_47 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:8447")
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("canParseURL")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(1.0)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell("function canParseURL(input) {\n    try {\n        if (typeof URL !== \"undefined\" && typeof URL.canParse === \"function\")\n            return URL.canParse(input);\n        new URL(input);\n        return true;\n    }\n    catch {\n        return false;\n    }\n}")
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(True)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(True)
                _stmt_stack[-1].append(value_52)
                def value_53():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_02ac478971(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_53()
                    return _Function(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_02ac478971, invoke, clone, state._function_code(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_02ac478971), (state, ))
                value_54 = _roots.keep(value_53())
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_47, value_48, value_49, value_50, value_51, value_52, value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_60 = "http://["
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = local_t2p_l92_887e886a3b_3.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = "]"
                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_66, value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_62, value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _roots.keep(_Vector([value_73], 1))
                        local_t2p_l97_710aa6b62f_74 = _roots.bind(_Cell(value_74))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_76 = _roots.keep(local_t2p_l97_710aa6b62f_74)
                    value_77 = value_76
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell("canParseURL")
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(True)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_57, value_59, value_78, value_79, value_80)
                _stmt_stack[-1].append(value_81)
                _roots.operands[0].append(value_81)
                return value_81
            except (_Return, _Thrown) as _stmt_error:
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
                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_82)
                return value_82
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_50f440a739 = False
def fn____npm_cache_packages_e149b34141797f1bdf_50f440a739(state, local_t2p_l289_4cb4af9464_0, local_t2p_l290_3751000242_1, local_t2p_l291_5809a249c8_2, local_t2p_l292_88a9b18506_3, local_t2p_l293_f687b2b006_4, local_t2p_l294_45012bf809_5, local_t2p_l295_2000fa4f39_6, local_t2p_l296_e9b6d1fa5b_7, local_t2p_l297_2848b409cc_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_50f440a739"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_50f440a739, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_50f440a739:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_50f440a739 = True
    with state._heap.frame(state, (local_t2p_l289_4cb4af9464_0, local_t2p_l290_3751000242_1, local_t2p_l291_5809a249c8_2, local_t2p_l292_88a9b18506_3, local_t2p_l293_f687b2b006_4, local_t2p_l294_45012bf809_5, local_t2p_l295_2000fa4f39_6, local_t2p_l296_e9b6d1fa5b_7, local_t2p_l297_2848b409cc_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("isPresent")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l298_485020c907_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("isOptionalOut")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l299_75376850f1_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l298_485020c907_12.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l295_2000fa4f39_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l294_45012bf809_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_21, value_23)
                value_25 = value_24
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = local_t2p_l299_75376850f1_16.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l297_2848b409cc_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = "optional"
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_32, value_35)
                value_37 = value_36
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_37,))
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_41 = local_t2p_l298_485020c907_12.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_44)
                        value_46 = not (value_45)
                        value_47 = value_46
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l300_5837fcac6d_48 = _roots.bind(_Cell(value_48))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_50 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_50:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_51 = local_t2p_l300_5837fcac6d_48.get()
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_52)
                                    if value_53:
                                        def value_54():
                                            with _roots.heap.statement_context:
                                                value_55 = local_t2p_l299_75376850f1_16.get()
                                                _stmt_stack[-1].append(value_55)
                                                value_56 = _Cell(value_55)
                                                _stmt_stack[-1].append(value_56)
                                                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56)
                                                _stmt_stack[-1].append(value_57)
                                                local_t2p_l300_5837fcac6d_48.value = value_57
                                        value_54()
                                    else:
                                        def value_58():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_58()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_59 = local_t2p_l300_5837fcac6d_48.get()
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_60)
                                    if value_61:
                                        def value_62():
                                            with _roots.heap.statement_context:
                                                value_63 = local_t2p_l296_e9b6d1fa5b_7.get()
                                                _stmt_stack[-1].append(value_63)
                                                value_64 = _Cell(value_63)
                                                _stmt_stack[-1].append(value_64)
                                                value_65 = "optional"
                                                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                                                _stmt_stack[-1].append(value_66)
                                                value_67 = _Cell(value_66)
                                                _stmt_stack[-1].append(value_67)
                                                value_68 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_64, value_67)
                                                value_69 = value_68
                                                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
                                                _stmt_stack[-1].append(value_70)
                                                local_t2p_l300_5837fcac6d_48.value = value_70
                                        value_62()
                                    else:
                                        def value_71():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_71()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                    value_72 = local_t2p_l300_5837fcac6d_48.get()
                    _stmt_stack[-1].append(value_72)
                    value_73 = value_72
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_74)
                if value_75:
                    try:
                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_76)
                        return value_76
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
            with _roots.heap.statement_context:
                value_77 = local_t2p_l292_88a9b18506_3.get()
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell("issues")
                _stmt_stack[-1].append(value_79)
                value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_78, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("length")
                _stmt_stack[-1].append(value_82)
                value_83 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_81, value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_84)
                if value_85:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_86 = local_t2p_l296_e9b6d1fa5b_7.get()
                                _stmt_stack[-1].append(value_86)
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = _Cell("undefined")
                                _stmt_stack[-1].append(value_88)
                                value_89 = _Cell(True)
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_88, value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_87, value_91)
                                value_93 = not (value_92)
                                value_94 = value_93
                                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_94,))
                                _stmt_stack[-1].append(value_95)
                                local_t2p_l301_ffbfeb1fe0_95 = _roots.bind(_Cell(value_95))
                            except (_Return, _Thrown) as _stmt_error:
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
                                        value_97 = True
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_97:
                                        break
                                    try:
                                        def value_98():
                                            with _roots.heap.statement_context:
                                                value_99 = local_t2p_l301_ffbfeb1fe0_95.get()
                                                _stmt_stack[-1].append(value_99)
                                                value_100 = _Cell(value_99)
                                                _stmt_stack[-1].append(value_100)
                                                value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_100)
                                                if value_101:
                                                    with _roots.heap.statement_context:
                                                        value_102 = local_t2p_l299_75376850f1_16.get()
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = _Cell(value_102)
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        local_t2p_l301_ffbfeb1fe0_95.value = value_104
                                                else:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
                                            with _roots.heap.statement_context:
                                                value_105 = local_t2p_l301_ffbfeb1fe0_95.get()
                                                _stmt_stack[-1].append(value_105)
                                                value_106 = _Cell(value_105)
                                                _stmt_stack[-1].append(value_106)
                                                value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_106)
                                                if value_107:
                                                    with _roots.heap.statement_context:
                                                        value_108 = local_t2p_l298_485020c907_12.get()
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = _Cell(value_108)
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_109)
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(value_110)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_111)
                                                        value_113 = not (value_112)
                                                        value_114 = value_113
                                                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_114,))
                                                        _stmt_stack[-1].append(value_115)
                                                        local_t2p_l301_ffbfeb1fe0_95.value = value_115
                                                else:
                                                    with _roots.heap.statement_context:
                                                        raise _Break()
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
                                        value_98()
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
                            value_116 = local_t2p_l301_ffbfeb1fe0_95.get()
                            _stmt_stack[-1].append(value_116)
                            value_117 = value_116
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_118)
                        if value_119:
                            try:
                                value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _roots.operands[0].append(value_120)
                                return value_120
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
                                value_121 = local_t2p_l293_f687b2b006_4.get()
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = _Cell("issues")
                                _stmt_stack[-1].append(value_123)
                                value_124 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_122, value_123)
                                _stmt_stack[-1].append(value_124)
                                local_t2p_l302_10e8864d93_124 = value_124
                                _roots.scopes[-1].append(local_t2p_l302_10e8864d93_124)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_126 = local_t2p_l302_10e8864d93_124
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = "push"
                                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
                                _stmt_stack[-1].append(value_129)
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_127, value_130)
                                _stmt_stack[-1].append(value_131)
                                local_t2p_l303_3e82642130_131 = value_131
                                _roots.scopes[-1].append(local_t2p_l303_3e82642130_131)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_133 = local_t2p_l302_10e8864d93_124
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = local_t2p_l303_3e82642130_131
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_134, value_136)
                                _stmt_stack[-1].append(value_137)
                                local_t2p_l304_f7bf752b09_137 = value_137
                                _roots.scopes[-1].append(local_t2p_l304_f7bf752b09_137)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_139 = local_t2p_l304_f7bf752b09_137
                            value_140 = _Cell(value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = local_t2p_l302_10e8864d93_124
                            value_142 = _Cell(value_141)
                            _stmt_stack[-1].append(value_142)
                            value_143 = local_t2p_l303_3e82642130_131
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            with _roots.heap.scope_context:
                                try:
                                    value_145 = _Vector([], 0)
                                    local_t2p_l305_b60955803d_145 = _roots.bind(_Cell(value_145))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_147 = _roots.keep(local_t2p_l305_b60955803d_145)
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_149 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                            _stmt_stack[-1].append(value_149)
                                            value_150 = _Cell(value_149)
                                            _stmt_stack[-1].append(value_150)
                                            value_151 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_150)
                                            _stmt_stack[-1].append(value_151)
                                            local_t2p_l306_e215249c92_151 = value_151
                                            _roots.scopes[-1].append(local_t2p_l306_e215249c92_151)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_153 = local_t2p_l306_e215249c92_151
                                            value_154 = _Cell(value_153)
                                            _stmt_stack[-1].append(value_154)
                                            value_155 = "prefixIssues"
                                            value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_155,))
                                            _stmt_stack[-1].append(value_156)
                                            value_157 = _Cell(value_156)
                                            _stmt_stack[-1].append(value_157)
                                            value_158 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_154, value_157)
                                            _stmt_stack[-1].append(value_158)
                                            local_t2p_l307_165bfd6498_158 = value_158
                                            _roots.scopes[-1].append(local_t2p_l307_165bfd6498_158)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_160 = local_t2p_l306_e215249c92_151
                                            value_161 = _Cell(value_160)
                                            _stmt_stack[-1].append(value_161)
                                            value_162 = local_t2p_l307_165bfd6498_158
                                            value_163 = _Cell(value_162)
                                            _stmt_stack[-1].append(value_163)
                                            value_164 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_161, value_163)
                                            _stmt_stack[-1].append(value_164)
                                            local_t2p_l308_3e54626ab3_164 = value_164
                                            _roots.scopes[-1].append(local_t2p_l308_3e54626ab3_164)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_166 = local_t2p_l308_3e54626ab3_164
                                        value_167 = _Cell(value_166)
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = local_t2p_l306_e215249c92_151
                                        value_169 = _Cell(value_168)
                                        _stmt_stack[-1].append(value_169)
                                        value_170 = local_t2p_l307_165bfd6498_158
                                        value_171 = _Cell(value_170)
                                        _stmt_stack[-1].append(value_171)
                                        def value_172():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_173 = local_t2p_l294_45012bf809_5.get()
                                                    _stmt_stack[-1].append(value_173)
                                                    value_174 = _Cell(value_173)
                                                    _stmt_stack[-1].append(value_174)
                                                    value_175 = local_t2p_l292_88a9b18506_3.get()
                                                    _stmt_stack[-1].append(value_175)
                                                    value_176 = _Cell(value_175)
                                                    _stmt_stack[-1].append(value_176)
                                                    value_177 = _Cell("issues")
                                                    _stmt_stack[-1].append(value_177)
                                                    value_178 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_176, value_177)
                                                    _stmt_stack[-1].append(value_178)
                                                    value_179 = _Cell(value_178)
                                                    _stmt_stack[-1].append(value_179)
                                                    value_180 = _roots.keep(_Vector([value_174, value_179], 2))
                                                    local_t2p_l309_1a90556cb8_180 = _roots.bind(_Cell(value_180))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_182 = _roots.keep(local_t2p_l309_1a90556cb8_180)
                                                value_183 = value_182
                                            return value_183
                                        value_184 = _roots.keep(value_172())
                                        value_185 = _Cell(value_184)
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_167, value_169, value_171, value_185)
                                        _stmt_stack[-1].append(value_186)
                                        value_187 = value_186
                                    value_188 = _Cell(value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_148, value_188)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_190 = _roots.keep(local_t2p_l305_b60955803d_145)
                                value_191 = value_190
                            value_192 = _Cell(value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_140, value_142, value_144, value_192)
                            _stmt_stack[-1].append(value_193)
                            value_194 = value_193
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_195 = local_t2p_l298_485020c907_12.get()
                        _stmt_stack[-1].append(value_195)
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_198)
                        value_200 = not (value_199)
                        value_201 = value_200
                        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_201,))
                        _stmt_stack[-1].append(value_202)
                        local_t2p_l310_3975a271aa_202 = value_202
                        _roots.scopes[-1].append(local_t2p_l310_3975a271aa_202)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_204 = local_t2p_l310_3975a271aa_202
                    value_205 = _Cell(value_204)
                    _stmt_stack[-1].append(value_205)
                    value_206 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_205)
                    if value_206:
                        value_208 = local_t2p_l296_e9b6d1fa5b_7.get()
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = _Cell("undefined")
                        _stmt_stack[-1].append(value_210)
                        value_211 = _Cell(True)
                        _stmt_stack[-1].append(value_211)
                        value_212 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_210, value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_209, value_213)
                        value_215 = value_214
                        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_215,))
                        _stmt_stack[-1].append(value_216)
                        value_207 = value_216
                    else:
                        value_217 = local_t2p_l310_3975a271aa_202
                        value_207 = value_217
                    value_218 = _roots.keep(value_207)
                value_219 = _Cell(value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_219)
                if value_220:
                    with _roots.heap.statement_context:
                        value_221 = local_t2p_l292_88a9b18506_3.get()
                        _stmt_stack[-1].append(value_221)
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell("issues")
                        _stmt_stack[-1].append(value_223)
                        value_224 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_222, value_223)
                        _stmt_stack[-1].append(value_224)
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        value_226 = _Cell("length")
                        _stmt_stack[-1].append(value_226)
                        value_227 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_225, value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = _Cell(value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_228)
                        value_230 = not (value_229)
                        value_231 = value_230
                        value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_231,))
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_233)
                        if value_234:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_235 = local_t2p_l293_f687b2b006_4.get()
                                        _stmt_stack[-1].append(value_235)
                                        value_236 = _Cell(value_235)
                                        _stmt_stack[-1].append(value_236)
                                        value_237 = _Cell("issues")
                                        _stmt_stack[-1].append(value_237)
                                        value_238 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_236, value_237)
                                        _stmt_stack[-1].append(value_238)
                                        local_t2p_l311_53ad2dc0e0_238 = value_238
                                        _roots.scopes[-1].append(local_t2p_l311_53ad2dc0e0_238)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_240 = local_t2p_l311_53ad2dc0e0_238
                                        value_241 = _Cell(value_240)
                                        _stmt_stack[-1].append(value_241)
                                        value_242 = "push"
                                        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_242,))
                                        _stmt_stack[-1].append(value_243)
                                        value_244 = _Cell(value_243)
                                        _stmt_stack[-1].append(value_244)
                                        value_245 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_241, value_244)
                                        _stmt_stack[-1].append(value_245)
                                        local_t2p_l312_ab6f8b126c_245 = value_245
                                        _roots.scopes[-1].append(local_t2p_l312_ab6f8b126c_245)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_247 = local_t2p_l311_53ad2dc0e0_238
                                        value_248 = _Cell(value_247)
                                        _stmt_stack[-1].append(value_248)
                                        value_249 = local_t2p_l312_ab6f8b126c_245
                                        value_250 = _Cell(value_249)
                                        _stmt_stack[-1].append(value_250)
                                        value_251 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_248, value_250)
                                        _stmt_stack[-1].append(value_251)
                                        local_t2p_l313_f74b5ddcdd_251 = value_251
                                        _roots.scopes[-1].append(local_t2p_l313_f74b5ddcdd_251)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_253 = local_t2p_l313_f74b5ddcdd_251
                                    value_254 = _Cell(value_253)
                                    _stmt_stack[-1].append(value_254)
                                    value_255 = local_t2p_l311_53ad2dc0e0_238
                                    value_256 = _Cell(value_255)
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = local_t2p_l312_ab6f8b126c_245
                                    value_258 = _Cell(value_257)
                                    _stmt_stack[-1].append(value_258)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_259():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_260 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_260)
                                                        local_t2p_l314_1c638b37ab_260 = value_260
                                                        _roots.scopes[-1].append(local_t2p_l314_1c638b37ab_260)
                                                    with _roots.heap.statement_context:
                                                        value_262 = local_t2p_l314_1c638b37ab_260
                                                        value_263 = _Cell(value_262)
                                                        _stmt_stack[-1].append(value_263)
                                                        value_264 = _Cell("code")
                                                        _stmt_stack[-1].append(value_264)
                                                        value_265 = "invalid_type"
                                                        value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_265,))
                                                        _stmt_stack[-1].append(value_266)
                                                        value_267 = _Cell(value_266)
                                                        _stmt_stack[-1].append(value_267)
                                                        value_268 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_263, value_264, value_267)
                                                    with _roots.heap.statement_context:
                                                        value_269 = local_t2p_l314_1c638b37ab_260
                                                        value_270 = _Cell(value_269)
                                                        _stmt_stack[-1].append(value_270)
                                                        value_271 = _Cell("expected")
                                                        _stmt_stack[-1].append(value_271)
                                                        value_272 = "nonoptional"
                                                        value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_272,))
                                                        _stmt_stack[-1].append(value_273)
                                                        value_274 = _Cell(value_273)
                                                        _stmt_stack[-1].append(value_274)
                                                        value_275 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_270, value_271, value_274)
                                                    with _roots.heap.statement_context:
                                                        value_276 = local_t2p_l314_1c638b37ab_260
                                                        value_277 = _Cell(value_276)
                                                        _stmt_stack[-1].append(value_277)
                                                        value_278 = _Cell("input")
                                                        _stmt_stack[-1].append(value_278)
                                                        value_279 = _Cell("undefined")
                                                        _stmt_stack[-1].append(value_279)
                                                        value_280 = _Cell(True)
                                                        _stmt_stack[-1].append(value_280)
                                                        value_281 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_279, value_280)
                                                        _stmt_stack[-1].append(value_281)
                                                        value_282 = _Cell(value_281)
                                                        _stmt_stack[-1].append(value_282)
                                                        value_283 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_277, value_278, value_282)
                                                    with _roots.heap.statement_context:
                                                        value_284 = local_t2p_l314_1c638b37ab_260
                                                        value_285 = _Cell(value_284)
                                                        _stmt_stack[-1].append(value_285)
                                                        value_286 = _Cell("path")
                                                        _stmt_stack[-1].append(value_286)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_287 = local_t2p_l294_45012bf809_5.get()
                                                                value_288 = _Cell(value_287)
                                                                value_289 = _Vector([value_288], 1)
                                                                local_t2p_l315_124c45f2b1_289 = _roots.bind(_Cell(value_289))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_291 = _roots.keep(local_t2p_l315_124c45f2b1_289)
                                                            value_292 = value_291
                                                        value_293 = _Cell(value_292)
                                                        _stmt_stack[-1].append(value_293)
                                                        value_294 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_293)
                                                        _stmt_stack[-1].append(value_294)
                                                        value_295 = _Cell(value_294)
                                                        _stmt_stack[-1].append(value_295)
                                                        value_296 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_285, value_286, value_295)
                                                    value_297 = local_t2p_l314_1c638b37ab_260
                                                    value_298 = value_297
                                                return value_298
                                            value_299 = _roots.keep(value_259())
                                            value_300 = _Cell(value_299)
                                            _stmt_stack[-1].append(value_300)
                                            value_301 = _roots.keep(_Vector([value_300], 1))
                                            local_t2p_l316_152145f1e3_301 = _roots.bind(_Cell(value_301))
                                        value_303 = _roots.keep(local_t2p_l316_152145f1e3_301)
                                        value_304 = value_303
                                    value_305 = _Cell(value_304)
                                    _stmt_stack[-1].append(value_305)
                                    value_306 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_254, value_256, value_258, value_305)
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = value_306
                        else:
                            pass
                    try:
                        value_308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_308)
                        return value_308
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_309 = local_t2p_l292_88a9b18506_3.get()
                _stmt_stack[-1].append(value_309)
                value_310 = _Cell(value_309)
                _stmt_stack[-1].append(value_310)
                value_311 = _Cell("value")
                _stmt_stack[-1].append(value_311)
                value_312 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_310, value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = _Cell(value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = _Cell("undefined")
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell(True)
                _stmt_stack[-1].append(value_315)
                value_316 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_314, value_315)
                _stmt_stack[-1].append(value_316)
                value_317 = _Cell(value_316)
                _stmt_stack[-1].append(value_317)
                value_318 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_313, value_317)
                value_319 = value_318
                value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_319,))
                _stmt_stack[-1].append(value_320)
                value_321 = _Cell(value_320)
                _stmt_stack[-1].append(value_321)
                value_322 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_321)
                if value_322:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_323 = local_t2p_l298_485020c907_12.get()
                                _stmt_stack[-1].append(value_323)
                                value_324 = _Cell(value_323)
                                _stmt_stack[-1].append(value_324)
                                value_325 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_324)
                                _stmt_stack[-1].append(value_325)
                                local_t2p_l317_421895d534_325 = value_325
                                _roots.scopes[-1].append(local_t2p_l317_421895d534_325)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_327 = local_t2p_l317_421895d534_325
                            value_328 = _Cell(value_327)
                            _stmt_stack[-1].append(value_328)
                            value_329 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_328)
                            if value_329:
                                value_331 = local_t2p_l317_421895d534_325
                                value_330 = value_331
                            else:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_332 = local_t2p_l296_e9b6d1fa5b_7.get()
                                        _stmt_stack[-1].append(value_332)
                                        value_333 = _Cell(value_332)
                                        _stmt_stack[-1].append(value_333)
                                        value_334 = "defaulted"
                                        value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_334,))
                                        _stmt_stack[-1].append(value_335)
                                        value_336 = _Cell(value_335)
                                        _stmt_stack[-1].append(value_336)
                                        value_337 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_333, value_336)
                                        value_338 = value_337
                                        value_339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_338,))
                                        _stmt_stack[-1].append(value_339)
                                        local_t2p_l318_9016ab678c_339 = value_339
                                        _roots.scopes[-1].append(local_t2p_l318_9016ab678c_339)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_341 = local_t2p_l318_9016ab678c_339
                                    value_342 = _Cell(value_341)
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_342)
                                    if value_343:
                                        value_345 = local_t2p_l299_75376850f1_16.get()
                                        _stmt_stack[-1].append(value_345)
                                        value_346 = _Cell(value_345)
                                        _stmt_stack[-1].append(value_346)
                                        value_347 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_346)
                                        _stmt_stack[-1].append(value_347)
                                        value_348 = _Cell(value_347)
                                        _stmt_stack[-1].append(value_348)
                                        value_349 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_348)
                                        value_350 = not (value_349)
                                        value_351 = value_350
                                        value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_351,))
                                        _stmt_stack[-1].append(value_352)
                                        value_344 = value_352
                                    else:
                                        value_353 = local_t2p_l318_9016ab678c_339
                                        value_344 = value_353
                                    value_354 = _roots.keep(value_344)
                                value_330 = value_354
                            value_355 = _roots.keep(value_330)
                        value_356 = _Cell(value_355)
                        _stmt_stack[-1].append(value_356)
                        value_357 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_356)
                        if value_357:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_358 = local_t2p_l293_f687b2b006_4.get()
                                        _stmt_stack[-1].append(value_358)
                                        value_359 = _Cell(value_358)
                                        _stmt_stack[-1].append(value_359)
                                        value_360 = _Cell("value")
                                        _stmt_stack[-1].append(value_360)
                                        value_361 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_359, value_360)
                                        _stmt_stack[-1].append(value_361)
                                        local_t2p_l319_55f9447d0a_361 = value_361
                                        _roots.scopes[-1].append(local_t2p_l319_55f9447d0a_361)
                                    try:
                                        value_363 = local_t2p_l294_45012bf809_5.get()
                                        local_t2p_l320_011cf9de93_363 = value_363
                                        _roots.scopes[-1].append(local_t2p_l320_011cf9de93_363)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_365 = _Cell("undefined")
                                            _stmt_stack[-1].append(value_365)
                                            value_366 = _Cell(True)
                                            _stmt_stack[-1].append(value_366)
                                            value_367 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_365, value_366)
                                            _stmt_stack[-1].append(value_367)
                                            local_t2p_l321_fbd27d887b_367 = value_367
                                            _roots.scopes[-1].append(local_t2p_l321_fbd27d887b_367)
                                        with _roots.heap.statement_context:
                                            value_369 = local_t2p_l319_55f9447d0a_361
                                            value_370 = _Cell(value_369)
                                            _stmt_stack[-1].append(value_370)
                                            value_371 = local_t2p_l320_011cf9de93_363
                                            value_372 = _Cell(value_371)
                                            _stmt_stack[-1].append(value_372)
                                            value_373 = local_t2p_l321_fbd27d887b_367
                                            value_374 = _Cell(value_373)
                                            _stmt_stack[-1].append(value_374)
                                            value_375 = _Cell(True)
                                            _stmt_stack[-1].append(value_375)
                                            value_376 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_370, value_372, value_374, value_375)
                                        value_377 = local_t2p_l321_fbd27d887b_367
                                        value_378 = value_377
                                    value_379 = _roots.keep(value_378)
                            except (_Return, _Thrown) as _stmt_error:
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
                else:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_380 = local_t2p_l293_f687b2b006_4.get()
                                _stmt_stack[-1].append(value_380)
                                value_381 = _Cell(value_380)
                                _stmt_stack[-1].append(value_381)
                                value_382 = _Cell("value")
                                _stmt_stack[-1].append(value_382)
                                value_383 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_381, value_382)
                                _stmt_stack[-1].append(value_383)
                                local_t2p_l322_de35ee4485_383 = value_383
                                _roots.scopes[-1].append(local_t2p_l322_de35ee4485_383)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_385 = local_t2p_l294_45012bf809_5.get()
                                local_t2p_l323_ed570822ba_385 = value_385
                                _roots.scopes[-1].append(local_t2p_l323_ed570822ba_385)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_387 = local_t2p_l292_88a9b18506_3.get()
                                    _stmt_stack[-1].append(value_387)
                                    value_388 = _Cell(value_387)
                                    _stmt_stack[-1].append(value_388)
                                    value_389 = _Cell("value")
                                    _stmt_stack[-1].append(value_389)
                                    value_390 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_388, value_389)
                                    _stmt_stack[-1].append(value_390)
                                    local_t2p_l324_b4cf9a5979_390 = value_390
                                    _roots.scopes[-1].append(local_t2p_l324_b4cf9a5979_390)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_392 = local_t2p_l322_de35ee4485_383
                                    value_393 = _Cell(value_392)
                                    _stmt_stack[-1].append(value_393)
                                    value_394 = local_t2p_l323_ed570822ba_385
                                    value_395 = _Cell(value_394)
                                    _stmt_stack[-1].append(value_395)
                                    value_396 = local_t2p_l324_b4cf9a5979_390
                                    value_397 = _Cell(value_396)
                                    _stmt_stack[-1].append(value_397)
                                    value_398 = _Cell(True)
                                    _stmt_stack[-1].append(value_398)
                                    value_399 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_393, value_395, value_397, value_398)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_400 = local_t2p_l324_b4cf9a5979_390
                                value_401 = value_400
                            value_402 = _roots.keep(value_401)
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_403 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_403)
                return value_403
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_78a1fcfe6e = False
def fn____npm_cache_packages_e149b34141797f1bdf_78a1fcfe6e(state, local_t2p_l1426_ff7fc8d328_0, local_t2p_l1427_6d872f23b1_1, local_t2p_l1428_22cf8ad1d7_2, local_t2p_l1429_2adeb15a29_3, local_t2p_l1430_1111e09a5c_4, local_t2p_l1431_9c67c33386_5) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_78a1fcfe6e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_78a1fcfe6e, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_78a1fcfe6e:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_78a1fcfe6e = True
    with state._heap.frame(state, (local_t2p_l1426_ff7fc8d328_0, local_t2p_l1427_6d872f23b1_1, local_t2p_l1428_22cf8ad1d7_2, local_t2p_l1429_2adeb15a29_3, local_t2p_l1430_1111e09a5c_4, local_t2p_l1431_9c67c33386_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                    _stmt_stack[-1].append(value_7)
                                    value_8 = _Cell(value_7)
                                    _stmt_stack[-1].append(value_8)
                                    value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_8)
                                    _stmt_stack[-1].append(value_9)
                                    local_t2p_l1432_f66f0d12da_9 = value_9
                                    _roots.scopes[-1].append(local_t2p_l1432_f66f0d12da_9)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_11 = local_t2p_l1432_f66f0d12da_9
                                    value_12 = _Cell(value_11)
                                    _stmt_stack[-1].append(value_12)
                                    value_13 = "aborted"
                                    value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                                    _stmt_stack[-1].append(value_16)
                                    local_t2p_l1433_0edc1c16a8_16 = value_16
                                    _roots.scopes[-1].append(local_t2p_l1433_0edc1c16a8_16)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_18 = local_t2p_l1432_f66f0d12da_9
                                    value_19 = _Cell(value_18)
                                    _stmt_stack[-1].append(value_19)
                                    value_20 = local_t2p_l1433_0edc1c16a8_16
                                    value_21 = _Cell(value_20)
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                                    _stmt_stack[-1].append(value_22)
                                    local_t2p_l1434_1598aff987_22 = value_22
                                    _roots.scopes[-1].append(local_t2p_l1434_1598aff987_22)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_24 = local_t2p_l1434_1598aff987_22
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = local_t2p_l1432_f66f0d12da_9
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = local_t2p_l1433_0edc1c16a8_16
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_30 = local_t2p_l1427_6d872f23b1_1.get()
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = _Cell(value_30)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = local_t2p_l1429_2adeb15a29_3.get()
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = _Cell(value_32)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_33)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = _Cell(value_34)
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = _roots.keep(_Vector([value_31, value_35], 2))
                                        local_t2p_l1435_bc94475ec9_36 = _roots.bind(_Cell(value_36))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_38 = _roots.keep(local_t2p_l1435_bc94475ec9_36)
                                    value_39 = value_38
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = value_41
                            local_t2p_l1436_130cf73c22_42 = value_42
                            _roots.scopes[-1].append(local_t2p_l1436_130cf73c22_42)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_44 = local_t2p_l1428_22cf8ad1d7_2.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l1436_130cf73c22_42
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_45, value_47)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_49 = local_t2p_l1436_130cf73c22_42
                        value_50 = value_49
                    value_51 = _roots.keep(value_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l1431_9c67c33386_5.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l1426_ff7fc8d328_0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l1427_6d872f23b1_1.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l1428_22cf8ad1d7_2.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = local_t2p_l1429_2adeb15a29_3.get()
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l1430_1111e09a5c_4.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                def value_64(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_97cb463372(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_65 = capture0.get()
                        value_66 = _Cell(value_65)
                        value_67 = capture1.get()
                        value_68 = _storage._copy_e18b50ad06c684(value_67, True)
                        value_69 = _Cell(value_68)
                        value_70 = capture2.get()
                        value_71 = _Cell(value_70)
                        value_72 = capture3.get()
                        value_73 = _Cell(value_72)
                        value_74 = capture4.get()
                        value_75 = _Cell(value_74)
                        return value_64(value_66, value_69, value_71, value_73, value_75)
                    return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_97cb463372, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_97cb463372), (state, capture0, capture1, capture2, capture3, capture4,))
                value_76 = _roots.keep(value_64(value_55, value_57, value_59, value_61, value_63))
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_53, value_77)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_70f7611cf9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_70f7611cf9(state, local_t2p_l1459_5bea5bb229_0, local_t2p_l1460_7bb92ece33_1, local_t2p_l1461_aebc4dd60f_2, local_t2p_l1462_2b7c72c32e_3, local_t2p_l1463_1d138152f1_4, local_t2p_l1464_3128207296_5) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_70f7611cf9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_70f7611cf9, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_70f7611cf9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_70f7611cf9 = True
    with state._heap.frame(state, (local_t2p_l1459_5bea5bb229_0, local_t2p_l1460_7bb92ece33_1, local_t2p_l1461_aebc4dd60f_2, local_t2p_l1462_2b7c72c32e_3, local_t2p_l1463_1d138152f1_4, local_t2p_l1464_3128207296_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1464_3128207296_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_8, value_10)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8f652cabd9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8f652cabd9(state, local_t2p_l1495_4f1b626b35_0, local_t2p_l1496_8947c97303_1, local_t2p_l1497_9cb091352b_2, local_t2p_l1498_b2674d39a4_3, local_t2p_l1499_42784488eb_4, local_t2p_l1500_256fbf4309_5) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8f652cabd9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f652cabd9, unit_a28d0c353178, unit_f22fe843b75e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f652cabd9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f652cabd9 = True
    with state._heap.frame(state, (local_t2p_l1495_4f1b626b35_0, local_t2p_l1496_8947c97303_1, local_t2p_l1497_9cb091352b_2, local_t2p_l1498_b2674d39a4_3, local_t2p_l1499_42784488eb_4, local_t2p_l1500_256fbf4309_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1500_256fbf4309_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1499_42784488eb_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_8, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l1500_256fbf4309_5.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1495_4f1b626b35_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1496_8947c97303_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1497_9cb091352b_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1498_b2674d39a4_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l1499_42784488eb_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                def value_26(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_cb53f77d09(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_27 = capture0.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture1.get()
                        value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                        value_31 = _Cell(value_30)
                        value_32 = capture2.get()
                        value_33 = _Cell(value_32)
                        value_34 = capture3.get()
                        value_35 = _Cell(value_34)
                        value_36 = capture4.get()
                        value_37 = _Cell(value_36)
                        return value_26(value_28, value_31, value_33, value_35, value_37)
                    return _Function(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_cb53f77d09, invoke, clone, state._function_code(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_cb53f77d09), (state, capture0, capture1, capture2, capture3, capture4,))
                value_38 = _roots.keep(value_26(value_17, value_19, value_21, value_23, value_25))
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_39)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d95d82675a = False
def fn____npm_cache_packages_e149b34141797f1bdf_d95d82675a(state, local_t2p_l1591_6a01b3a610_0, local_t2p_l1592_e56ce52d78_1, local_t2p_l1593_28a1848bf9_2, local_t2p_l1594_3dcc330c67_3, local_t2p_l1595_1da9b876fe_4, local_t2p_l1596_c4e2ed7e59_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d95d82675a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d95d82675a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d95d82675a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d95d82675a = True
    with state._heap.frame(state, (local_t2p_l1591_6a01b3a610_0, local_t2p_l1592_e56ce52d78_1, local_t2p_l1593_28a1848bf9_2, local_t2p_l1594_3dcc330c67_3, local_t2p_l1595_1da9b876fe_4, local_t2p_l1596_c4e2ed7e59_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l1591_6a01b3a610_0.get()
                        _stmt_stack[-1].append(value_7)
                        if value_7 is None:
                            raise PortableFault(1, None)
                        value_8 = value_7.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("_zod")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l1597_81ec187a82_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l1597_81ec187a82_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l1597_81ec187a82_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "parse"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l1598_3960fbc2a8_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l1598_3960fbc2a8_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l1597_81ec187a82_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l1598_3960fbc2a8_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l1599_184872641d_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l1599_184872641d_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l1599_184872641d_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l1597_81ec187a82_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l1598_3960fbc2a8_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = local_t2p_l1596_c4e2ed7e59_5.get()
                            value_33 = _Cell(value_32)
                            value_34 = local_t2p_l1592_e56ce52d78_1.get()
                            value_35 = _Cell(value_34)
                            value_36 = _Vector([value_33, value_35], 2)
                            local_t2p_l1600_5e2900c696_36 = _roots.bind(_Cell(value_36))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l1600_5e2900c696_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = value_41
                _roots.operands[0].append(value_42)
                return value_42
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d55b31dfee = False
def fn____npm_cache_packages_e149b34141797f1bdf_d55b31dfee(state, local_t2p_l1779_f7c40e9cf6_0, local_t2p_l1780_ea4bdc3f08_1, local_t2p_l1781_1b4cc8ff69_2, local_t2p_l1782_c3dc9bbc4e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d55b31dfee"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d55b31dfee, unit_c5fed1039dd5, unit_d2a563a02b60
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d55b31dfee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d55b31dfee = True
    with state._heap.frame(state, (local_t2p_l1779_f7c40e9cf6_0, local_t2p_l1780_ea4bdc3f08_1, local_t2p_l1781_1b4cc8ff69_2, local_t2p_l1782_c3dc9bbc4e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1780_ea4bdc3f08_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1782_c3dc9bbc4e_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1779_f7c40e9cf6_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1782_c3dc9bbc4e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_7a2d31f1ad(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_26376c0e86 = False
def fn____npm_cache_packages_e149b34141797f1bdf_26376c0e86(state, local_t2p_l1822_f71eb15f2a_0, local_t2p_l1823_5641d3b67c_1, local_t2p_l1824_952d32cf88_2, local_t2p_l1825_e924b29b3d_3, local_t2p_l1826_6cd1953177_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_26376c0e86"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_26376c0e86, unit_4232b63ffcb1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_26376c0e86:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_26376c0e86 = True
    with state._heap.frame(state, (local_t2p_l1822_f71eb15f2a_0, local_t2p_l1823_5641d3b67c_1, local_t2p_l1824_952d32cf88_2, local_t2p_l1825_e924b29b3d_3, local_t2p_l1826_6cd1953177_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1822_f71eb15f2a_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1826_6cd1953177_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1823_5641d3b67c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1824_952d32cf88_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1826_6cd1953177_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_80c2e0f70c(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6f319aa740 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6f319aa740(state, local_t2p_l2012_bae27620fb_0, local_t2p_l2013_55024c2d40_1, local_t2p_l2014_0259681da8_2, local_t2p_l2015_5f0ad967f0_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6f319aa740"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f319aa740, unit_c5fed1039dd5, unit_f22fe843b75e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f319aa740:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6f319aa740 = True
    with state._heap.frame(state, (local_t2p_l2012_bae27620fb_0, local_t2p_l2013_55024c2d40_1, local_t2p_l2014_0259681da8_2, local_t2p_l2015_5f0ad967f0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2015_5f0ad967f0_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2012_bae27620fb_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2013_55024c2d40_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2015_5f0ad967f0_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2015_5f0ad967f0_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_2809d1d008(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_71a0259406 = False
def fn____npm_cache_packages_e149b34141797f1bdf_71a0259406(state, local_t2p_l2024_1b5c157ef9_0, local_t2p_l2025_8c86e5e9eb_1, local_t2p_l2026_c3ce8ca4e1_2, local_t2p_l2027_7b6740b37e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_71a0259406"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_71a0259406, unit_4232b63ffcb1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_71a0259406:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_71a0259406 = True
    with state._heap.frame(state, (local_t2p_l2024_1b5c157ef9_0, local_t2p_l2025_8c86e5e9eb_1, local_t2p_l2026_c3ce8ca4e1_2, local_t2p_l2027_7b6740b37e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2025_8c86e5e9eb_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2027_7b6740b37e_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2024_1b5c157ef9_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2027_7b6740b37e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2027_7b6740b37e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_041cb8d499(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_226985bfb7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_226985bfb7(state, local_t2p_l2192_5d1ef80db9_0, local_t2p_l2193_ac1846a32d_1, local_t2p_l2194_af407fae4f_2, local_t2p_l2195_c3c4fc91dd_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_226985bfb7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_226985bfb7, unit_571c9e1ba29a, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_226985bfb7:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_226985bfb7 = True
    with state._heap.frame(state, (local_t2p_l2192_5d1ef80db9_0, local_t2p_l2193_ac1846a32d_1, local_t2p_l2194_af407fae4f_2, local_t2p_l2195_c3c4fc91dd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2195_c3c4fc91dd_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2192_5d1ef80db9_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2193_ac1846a32d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2195_c3c4fc91dd_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2195_c3c4fc91dd_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_9c6827c428(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4dcd65be2a = False
def fn____npm_cache_packages_e149b34141797f1bdf_4dcd65be2a(state, local_t2p_l2209_153e489c1a_0, local_t2p_l2210_b4a30a906c_1, local_t2p_l2211_88f19e068a_2, local_t2p_l2212_cbd54913f3_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4dcd65be2a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4dcd65be2a, unit_267b7e6535c3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4dcd65be2a:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4dcd65be2a = True
    with state._heap.frame(state, (local_t2p_l2209_153e489c1a_0, local_t2p_l2210_b4a30a906c_1, local_t2p_l2211_88f19e068a_2, local_t2p_l2212_cbd54913f3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2212_cbd54913f3_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2209_153e489c1a_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2210_b4a30a906c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2212_cbd54913f3_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2212_cbd54913f3_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_19e459b715(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4f57a833d1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4f57a833d1(state, local_t2p_l2243_4c84cda429_0, local_t2p_l2244_fba5a58686_1, local_t2p_l2245_ae922251fc_2, local_t2p_l2246_14a87b5388_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4f57a833d1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f57a833d1, unit_31a6101285ef, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f57a833d1:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f57a833d1 = True
    with state._heap.frame(state, (local_t2p_l2243_4c84cda429_0, local_t2p_l2244_fba5a58686_1, local_t2p_l2245_ae922251fc_2, local_t2p_l2246_14a87b5388_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2246_14a87b5388_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2243_4c84cda429_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2244_fba5a58686_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2246_14a87b5388_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2246_14a87b5388_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_2f21ea4664(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_11c91ed168 = False
def fn____npm_cache_packages_e149b34141797f1bdf_11c91ed168(state, local_t2p_l2281_1e151c0f9a_0, local_t2p_l2282_669bd9c4bd_1, local_t2p_l2283_2dbf54724d_2, local_t2p_l2284_7efd6eda57_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_11c91ed168"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_11c91ed168, unit_c5fed1039dd5, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_11c91ed168:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_11c91ed168 = True
    with state._heap.frame(state, (local_t2p_l2281_1e151c0f9a_0, local_t2p_l2282_669bd9c4bd_1, local_t2p_l2283_2dbf54724d_2, local_t2p_l2284_7efd6eda57_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2284_7efd6eda57_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2281_1e151c0f9a_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2282_669bd9c4bd_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2284_7efd6eda57_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2284_7efd6eda57_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_11449508f6(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5d3c3017d1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5d3c3017d1(state, local_t2p_l2504_d6031db121_0, local_t2p_l2505_1c3aa28386_1, local_t2p_l2506_34ed1a4d15_2, local_t2p_l2507_bb95c5d350_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5d3c3017d1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d3c3017d1, unit_232313f05355, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d3c3017d1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d3c3017d1 = True
    with state._heap.frame(state, (local_t2p_l2504_d6031db121_0, local_t2p_l2505_1c3aa28386_1, local_t2p_l2506_34ed1a4d15_2, local_t2p_l2507_bb95c5d350_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2507_bb95c5d350_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = "-"
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_6, value_9)
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_13)
                if value_14:
                    value_16 = "+"
                    value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                    _stmt_stack[-1].append(value_17)
                    value_15 = value_17
                else:
                    value_18 = "/"
                    value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                    _stmt_stack[-1].append(value_19)
                    value_15 = value_19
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_30e6948263 = False
def fn____npm_cache_packages_e149b34141797f1bdf_30e6948263(state, local_t2p_l2508_dd3d0ef52f_0, local_t2p_l2509_1ef07e09bb_1, local_t2p_l2510_bf52f78d02_2, local_t2p_l2511_967afc32c6_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_30e6948263"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_30e6948263, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_30e6948263:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_30e6948263 = True
    with state._heap.frame(state, (local_t2p_l2508_dd3d0ef52f_0, local_t2p_l2509_1ef07e09bb_1, local_t2p_l2510_bf52f78d02_2, local_t2p_l2511_967afc32c6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2511_967afc32c6_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2508_dd3d0ef52f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2509_1ef07e09bb_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2511_967afc32c6_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn____npm_cache_packages_e149b34141797f1bdf_5d3c3017d1(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e5981fe557 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e5981fe557(state, local_t2p_l2575_ec1aeecb31_0, local_t2p_l2576_19fa634d29_1, local_t2p_l2577_5dbd7d6354_2, local_t2p_l2578_5d88f8a45d_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e5981fe557"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e5981fe557, unit_6b0841f9b1e1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e5981fe557:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e5981fe557 = True
    with state._heap.frame(state, (local_t2p_l2575_ec1aeecb31_0, local_t2p_l2576_19fa634d29_1, local_t2p_l2577_5dbd7d6354_2, local_t2p_l2578_5d88f8a45d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2576_19fa634d29_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2578_5d88f8a45d_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2575_ec1aeecb31_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2578_5d88f8a45d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_97f16d0779(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9cb69dd6d9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9cb69dd6d9(state, local_t2p_l3007_ea8d16d77c_0, local_t2p_l3008_50fe057c14_1, local_t2p_l3009_cb549b8a5f_2, local_t2p_l3010_fc6055190d_3, local_t2p_l3011_99f9ac30b2_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9cb69dd6d9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9cb69dd6d9, unit_c5fed1039dd5, unit_f22fe843b75e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9cb69dd6d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9cb69dd6d9 = True
    with state._heap.frame(state, (local_t2p_l3007_ea8d16d77c_0, local_t2p_l3008_50fe057c14_1, local_t2p_l3009_cb549b8a5f_2, local_t2p_l3010_fc6055190d_3, local_t2p_l3011_99f9ac30b2_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3007_ea8d16d77c_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3011_99f9ac30b2_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3008_50fe057c14_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3009_cb549b8a5f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3011_99f9ac30b2_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3011_99f9ac30b2_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_4db27e6fc5(state, value_7, value_9, value_11, value_13, value_18, value_23)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f61e396316 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f61e396316(state, local_t2p_l3040_8d4f556b85_0, local_t2p_l3041_22d1556d89_1, local_t2p_l3042_efd38612e3_2, local_t2p_l3043_9c24a53cc0_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f61e396316"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f61e396316, unit_31a6101285ef, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f61e396316:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f61e396316 = True
    with state._heap.frame(state, (local_t2p_l3040_8d4f556b85_0, local_t2p_l3041_22d1556d89_1, local_t2p_l3042_efd38612e3_2, local_t2p_l3043_9c24a53cc0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3043_9c24a53cc0_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3040_8d4f556b85_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3041_22d1556d89_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3043_9c24a53cc0_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_55dc62611f(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9b6e195a6f = False
def fn____npm_cache_packages_e149b34141797f1bdf_9b6e195a6f(state, local_t2p_l3476_289290005a_0, local_t2p_l3477_56ed6d0db1_1, local_t2p_l3478_580a49d891_2, local_t2p_l3479_a63f242e84_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9b6e195a6f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b6e195a6f, unit_b2f09dbb9d56, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b6e195a6f:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b6e195a6f = True
    with state._heap.frame(state, (local_t2p_l3476_289290005a_0, local_t2p_l3477_56ed6d0db1_1, local_t2p_l3478_580a49d891_2, local_t2p_l3479_a63f242e84_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3477_56ed6d0db1_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3479_a63f242e84_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3476_289290005a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3479_a63f242e84_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_561206c11d(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e23bf30a64 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e23bf30a64(state, local_t2p_l4222_f0b2fb042e_0, local_t2p_l4223_4dd8fc9f3e_1, local_t2p_l4224_475dc8e800_2, local_t2p_l4225_3dad83616b_3, local_t2p_l4226_8d368234c7_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e23bf30a64"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e23bf30a64, unit_4d89f1d7a209, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d2a563a02b60, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e23bf30a64:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e23bf30a64 = True
    with state._heap.frame(state, (local_t2p_l4222_f0b2fb042e_0, local_t2p_l4223_4dd8fc9f3e_1, local_t2p_l4224_475dc8e800_2, local_t2p_l4225_3dad83616b_3, local_t2p_l4226_8d368234c7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l4226_8d368234c7_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("issues")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l4227_b88b0e01ce_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l4227_b88b0e01ce_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l4227_b88b0e01ce_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "map"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l4228_d14ce1e9de_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l4228_d14ce1e9de_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l4227_b88b0e01ce_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l4228_d14ce1e9de_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l4229_d4d720e5c6_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l4229_d4d720e5c6_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l4229_d4d720e5c6_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l4227_b88b0e01ce_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l4228_d14ce1e9de_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = _Cell("")
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(1.0)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("(iss) => util.finalizeIssue(iss, ctx, core.config())")
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(False)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(True)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l4222_f0b2fb042e_0.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            def value_37(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_390262b43f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_38 = capture0.get()
                                    value_39 = _storage._copy_e18b50ad06c684(value_38, True)
                                    value_40 = _Cell(value_39)
                                    return value_37(value_40)
                                return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_390262b43f, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_390262b43f), (state, capture0,))
                            value_41 = _roots.keep(value_37(value_36))
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_30, value_31, value_32, value_33, value_34, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _roots.keep(_Vector([value_44], 1))
                            local_t2p_l4230_408727ff8f_45 = _roots.bind(_Cell(value_45))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_47 = _roots.keep(local_t2p_l4230_408727ff8f_45)
                        value_48 = value_47
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = value_50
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4dc8fc69ef = False
def fn____npm_cache_packages_e149b34141797f1bdf_4dc8fc69ef(state, local_t2p_l4422_c7c7618fe5_0, local_t2p_l4423_2cf44da0e2_1, local_t2p_l4424_2fdbad544e_2, local_t2p_l4425_a3386ca1ce_3, local_t2p_l4426_1bf0a68516_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4dc8fc69ef"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4dc8fc69ef, unit_6b0841f9b1e1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4dc8fc69ef:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4dc8fc69ef = True
    with state._heap.frame(state, (local_t2p_l4422_c7c7618fe5_0, local_t2p_l4423_2cf44da0e2_1, local_t2p_l4424_2fdbad544e_2, local_t2p_l4425_a3386ca1ce_3, local_t2p_l4426_1bf0a68516_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4422_c7c7618fe5_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4426_1bf0a68516_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4423_2cf44da0e2_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4424_2fdbad544e_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4426_1bf0a68516_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4426_1bf0a68516_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_d846b98eb9(state, value_7, value_9, value_11, value_13, value_18, value_23)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_077431d8cd = False
def fn____npm_cache_packages_e149b34141797f1bdf_077431d8cd(state, local_t2p_l4604_eeb05fc779_0, local_t2p_l4605_4c25f472ba_1, local_t2p_l4606_f98f60951d_2, local_t2p_l4607_92fd681b0f_3, local_t2p_l4608_a934ad9554_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_077431d8cd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_077431d8cd, unit_571c9e1ba29a, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_077431d8cd:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_077431d8cd = True
    with state._heap.frame(state, (local_t2p_l4604_eeb05fc779_0, local_t2p_l4605_4c25f472ba_1, local_t2p_l4606_f98f60951d_2, local_t2p_l4607_92fd681b0f_3, local_t2p_l4608_a934ad9554_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4604_eeb05fc779_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4608_a934ad9554_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4605_4c25f472ba_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4606_f98f60951d_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4608_a934ad9554_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l4608_a934ad9554_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_97b4985d31(state, value_7, value_9, value_11, value_13, value_18, value_23)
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
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_ce2ede3686(state, local_t2p_l5039_8c85573b85_0, local_t2p_l5040_b8807351f0_1, local_t2p_l5041_c2e912a596_2, local_t2p_l5042_c6fa46c8cc_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ce2ede3686"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = local_t2p_l5039_8c85573b85_0.get()
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l5039_8c85573b85_0, local_t2p_l5040_b8807351f0_1, local_t2p_l5041_c2e912a596_2, local_t2p_l5042_c6fa46c8cc_3, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bc9332d610 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bc9332d610(state, local_t2p_l5520_eba577840b_0, local_t2p_l5521_f003551321_1, local_t2p_l5522_8b5260a9b1_2, local_t2p_l5523_7ffd1ae5c8_3, local_t2p_l5524_6b9314f564_4, local_t2p_l5525_e1cb397dc2_5, local_t2p_l5526_be9e24571e_6, local_t2p_l5527_17d7acec87_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bc9332d610"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc9332d610, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_3d8dc11f01f2, unit_4d89f1d7a209, unit_51fda80c043a, unit_571c9e1ba29a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc9332d610:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc9332d610 = True
    with state._heap.frame(state, (local_t2p_l5520_eba577840b_0, local_t2p_l5521_f003551321_1, local_t2p_l5522_8b5260a9b1_2, local_t2p_l5523_7ffd1ae5c8_3, local_t2p_l5524_6b9314f564_4, local_t2p_l5525_e1cb397dc2_5, local_t2p_l5526_be9e24571e_6, local_t2p_l5527_17d7acec87_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("input")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l5528_834cc16ee2_11 = value_11
                _roots.scopes[-1].append(local_t2p_l5528_834cc16ee2_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("proms")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l5529_6ff2d847e2_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("abortEarly")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l5530_e17dcdfec4_19 = _roots.bind(_Cell(value_19))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("seen")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l5531_21314cfc2c_23 = _roots.bind(_Cell(value_23))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l5528_834cc16ee2_11
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l5526_be9e24571e_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("value")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l5528_834cc16ee2_11
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("Set")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_36, value_40)
                value_42 = value_41
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_44)
                value_46 = not (value_45)
                value_47 = value_46
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_49)
                if value_50:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l5526_be9e24571e_6.get()
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell("issues")
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                                _stmt_stack[-1].append(value_54)
                                local_t2p_l5532_2bbdda54c0_54 = value_54
                                _roots.scopes[-1].append(local_t2p_l5532_2bbdda54c0_54)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_56 = local_t2p_l5532_2bbdda54c0_54
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = "push"
                                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_57, value_60)
                                _stmt_stack[-1].append(value_61)
                                local_t2p_l5533_6373c4c49f_61 = value_61
                                _roots.scopes[-1].append(local_t2p_l5533_6373c4c49f_61)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_63 = local_t2p_l5532_2bbdda54c0_54
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = local_t2p_l5533_6373c4c49f_61
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_64, value_66)
                                _stmt_stack[-1].append(value_67)
                                local_t2p_l5534_e693b8547c_67 = value_67
                                _roots.scopes[-1].append(local_t2p_l5534_e693b8547c_67)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_69 = local_t2p_l5534_e693b8547c_67
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = local_t2p_l5532_2bbdda54c0_54
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = local_t2p_l5533_6373c4c49f_61
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_75 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_75)
                                            local_t2p_l5535_07b0f9babc_75 = value_75
                                            _roots.scopes[-1].append(local_t2p_l5535_07b0f9babc_75)
                                        with _roots.heap.statement_context:
                                            value_77 = local_t2p_l5535_07b0f9babc_75
                                            value_78 = _Cell(value_77)
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = _Cell("input")
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = local_t2p_l5528_834cc16ee2_11
                                            value_81 = _Cell(value_80)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _Cell(value_82)
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_78, value_79, value_83)
                                        with _roots.heap.statement_context:
                                            value_85 = local_t2p_l5535_07b0f9babc_75
                                            value_86 = _Cell(value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = _Cell("inst")
                                            _stmt_stack[-1].append(value_87)
                                            value_88 = local_t2p_l5520_eba577840b_0.get()
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = _Cell(value_88)
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_86, value_87, value_89)
                                        with _roots.heap.statement_context:
                                            value_91 = local_t2p_l5535_07b0f9babc_75
                                            value_92 = _Cell(value_91)
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = _Cell("expected")
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = "set"
                                            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = _Cell(value_95)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_92, value_93, value_96)
                                        with _roots.heap.statement_context:
                                            value_98 = local_t2p_l5535_07b0f9babc_75
                                            value_99 = _Cell(value_98)
                                            _stmt_stack[-1].append(value_99)
                                            value_100 = _Cell("code")
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = "invalid_type"
                                            value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = _Cell(value_102)
                                            _stmt_stack[-1].append(value_103)
                                            value_104 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_99, value_100, value_103)
                                        value_105 = local_t2p_l5535_07b0f9babc_75
                                        value_106 = value_105
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _roots.keep(_Vector([value_107], 1))
                                    local_t2p_l5536_fa15af016f_108 = _roots.bind(_Cell(value_108))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_110 = _roots.keep(local_t2p_l5536_fa15af016f_108)
                                value_111 = value_110
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_70, value_72, value_74, value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = value_113
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_115 = local_t2p_l5526_be9e24571e_6.get()
                        _stmt_stack[-1].append(value_115)
                        raise _Return(value_115)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_116 = local_t2p_l5529_6ff2d847e2_15.get()
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                with _roots.heap.scope_context:
                    try:
                        value_118 = _Vector([], 0)
                        local_t2p_l5537_de0d8ff84b_118 = _roots.bind(_Cell(value_118))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_120 = _roots.keep(local_t2p_l5537_de0d8ff84b_118)
                    value_121 = value_120
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_117, value_124)
            except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_126 = local_t2p_l5526_be9e24571e_6.get()
                        local_t2p_l5538_9447dba6c7_126 = value_126
                        _roots.scopes[-1].append(local_t2p_l5538_9447dba6c7_126)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_128 = "value"
                        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
                        local_t2p_l5539_638df6e3af_129 = value_129
                        _roots.scopes[-1].append(local_t2p_l5539_638df6e3af_129)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_131 = local_t2p_l5522_8b5260a9b1_2.get()
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_134)
                            if value_135:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_137 = local_t2p_l5522_8b5260a9b1_2.get()
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = _Cell(value_137)
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                                        _stmt_stack[-1].append(value_139)
                                        local_t2p_l5540_59b4d90a49_139 = value_139
                                        _roots.scopes[-1].append(local_t2p_l5540_59b4d90a49_139)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_141 = local_t2p_l5540_59b4d90a49_139
                                        value_142 = _Cell(value_141)
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = "alloc"
                                        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = _Cell(value_144)
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_142, value_145)
                                        _stmt_stack[-1].append(value_146)
                                        local_t2p_l5541_f5f1829c96_146 = value_146
                                        _roots.scopes[-1].append(local_t2p_l5541_f5f1829c96_146)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_148 = local_t2p_l5540_59b4d90a49_139
                                        value_149 = _Cell(value_148)
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = local_t2p_l5541_f5f1829c96_146
                                        value_151 = _Cell(value_150)
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_149, value_151)
                                        _stmt_stack[-1].append(value_152)
                                        local_t2p_l5542_b41fa969a4_152 = value_152
                                        _roots.scopes[-1].append(local_t2p_l5542_b41fa969a4_152)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_154 = local_t2p_l5542_b41fa969a4_152
                                    value_155 = _Cell(value_154)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = local_t2p_l5540_59b4d90a49_139
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = local_t2p_l5541_f5f1829c96_146
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_160 = local_t2p_l5520_eba577840b_0.get()
                                            _stmt_stack[-1].append(value_160)
                                            value_161 = _Cell(value_160)
                                            _stmt_stack[-1].append(value_161)
                                            value_162 = local_t2p_l5526_be9e24571e_6.get()
                                            _stmt_stack[-1].append(value_162)
                                            value_163 = _Cell(value_162)
                                            _stmt_stack[-1].append(value_163)
                                            value_164 = _Cell("Set")
                                            _stmt_stack[-1].append(value_164)
                                            value_165 = _Cell(True)
                                            _stmt_stack[-1].append(value_165)
                                            value_166 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_164, value_165)
                                            _stmt_stack[-1].append(value_166)
                                            value_167 = _Cell(value_166)
                                            _stmt_stack[-1].append(value_167)
                                            def value_168():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_169 = _Vector([], 0)
                                                        local_t2p_l5543_704b93c567_169 = _roots.bind(_Cell(value_169))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_171 = _roots.keep(local_t2p_l5543_704b93c567_169)
                                                    value_172 = value_171
                                                return value_172
                                            value_173 = _roots.keep(value_168())
                                            value_174 = _Cell(value_173)
                                            _stmt_stack[-1].append(value_174)
                                            value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_167, value_174)
                                            _stmt_stack[-1].append(value_175)
                                            value_176 = _Cell(value_175)
                                            _stmt_stack[-1].append(value_176)
                                            value_177 = local_t2p_l5527_17d7acec87_7.get()
                                            _stmt_stack[-1].append(value_177)
                                            value_178 = _Cell(value_177)
                                            _stmt_stack[-1].append(value_178)
                                            value_179 = _roots.keep(_Vector([value_161, value_163, value_176, value_178], 4))
                                            local_t2p_l5544_9e03a0bf25_179 = _roots.bind(_Cell(value_179))
                                        value_181 = _roots.keep(local_t2p_l5544_9e03a0bf25_179)
                                        value_182 = value_181
                                    value_183 = _Cell(value_182)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_155, value_157, value_159, value_183)
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = value_184
                                value_136 = value_185
                            else:
                                value_186 = _Cell("Set")
                                _stmt_stack[-1].append(value_186)
                                value_187 = _Cell(True)
                                _stmt_stack[-1].append(value_187)
                                value_188 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_186, value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = _Cell(value_188)
                                _stmt_stack[-1].append(value_189)
                                with _roots.heap.scope_context:
                                    try:
                                        value_190 = _Vector([], 0)
                                        local_t2p_l5545_b606b9f927_190 = _roots.bind(_Cell(value_190))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_192 = _roots.keep(local_t2p_l5545_b606b9f927_190)
                                    value_193 = value_192
                                value_194 = _Cell(value_193)
                                _stmt_stack[-1].append(value_194)
                                value_195 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_189, value_194)
                                _stmt_stack[-1].append(value_195)
                                value_136 = value_195
                            local_t2p_l5546_92cc4db50a_195 = value_136
                            _roots.scopes[-1].append(local_t2p_l5546_92cc4db50a_195)
                        _stmt_stack.append([])
                        try:
                            value_197 = local_t2p_l5538_9447dba6c7_126
                            value_198 = _Cell(value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = local_t2p_l5539_638df6e3af_129
                            value_200 = _Cell(value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = local_t2p_l5546_92cc4db50a_195
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = _Cell(True)
                            _stmt_stack[-1].append(value_203)
                            value_204 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_198, value_200, value_202, value_203)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_205 = local_t2p_l5546_92cc4db50a_195
                        value_206 = value_205
                    value_207 = _roots.keep(value_206)
            _stmt_stack.append([])
            try:
                value_208 = local_t2p_l5530_e17dcdfec4_19.get()
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                with _roots.heap.scope_context:
                    try:
                        value_210 = local_t2p_l5527_17d7acec87_7.get()
                        local_t2p_l5547_dd159ccf0e_210 = value_210
                        _roots.scopes[-1].append(local_t2p_l5547_dd159ccf0e_210)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_212 = local_t2p_l5547_dd159ccf0e_210
                    value_213 = value_212.tag
                    value_214 = value_213 == 0
                    value_215 = value_214
                    if not value_214:
                        value_216 = local_t2p_l5547_dd159ccf0e_210
                        value_217 = value_216.tag
                        value_218 = value_217 == 1
                        value_215 = value_218
                    if value_215:
                        value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_220)
                        value_219 = value_220
                    else:
                        value_221 = local_t2p_l5547_dd159ccf0e_210
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell("abortEarly")
                        _stmt_stack[-1].append(value_223)
                        value_224 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_222, value_223)
                        _stmt_stack[-1].append(value_224)
                        value_219 = value_224
                    value_225 = _roots.keep(value_219)
                value_226 = _Cell(value_225)
                _stmt_stack[-1].append(value_226)
                value_227 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_209, value_226)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_228 = local_t2p_l5531_21314cfc2c_23.get()
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = local_t2p_l5526_be9e24571e_6.get()
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = _Cell("issues")
                _stmt_stack[-1].append(value_232)
                value_233 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_231, value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell("length")
                _stmt_stack[-1].append(value_235)
                value_236 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_234, value_235)
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_229, value_237)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_239 = local_t2p_l5528_834cc16ee2_11
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_240)
                        _stmt_stack[-1].append(value_241)
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_242)
                        _stmt_stack[-1].append(value_243)
                        local_t2p_l5548_375202633a_243 = _roots.bind(_Cell(value_243))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_245 = local_t2p_l5548_375202633a_243.get()
                        _stmt_stack[-1].append(value_245)
                        value_246 = _Cell(value_245)
                        _stmt_stack[-1].append(value_246)
                        value_247 = _Cell(0.0)
                        _stmt_stack[-1].append(value_247)
                        value_248 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_246, value_247)
                        local_t2p_l5549_ce662886f6_248 = value_248
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_250 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_252 = local_t2p_l5549_ce662886f6_248
                                            value_253 = value_252 >= 0.0
                                            value_254 = value_253
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_254:
                                            break
                                        try:
                                            def value_255():
                                                nonlocal local_t2p_l5549_ce662886f6_248
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_256 = local_t2p_l5548_375202633a_243.get()
                                                        _stmt_stack[-1].append(value_256)
                                                        value_257 = _Cell(value_256)
                                                        _stmt_stack[-1].append(value_257)
                                                        value_258 = local_t2p_l5549_ce662886f6_248
                                                        value_259 = _Cell(value_258)
                                                        _stmt_stack[-1].append(value_259)
                                                        value_260 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_257, value_259)
                                                        _stmt_stack[-1].append(value_260)
                                                        local_t2p_l5550_ae43abeb25_260 = value_260
                                                        _roots.scopes[-1].append(local_t2p_l5550_ae43abeb25_260)
                                                    with _roots.heap.statement_context:
                                                        value_262 = _Cell("result")
                                                        _stmt_stack[-1].append(value_262)
                                                        value_263 = _Cell(False)
                                                        _stmt_stack[-1].append(value_263)
                                                        value_264 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_262, value_263)
                                                        _stmt_stack[-1].append(value_264)
                                                        local_t2p_l5551_cd7f8793fd_264 = value_264
                                                        _roots.scopes[-1].append(local_t2p_l5551_cd7f8793fd_264)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_266 = local_t2p_l5530_e17dcdfec4_19.get()
                                                                _stmt_stack[-1].append(value_266)
                                                                value_267 = _Cell(value_266)
                                                                _stmt_stack[-1].append(value_267)
                                                                value_268 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_267)
                                                                _stmt_stack[-1].append(value_268)
                                                                local_t2p_l5552_856def3f44_268 = value_268
                                                                _roots.scopes[-1].append(local_t2p_l5552_856def3f44_268)
                                                            value_270 = local_t2p_l5552_856def3f44_268
                                                            value_271 = _Cell(value_270)
                                                            _stmt_stack[-1].append(value_271)
                                                            value_272 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_271)
                                                            if value_272:
                                                                value_274 = local_t2p_l5526_be9e24571e_6.get()
                                                                _stmt_stack[-1].append(value_274)
                                                                value_275 = _Cell(value_274)
                                                                _stmt_stack[-1].append(value_275)
                                                                value_276 = _Cell("issues")
                                                                _stmt_stack[-1].append(value_276)
                                                                value_277 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_275, value_276)
                                                                _stmt_stack[-1].append(value_277)
                                                                value_278 = _Cell(value_277)
                                                                _stmt_stack[-1].append(value_278)
                                                                value_279 = _Cell("length")
                                                                _stmt_stack[-1].append(value_279)
                                                                value_280 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_278, value_279)
                                                                _stmt_stack[-1].append(value_280)
                                                                value_281 = _Cell(value_280)
                                                                _stmt_stack[-1].append(value_281)
                                                                value_282 = local_t2p_l5531_21314cfc2c_23.get()
                                                                _stmt_stack[-1].append(value_282)
                                                                value_283 = _Cell(value_282)
                                                                _stmt_stack[-1].append(value_283)
                                                                value_284 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_283)
                                                                _stmt_stack[-1].append(value_284)
                                                                value_285 = _Cell(value_284)
                                                                _stmt_stack[-1].append(value_285)
                                                                value_286 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_281, value_285)
                                                                value_287 = not (value_286)
                                                                value_288 = value_287
                                                                value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_288,))
                                                                _stmt_stack[-1].append(value_289)
                                                                value_273 = value_289
                                                            else:
                                                                value_290 = local_t2p_l5552_856def3f44_268
                                                                value_273 = value_290
                                                            value_291 = _roots.keep(value_273)
                                                        value_292 = _Cell(value_291)
                                                        _stmt_stack[-1].append(value_292)
                                                        value_293 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_292)
                                                        if value_293:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_294 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                        _stmt_stack[-1].append(value_294)
                                                                        value_295 = _Cell(value_294)
                                                                        _stmt_stack[-1].append(value_295)
                                                                        value_296 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_295)
                                                                        _stmt_stack[-1].append(value_296)
                                                                        local_t2p_l5553_ae928763ee_296 = value_296
                                                                        _roots.scopes[-1].append(local_t2p_l5553_ae928763ee_296)
                                                                    with _roots.heap.statement_context:
                                                                        value_298 = local_t2p_l5553_ae928763ee_296
                                                                        value_299 = _Cell(value_298)
                                                                        _stmt_stack[-1].append(value_299)
                                                                        value_300 = "aborted"
                                                                        value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_300,))
                                                                        _stmt_stack[-1].append(value_301)
                                                                        value_302 = _Cell(value_301)
                                                                        _stmt_stack[-1].append(value_302)
                                                                        value_303 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_299, value_302)
                                                                        _stmt_stack[-1].append(value_303)
                                                                        local_t2p_l5554_73616c6d0e_303 = value_303
                                                                        _roots.scopes[-1].append(local_t2p_l5554_73616c6d0e_303)
                                                                    with _roots.heap.statement_context:
                                                                        value_305 = local_t2p_l5553_ae928763ee_296
                                                                        value_306 = _Cell(value_305)
                                                                        _stmt_stack[-1].append(value_306)
                                                                        value_307 = local_t2p_l5554_73616c6d0e_303
                                                                        value_308 = _Cell(value_307)
                                                                        _stmt_stack[-1].append(value_308)
                                                                        value_309 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_306, value_308)
                                                                        _stmt_stack[-1].append(value_309)
                                                                        local_t2p_l5555_71204de886_309 = value_309
                                                                        _roots.scopes[-1].append(local_t2p_l5555_71204de886_309)
                                                                    value_311 = local_t2p_l5555_71204de886_309
                                                                    value_312 = _Cell(value_311)
                                                                    _stmt_stack[-1].append(value_312)
                                                                    value_313 = local_t2p_l5553_ae928763ee_296
                                                                    value_314 = _Cell(value_313)
                                                                    _stmt_stack[-1].append(value_314)
                                                                    value_315 = local_t2p_l5554_73616c6d0e_303
                                                                    value_316 = _Cell(value_315)
                                                                    _stmt_stack[-1].append(value_316)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_317 = local_t2p_l5526_be9e24571e_6.get()
                                                                            _stmt_stack[-1].append(value_317)
                                                                            value_318 = _Cell(value_317)
                                                                            _stmt_stack[-1].append(value_318)
                                                                            value_319 = local_t2p_l5531_21314cfc2c_23.get()
                                                                            _stmt_stack[-1].append(value_319)
                                                                            value_320 = _Cell(value_319)
                                                                            _stmt_stack[-1].append(value_320)
                                                                            value_321 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_320)
                                                                            _stmt_stack[-1].append(value_321)
                                                                            value_322 = _Cell(value_321)
                                                                            _stmt_stack[-1].append(value_322)
                                                                            value_323 = _roots.keep(_Vector([value_318, value_322], 2))
                                                                            local_t2p_l5556_4e4d08b0a8_323 = _roots.bind(_Cell(value_323))
                                                                        value_325 = _roots.keep(local_t2p_l5556_4e4d08b0a8_323)
                                                                        value_326 = value_325
                                                                    value_327 = _Cell(value_326)
                                                                    _stmt_stack[-1].append(value_327)
                                                                    value_328 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_312, value_314, value_316, value_327)
                                                                    _stmt_stack[-1].append(value_328)
                                                                    value_329 = value_328
                                                                value_330 = _Cell(value_329)
                                                                _stmt_stack[-1].append(value_330)
                                                                value_331 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_330)
                                                                if value_331:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_332 = local_t2p_l5526_be9e24571e_6.get()
                                                                            _stmt_stack[-1].append(value_332)
                                                                            value_333 = _Cell(value_332)
                                                                            _stmt_stack[-1].append(value_333)
                                                                            value_334 = _Cell("issues")
                                                                            _stmt_stack[-1].append(value_334)
                                                                            value_335 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_333, value_334)
                                                                            _stmt_stack[-1].append(value_335)
                                                                            value_336 = _Cell(value_335)
                                                                            _stmt_stack[-1].append(value_336)
                                                                            value_337 = _Cell("length")
                                                                            _stmt_stack[-1].append(value_337)
                                                                            value_338 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_336, value_337)
                                                                            _stmt_stack[-1].append(value_338)
                                                                            local_t2p_l5557_82d2fe90bd_338 = value_338
                                                                            _roots.scopes[-1].append(local_t2p_l5557_82d2fe90bd_338)
                                                                        with _roots.heap.statement_context:
                                                                            value_340 = local_t2p_l5531_21314cfc2c_23.get()
                                                                            _stmt_stack[-1].append(value_340)
                                                                            value_341 = _Cell(value_340)
                                                                            _stmt_stack[-1].append(value_341)
                                                                            value_342 = local_t2p_l5557_82d2fe90bd_338
                                                                            value_343 = _Cell(value_342)
                                                                            _stmt_stack[-1].append(value_343)
                                                                            value_344 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_341, value_343)
                                                                        value_345 = local_t2p_l5557_82d2fe90bd_338
                                                                        value_346 = value_345
                                                                    value_347 = _roots.keep(value_346)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_348 = local_t2p_l5551_cd7f8793fd_264
                                                        value_349 = _Cell(value_348)
                                                        _stmt_stack[-1].append(value_349)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_350 = local_t2p_l5521_f003551321_1.get()
                                                                _stmt_stack[-1].append(value_350)
                                                                value_351 = _Cell(value_350)
                                                                _stmt_stack[-1].append(value_351)
                                                                value_352 = _Cell("valueType")
                                                                _stmt_stack[-1].append(value_352)
                                                                value_353 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_351, value_352)
                                                                _stmt_stack[-1].append(value_353)
                                                                value_354 = _Cell(value_353)
                                                                _stmt_stack[-1].append(value_354)
                                                                value_355 = _Cell("_zod")
                                                                _stmt_stack[-1].append(value_355)
                                                                value_356 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_354, value_355)
                                                                _stmt_stack[-1].append(value_356)
                                                                local_t2p_l5558_0b08288d38_356 = value_356
                                                                _roots.scopes[-1].append(local_t2p_l5558_0b08288d38_356)
                                                            with _roots.heap.statement_context:
                                                                value_358 = local_t2p_l5558_0b08288d38_356
                                                                value_359 = _Cell(value_358)
                                                                _stmt_stack[-1].append(value_359)
                                                                value_360 = "run"
                                                                value_361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_360,))
                                                                _stmt_stack[-1].append(value_361)
                                                                value_362 = _Cell(value_361)
                                                                _stmt_stack[-1].append(value_362)
                                                                value_363 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_359, value_362)
                                                                _stmt_stack[-1].append(value_363)
                                                                local_t2p_l5559_20862c0365_363 = value_363
                                                                _roots.scopes[-1].append(local_t2p_l5559_20862c0365_363)
                                                            with _roots.heap.statement_context:
                                                                value_365 = local_t2p_l5558_0b08288d38_356
                                                                value_366 = _Cell(value_365)
                                                                _stmt_stack[-1].append(value_366)
                                                                value_367 = local_t2p_l5559_20862c0365_363
                                                                value_368 = _Cell(value_367)
                                                                _stmt_stack[-1].append(value_368)
                                                                value_369 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_366, value_368)
                                                                _stmt_stack[-1].append(value_369)
                                                                local_t2p_l5560_71c1c8b707_369 = value_369
                                                                _roots.scopes[-1].append(local_t2p_l5560_71c1c8b707_369)
                                                            value_371 = local_t2p_l5560_71c1c8b707_369
                                                            value_372 = _Cell(value_371)
                                                            _stmt_stack[-1].append(value_372)
                                                            value_373 = local_t2p_l5558_0b08288d38_356
                                                            value_374 = _Cell(value_373)
                                                            _stmt_stack[-1].append(value_374)
                                                            value_375 = local_t2p_l5559_20862c0365_363
                                                            value_376 = _Cell(value_375)
                                                            _stmt_stack[-1].append(value_376)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_377 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                            _stmt_stack[-1].append(value_377)
                                                                            local_t2p_l5561_1b3cf8aa69_377 = value_377
                                                                            _roots.scopes[-1].append(local_t2p_l5561_1b3cf8aa69_377)
                                                                        with _roots.heap.statement_context:
                                                                            value_379 = local_t2p_l5561_1b3cf8aa69_377
                                                                            value_380 = _Cell(value_379)
                                                                            _stmt_stack[-1].append(value_380)
                                                                            value_381 = _Cell("value")
                                                                            _stmt_stack[-1].append(value_381)
                                                                            value_382 = local_t2p_l5550_ae43abeb25_260
                                                                            value_383 = _Cell(value_382)
                                                                            _stmt_stack[-1].append(value_383)
                                                                            value_384 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_380, value_381, value_383)
                                                                        with _roots.heap.statement_context:
                                                                            value_385 = local_t2p_l5561_1b3cf8aa69_377
                                                                            value_386 = _Cell(value_385)
                                                                            _stmt_stack[-1].append(value_386)
                                                                            value_387 = _Cell("issues")
                                                                            _stmt_stack[-1].append(value_387)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_388 = _Vector([], 0)
                                                                                    local_t2p_l5562_dc1dc8c75a_388 = _roots.bind(_Cell(value_388))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_390 = _roots.keep(local_t2p_l5562_dc1dc8c75a_388)
                                                                                value_391 = value_390
                                                                            value_392 = _Cell(value_391)
                                                                            _stmt_stack[-1].append(value_392)
                                                                            value_393 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_392)
                                                                            _stmt_stack[-1].append(value_393)
                                                                            value_394 = _Cell(value_393)
                                                                            _stmt_stack[-1].append(value_394)
                                                                            value_395 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_386, value_387, value_394)
                                                                        value_396 = local_t2p_l5561_1b3cf8aa69_377
                                                                        value_397 = value_396
                                                                    value_398 = _Cell(value_397)
                                                                    _stmt_stack[-1].append(value_398)
                                                                    value_399 = local_t2p_l5527_17d7acec87_7.get()
                                                                    _stmt_stack[-1].append(value_399)
                                                                    value_400 = _Cell(value_399)
                                                                    _stmt_stack[-1].append(value_400)
                                                                    value_401 = _roots.keep(_Vector([value_398, value_400], 2))
                                                                    local_t2p_l5563_8bfd7b2961_401 = _roots.bind(_Cell(value_401))
                                                                value_403 = _roots.keep(local_t2p_l5563_8bfd7b2961_401)
                                                                value_404 = value_403
                                                            value_405 = _Cell(value_404)
                                                            _stmt_stack[-1].append(value_405)
                                                            value_406 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_372, value_374, value_376, value_405)
                                                            _stmt_stack[-1].append(value_406)
                                                            value_407 = value_406
                                                        value_408 = _Cell(value_407)
                                                        _stmt_stack[-1].append(value_408)
                                                        value_409 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_349, value_408)
                                                    with _roots.heap.statement_context:
                                                        value_410 = local_t2p_l5551_cd7f8793fd_264
                                                        value_411 = _Cell(value_410)
                                                        _stmt_stack[-1].append(value_411)
                                                        value_412 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_411)
                                                        _stmt_stack[-1].append(value_412)
                                                        value_413 = _Cell(value_412)
                                                        _stmt_stack[-1].append(value_413)
                                                        value_414 = _Cell("Promise")
                                                        _stmt_stack[-1].append(value_414)
                                                        value_415 = _Cell(True)
                                                        _stmt_stack[-1].append(value_415)
                                                        value_416 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_414, value_415)
                                                        _stmt_stack[-1].append(value_416)
                                                        value_417 = _Cell(value_416)
                                                        _stmt_stack[-1].append(value_417)
                                                        value_418 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_413, value_417)
                                                        value_419 = value_418
                                                        value_420 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_419,))
                                                        _stmt_stack[-1].append(value_420)
                                                        value_421 = _Cell(value_420)
                                                        _stmt_stack[-1].append(value_421)
                                                        value_422 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_421)
                                                        if value_422:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_423 = local_t2p_l5529_6ff2d847e2_15.get()
                                                                        _stmt_stack[-1].append(value_423)
                                                                        value_424 = _Cell(value_423)
                                                                        _stmt_stack[-1].append(value_424)
                                                                        value_425 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_424)
                                                                        _stmt_stack[-1].append(value_425)
                                                                        local_t2p_l5564_e465025f9b_425 = value_425
                                                                        _roots.scopes[-1].append(local_t2p_l5564_e465025f9b_425)
                                                                    with _roots.heap.statement_context:
                                                                        value_427 = local_t2p_l5564_e465025f9b_425
                                                                        value_428 = _Cell(value_427)
                                                                        _stmt_stack[-1].append(value_428)
                                                                        value_429 = "push"
                                                                        value_430 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_429,))
                                                                        _stmt_stack[-1].append(value_430)
                                                                        value_431 = _Cell(value_430)
                                                                        _stmt_stack[-1].append(value_431)
                                                                        value_432 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_428, value_431)
                                                                        _stmt_stack[-1].append(value_432)
                                                                        local_t2p_l5565_e035041482_432 = value_432
                                                                        _roots.scopes[-1].append(local_t2p_l5565_e035041482_432)
                                                                    with _roots.heap.statement_context:
                                                                        value_434 = local_t2p_l5564_e465025f9b_425
                                                                        value_435 = _Cell(value_434)
                                                                        _stmt_stack[-1].append(value_435)
                                                                        value_436 = local_t2p_l5565_e035041482_432
                                                                        value_437 = _Cell(value_436)
                                                                        _stmt_stack[-1].append(value_437)
                                                                        value_438 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_435, value_437)
                                                                        _stmt_stack[-1].append(value_438)
                                                                        local_t2p_l5566_ede7b839e1_438 = value_438
                                                                        _roots.scopes[-1].append(local_t2p_l5566_ede7b839e1_438)
                                                                    value_440 = local_t2p_l5566_ede7b839e1_438
                                                                    value_441 = _Cell(value_440)
                                                                    _stmt_stack[-1].append(value_441)
                                                                    value_442 = local_t2p_l5564_e465025f9b_425
                                                                    value_443 = _Cell(value_442)
                                                                    _stmt_stack[-1].append(value_443)
                                                                    value_444 = local_t2p_l5565_e035041482_432
                                                                    value_445 = _Cell(value_444)
                                                                    _stmt_stack[-1].append(value_445)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_446 = local_t2p_l5551_cd7f8793fd_264
                                                                                    value_447 = _Cell(value_446)
                                                                                    _stmt_stack[-1].append(value_447)
                                                                                    value_448 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_447)
                                                                                    _stmt_stack[-1].append(value_448)
                                                                                    local_t2p_l5567_c776d644f0_448 = value_448
                                                                                    _roots.scopes[-1].append(local_t2p_l5567_c776d644f0_448)
                                                                                with _roots.heap.statement_context:
                                                                                    value_450 = local_t2p_l5567_c776d644f0_448
                                                                                    value_451 = _Cell(value_450)
                                                                                    _stmt_stack[-1].append(value_451)
                                                                                    value_452 = "then"
                                                                                    value_453 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_452,))
                                                                                    _stmt_stack[-1].append(value_453)
                                                                                    value_454 = _Cell(value_453)
                                                                                    _stmt_stack[-1].append(value_454)
                                                                                    value_455 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_451, value_454)
                                                                                    _stmt_stack[-1].append(value_455)
                                                                                    local_t2p_l5568_ab9beed79d_455 = value_455
                                                                                    _roots.scopes[-1].append(local_t2p_l5568_ab9beed79d_455)
                                                                                with _roots.heap.statement_context:
                                                                                    value_457 = local_t2p_l5567_c776d644f0_448
                                                                                    value_458 = _Cell(value_457)
                                                                                    _stmt_stack[-1].append(value_458)
                                                                                    value_459 = local_t2p_l5568_ab9beed79d_455
                                                                                    value_460 = _Cell(value_459)
                                                                                    _stmt_stack[-1].append(value_460)
                                                                                    value_461 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_458, value_460)
                                                                                    _stmt_stack[-1].append(value_461)
                                                                                    local_t2p_l5569_3a6cd518e0_461 = value_461
                                                                                    _roots.scopes[-1].append(local_t2p_l5569_3a6cd518e0_461)
                                                                                value_463 = local_t2p_l5569_3a6cd518e0_461
                                                                                value_464 = _Cell(value_463)
                                                                                _stmt_stack[-1].append(value_464)
                                                                                value_465 = local_t2p_l5567_c776d644f0_448
                                                                                value_466 = _Cell(value_465)
                                                                                _stmt_stack[-1].append(value_466)
                                                                                value_467 = local_t2p_l5568_ab9beed79d_455
                                                                                value_468 = _Cell(value_467)
                                                                                _stmt_stack[-1].append(value_468)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_469 = _Cell("")
                                                                                        _stmt_stack[-1].append(value_469)
                                                                                        value_470 = _Cell(1.0)
                                                                                        _stmt_stack[-1].append(value_470)
                                                                                        value_471 = _Cell("(result) => handleSetResult(result, payload)")
                                                                                        _stmt_stack[-1].append(value_471)
                                                                                        value_472 = _Cell(False)
                                                                                        _stmt_stack[-1].append(value_472)
                                                                                        value_473 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_473)
                                                                                        value_474 = local_t2p_l5526_be9e24571e_6.get()
                                                                                        _stmt_stack[-1].append(value_474)
                                                                                        value_475 = _Cell(value_474)
                                                                                        _stmt_stack[-1].append(value_475)
                                                                                        def value_476(capture0):
                                                                                            def invoke(argument1, argument2, argument3, argument4):
                                                                                                return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_ca9c465015(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                                            def clone():
                                                                                                value_477 = capture0.get()
                                                                                                value_478 = _storage._copy_e18b50ad06c684(value_477, True)
                                                                                                value_479 = _Cell(value_478)
                                                                                                return value_476(value_479)
                                                                                            return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_ca9c465015, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_ca9c465015), (state, capture0,))
                                                                                        value_480 = _roots.keep(value_476(value_475))
                                                                                        value_481 = _Cell(value_480)
                                                                                        _stmt_stack[-1].append(value_481)
                                                                                        value_482 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_469, value_470, value_471, value_472, value_473, value_481)
                                                                                        _stmt_stack[-1].append(value_482)
                                                                                        value_483 = _Cell(value_482)
                                                                                        _stmt_stack[-1].append(value_483)
                                                                                        value_484 = _roots.keep(_Vector([value_483], 1))
                                                                                        local_t2p_l5570_ad957108f7_484 = _roots.bind(_Cell(value_484))
                                                                                    value_486 = _roots.keep(local_t2p_l5570_ad957108f7_484)
                                                                                    value_487 = value_486
                                                                                value_488 = _Cell(value_487)
                                                                                _stmt_stack[-1].append(value_488)
                                                                                value_489 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_464, value_466, value_468, value_488)
                                                                                _stmt_stack[-1].append(value_489)
                                                                                value_490 = value_489
                                                                            value_491 = _Cell(value_490)
                                                                            _stmt_stack[-1].append(value_491)
                                                                            value_492 = _roots.keep(_Vector([value_491], 1))
                                                                            local_t2p_l5571_5f7cb37e49_492 = _roots.bind(_Cell(value_492))
                                                                        value_494 = _roots.keep(local_t2p_l5571_5f7cb37e49_492)
                                                                        value_495 = value_494
                                                                    value_496 = _Cell(value_495)
                                                                    _stmt_stack[-1].append(value_496)
                                                                    value_497 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_441, value_443, value_445, value_496)
                                                                    _stmt_stack[-1].append(value_497)
                                                                    value_498 = value_497
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_499 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:79537")
                                                                _stmt_stack[-1].append(value_499)
                                                                value_500 = _Cell("handleSetResult")
                                                                _stmt_stack[-1].append(value_500)
                                                                value_501 = _Cell(2.0)
                                                                _stmt_stack[-1].append(value_501)
                                                                value_502 = _Cell("function handleSetResult(result, final) {\n    if (result.issues.length) {\n        final.issues.push(...result.issues);\n    }\n    final.value.add(result.value);\n}")
                                                                _stmt_stack[-1].append(value_502)
                                                                value_503 = _Cell(True)
                                                                _stmt_stack[-1].append(value_503)
                                                                value_504 = _Cell(True)
                                                                _stmt_stack[-1].append(value_504)
                                                                def value_505():
                                                                    def invoke(argument0, argument1, argument2, argument3):
                                                                        return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_28e20be3dd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                    def clone():
                                                                        return value_505()
                                                                    return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_28e20be3dd, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_28e20be3dd), (state, ))
                                                                value_506 = _roots.keep(value_505())
                                                                value_507 = _Cell(value_506)
                                                                _stmt_stack[-1].append(value_507)
                                                                value_508 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_499, value_500, value_501, value_502, value_503, value_504, value_507)
                                                                _stmt_stack[-1].append(value_508)
                                                                value_509 = _Cell(value_508)
                                                                _stmt_stack[-1].append(value_509)
                                                                value_510 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_510)
                                                                value_511 = _Cell(value_510)
                                                                _stmt_stack[-1].append(value_511)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_512 = local_t2p_l5551_cd7f8793fd_264
                                                                        value_513 = _Cell(value_512)
                                                                        _stmt_stack[-1].append(value_513)
                                                                        value_514 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_513)
                                                                        _stmt_stack[-1].append(value_514)
                                                                        value_515 = _Cell(value_514)
                                                                        _stmt_stack[-1].append(value_515)
                                                                        value_516 = local_t2p_l5526_be9e24571e_6.get()
                                                                        _stmt_stack[-1].append(value_516)
                                                                        value_517 = _Cell(value_516)
                                                                        _stmt_stack[-1].append(value_517)
                                                                        value_518 = _roots.keep(_Vector([value_515, value_517], 2))
                                                                        local_t2p_l5572_7d2dcecd6c_518 = _roots.bind(_Cell(value_518))
                                                                    value_520 = _roots.keep(local_t2p_l5572_7d2dcecd6c_518)
                                                                    value_521 = value_520
                                                                value_522 = _Cell(value_521)
                                                                _stmt_stack[-1].append(value_522)
                                                                value_523 = _Cell("handleSetResult")
                                                                _stmt_stack[-1].append(value_523)
                                                                value_524 = _Cell(True)
                                                                _stmt_stack[-1].append(value_524)
                                                                value_525 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_509, value_511, value_522, value_523, value_524)
                                                                _stmt_stack[-1].append(value_525)
                                            value_255()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_526():
                                                nonlocal local_t2p_l5549_ce662886f6_248
                                                _stmt_stack.append([])
                                                try:
                                                    value_527 = local_t2p_l5548_375202633a_243.get()
                                                    _stmt_stack[-1].append(value_527)
                                                    value_528 = _Cell(value_527)
                                                    _stmt_stack[-1].append(value_528)
                                                    value_529 = local_t2p_l5549_ce662886f6_248
                                                    value_530 = value_529 + 1.0
                                                    value_531 = _Cell(value_530)
                                                    _stmt_stack[-1].append(value_531)
                                                    value_532 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_528, value_531)
                                                    local_t2p_l5549_ce662886f6_248 = value_532
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_526()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_251:
                                if value_251.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l5573_9d048a32de_532 = _roots.bind(_Cell(value_251.value))
                                        with _roots.heap.statement_context:
                                            value_534 = None
                                            try:
                                                try:
                                                    def value_536():
                                                        nonlocal local_t2p_l5549_ce662886f6_248
                                                        with _roots.heap.statement_context:
                                                            value_537 = local_t2p_l5548_375202633a_243.get()
                                                            _stmt_stack[-1].append(value_537)
                                                            value_538 = _Cell(value_537)
                                                            _stmt_stack[-1].append(value_538)
                                                            value_539 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_538)
                                                    value_536()
                                                except _Thrown as value_535:
                                                    if value_535.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l5574_c45311055c_539 = _roots.bind(_Cell(value_535.value))
                                                    else:
                                                        raise
                                            except BaseException as value_535:
                                                value_534 = value_535
                                            if not isinstance(value_534, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_534):
                                                        pass
                                                except BaseException as value_535:
                                                    value_534 = value_535
                                            if value_534 is not None:
                                                raise value_534
                                        _stmt_stack.append([])
                                        try:
                                            value_541 = local_t2p_l5573_9d048a32de_532.get()
                                            _stmt_stack[-1].append(value_541)
                                            raise _Thrown("_exception_e18b50ad06c684", value_541, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_251:
                            value_250 = value_251
                        if not isinstance(value_250, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_250):
                                    _stmt_stack.append([])
                                    try:
                                        value_542 = local_t2p_l5548_375202633a_243.get()
                                        _stmt_stack[-1].append(value_542)
                                        value_543 = _Cell(value_542)
                                        _stmt_stack[-1].append(value_543)
                                        value_544 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_543)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_251:
                                value_250 = value_251
                        if value_250 is not None:
                            raise value_250
            _stmt_stack.append([])
            try:
                value_545 = local_t2p_l5529_6ff2d847e2_15.get()
                _stmt_stack[-1].append(value_545)
                value_546 = _Cell(value_545)
                _stmt_stack[-1].append(value_546)
                value_547 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_546)
                _stmt_stack[-1].append(value_547)
                value_548 = _Cell(value_547)
                _stmt_stack[-1].append(value_548)
                value_549 = _Cell("length")
                _stmt_stack[-1].append(value_549)
                value_550 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_548, value_549)
                _stmt_stack[-1].append(value_550)
                value_551 = _Cell(value_550)
                _stmt_stack[-1].append(value_551)
                value_552 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_551)
                if value_552:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_553 = _Cell("Promise")
                                        _stmt_stack[-1].append(value_553)
                                        value_554 = _Cell(True)
                                        _stmt_stack[-1].append(value_554)
                                        value_555 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_553, value_554)
                                        _stmt_stack[-1].append(value_555)
                                        local_t2p_l5575_1173bd7444_555 = value_555
                                        _roots.scopes[-1].append(local_t2p_l5575_1173bd7444_555)
                                    with _roots.heap.statement_context:
                                        value_557 = local_t2p_l5575_1173bd7444_555
                                        value_558 = _Cell(value_557)
                                        _stmt_stack[-1].append(value_558)
                                        value_559 = "all"
                                        value_560 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_559,))
                                        _stmt_stack[-1].append(value_560)
                                        value_561 = _Cell(value_560)
                                        _stmt_stack[-1].append(value_561)
                                        value_562 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_558, value_561)
                                        _stmt_stack[-1].append(value_562)
                                        local_t2p_l5576_be54368921_562 = value_562
                                        _roots.scopes[-1].append(local_t2p_l5576_be54368921_562)
                                    with _roots.heap.statement_context:
                                        value_564 = local_t2p_l5575_1173bd7444_555
                                        value_565 = _Cell(value_564)
                                        _stmt_stack[-1].append(value_565)
                                        value_566 = local_t2p_l5576_be54368921_562
                                        value_567 = _Cell(value_566)
                                        _stmt_stack[-1].append(value_567)
                                        value_568 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_565, value_567)
                                        _stmt_stack[-1].append(value_568)
                                        local_t2p_l5577_22c85c4af5_568 = value_568
                                        _roots.scopes[-1].append(local_t2p_l5577_22c85c4af5_568)
                                    value_570 = local_t2p_l5577_22c85c4af5_568
                                    value_571 = _Cell(value_570)
                                    _stmt_stack[-1].append(value_571)
                                    value_572 = local_t2p_l5575_1173bd7444_555
                                    value_573 = _Cell(value_572)
                                    _stmt_stack[-1].append(value_573)
                                    value_574 = local_t2p_l5576_be54368921_562
                                    value_575 = _Cell(value_574)
                                    _stmt_stack[-1].append(value_575)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_576 = local_t2p_l5529_6ff2d847e2_15.get()
                                            _stmt_stack[-1].append(value_576)
                                            value_577 = _Cell(value_576)
                                            _stmt_stack[-1].append(value_577)
                                            value_578 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_577)
                                            _stmt_stack[-1].append(value_578)
                                            value_579 = _Cell(value_578)
                                            _stmt_stack[-1].append(value_579)
                                            value_580 = _roots.keep(_Vector([value_579], 1))
                                            local_t2p_l5578_1de0706337_580 = _roots.bind(_Cell(value_580))
                                        value_582 = _roots.keep(local_t2p_l5578_1de0706337_580)
                                        value_583 = value_582
                                    value_584 = _Cell(value_583)
                                    _stmt_stack[-1].append(value_584)
                                    value_585 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_571, value_573, value_575, value_584)
                                    _stmt_stack[-1].append(value_585)
                                    value_586 = value_585
                                local_t2p_l5579_6d9e4dad30_586 = value_586
                                _roots.scopes[-1].append(local_t2p_l5579_6d9e4dad30_586)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_588 = local_t2p_l5579_6d9e4dad30_586
                                value_589 = _Cell(value_588)
                                _stmt_stack[-1].append(value_589)
                                value_590 = "then"
                                value_591 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_590,))
                                _stmt_stack[-1].append(value_591)
                                value_592 = _Cell(value_591)
                                _stmt_stack[-1].append(value_592)
                                value_593 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_589, value_592)
                                _stmt_stack[-1].append(value_593)
                                local_t2p_l5580_8a3aef8676_593 = value_593
                                _roots.scopes[-1].append(local_t2p_l5580_8a3aef8676_593)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_595 = local_t2p_l5579_6d9e4dad30_586
                                value_596 = _Cell(value_595)
                                _stmt_stack[-1].append(value_596)
                                value_597 = local_t2p_l5580_8a3aef8676_593
                                value_598 = _Cell(value_597)
                                _stmt_stack[-1].append(value_598)
                                value_599 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_596, value_598)
                                _stmt_stack[-1].append(value_599)
                                local_t2p_l5581_08868f9420_599 = value_599
                                _roots.scopes[-1].append(local_t2p_l5581_08868f9420_599)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_601 = local_t2p_l5581_08868f9420_599
                            value_602 = _Cell(value_601)
                            _stmt_stack[-1].append(value_602)
                            value_603 = local_t2p_l5579_6d9e4dad30_586
                            value_604 = _Cell(value_603)
                            _stmt_stack[-1].append(value_604)
                            value_605 = local_t2p_l5580_8a3aef8676_593
                            value_606 = _Cell(value_605)
                            _stmt_stack[-1].append(value_606)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_607 = _Cell("")
                                    _stmt_stack[-1].append(value_607)
                                    value_608 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_608)
                                    value_609 = _Cell("() => payload")
                                    _stmt_stack[-1].append(value_609)
                                    value_610 = _Cell(False)
                                    _stmt_stack[-1].append(value_610)
                                    value_611 = _Cell(True)
                                    _stmt_stack[-1].append(value_611)
                                    value_612 = local_t2p_l5526_be9e24571e_6.get()
                                    _stmt_stack[-1].append(value_612)
                                    value_613 = _Cell(value_612)
                                    _stmt_stack[-1].append(value_613)
                                    def value_614(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_0471cd0970(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_615 = capture0.get()
                                            value_616 = _storage._copy_e18b50ad06c684(value_615, True)
                                            value_617 = _Cell(value_616)
                                            return value_614(value_617)
                                        return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_0471cd0970, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_0471cd0970), (state, capture0,))
                                    value_618 = _roots.keep(value_614(value_613))
                                    value_619 = _Cell(value_618)
                                    _stmt_stack[-1].append(value_619)
                                    value_620 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_607, value_608, value_609, value_610, value_611, value_619)
                                    _stmt_stack[-1].append(value_620)
                                    value_621 = _Cell(value_620)
                                    _stmt_stack[-1].append(value_621)
                                    value_622 = _roots.keep(_Vector([value_621], 1))
                                    local_t2p_l5582_5433091449_622 = _roots.bind(_Cell(value_622))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_624 = _roots.keep(local_t2p_l5582_5433091449_622)
                                value_625 = value_624
                            value_626 = _Cell(value_625)
                            _stmt_stack[-1].append(value_626)
                            value_627 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_602, value_604, value_606, value_626)
                            _stmt_stack[-1].append(value_627)
                            value_628 = value_627
                        raise _Return(value_628)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_629 = local_t2p_l5526_be9e24571e_6.get()
                _stmt_stack[-1].append(value_629)
                raise _Return(value_629)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_630 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_630)
                raise _Return(value_630)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_96349c13d4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_96349c13d4(state, local_t2p_l5583_e07251b5fb_0, local_t2p_l5584_590e4df55c_1, local_t2p_l5585_86bbef0c02_2, local_t2p_l5586_5a28d64c24_3, local_t2p_l5587_726735d84a_4, local_t2p_l5588_d83a9f563a_5, local_t2p_l5589_e567e06787_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_96349c13d4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_96349c13d4, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_96349c13d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_96349c13d4 = True
    with state._heap.frame(state, (local_t2p_l5583_e07251b5fb_0, local_t2p_l5584_590e4df55c_1, local_t2p_l5585_86bbef0c02_2, local_t2p_l5586_5a28d64c24_3, local_t2p_l5587_726735d84a_4, local_t2p_l5588_d83a9f563a_5, local_t2p_l5589_e567e06787_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l5583_e07251b5fb_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5584_590e4df55c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5585_86bbef0c02_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5589_e567e06787_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5586_5a28d64c24_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l5587_726735d84a_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l5589_e567e06787_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l5589_e567e06787_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = fn____npm_cache_packages_e149b34141797f1bdf_bc9332d610(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24, value_29)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1bcae9abca = False
def fn____npm_cache_packages_e149b34141797f1bdf_1bcae9abca(state, local_t2p_l5613_db2f3245c6_0, local_t2p_l5614_1ccedaedf0_1, local_t2p_l5615_d9112e4db7_2, local_t2p_l5616_4f9132c25b_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1bcae9abca"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1bcae9abca, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1bcae9abca:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1bcae9abca = True
    with state._heap.frame(state, (local_t2p_l5613_db2f3245c6_0, local_t2p_l5614_1ccedaedf0_1, local_t2p_l5615_d9112e4db7_2, local_t2p_l5616_4f9132c25b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("propertyKeyTypes")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l5617_d3193b93c2_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l5617_d3193b93c2_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l5617_d3193b93c2_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "has"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l5618_0131a2b505_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l5618_0131a2b505_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l5617_d3193b93c2_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l5618_0131a2b505_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l5619_50cc625eb5_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l5619_50cc625eb5_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l5619_50cc625eb5_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l5617_d3193b93c2_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l5618_0131a2b505_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l5616_4f9132c25b_3.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_32)
                            value_34 = value_33
                            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _roots.keep(_Vector([value_36], 1))
                            local_t2p_l5620_24c232bedb_37 = _roots.bind(_Cell(value_37))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = _roots.keep(local_t2p_l5620_24c232bedb_37)
                        value_40 = value_39
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a815bbe56f = False
def fn____npm_cache_packages_e149b34141797f1bdf_a815bbe56f(state, local_t2p_l5921_13e3f0a304_0, local_t2p_l5922_2d5997253b_1, local_t2p_l5923_cbca1359a0_2, local_t2p_l5924_c599b6762f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a815bbe56f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a815bbe56f, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a815bbe56f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a815bbe56f = True
    with state._heap.frame(state, (local_t2p_l5921_13e3f0a304_0, local_t2p_l5922_2d5997253b_1, local_t2p_l5923_cbca1359a0_2, local_t2p_l5924_c599b6762f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("values")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l5925_b287a1278d_7 = value_7
                _roots.scopes[-1].append(local_t2p_l5925_b287a1278d_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l5925_b287a1278d_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5924_c599b6762f_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("def")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("innerType")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("_zod")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("values")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l5925_b287a1278d_7
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_29)
                if value_30:
                    value_32 = _Cell("Set")
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(True)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_32, value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_36 = _Vector([], 0)
                                    local_t2p_l5926_760e19495c_36 = _roots.bind(_Cell(value_36))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_38 = _roots.keep(local_t2p_l5926_760e19495c_36)
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l5925_b287a1278d_7
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_39, value_43)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_45 = local_t2p_l5926_760e19495c_36.get()
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = _Cell("undefined")
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(True)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_46, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = value_45.capacity
                                    try:
                                        value_45.cells.append(_Cell(value_48))
                                        value_50 = len(value_45.cells)
                                        value_45.capacity = value_49 if value_50 <= value_49 else max(value_50, max(1, value_49 * 2))
                                        if value_45.capacity != value_49:
                                            value_45.owner = object()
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
                                value_51 = _roots.keep(local_t2p_l5926_760e19495c_36)
                                value_52 = value_51
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _roots.keep(_Vector([value_55], 1))
                            local_t2p_l5927_4c57a17ab5_56 = _roots.bind(_Cell(value_56))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_58 = _roots.keep(local_t2p_l5927_4c57a17ab5_56)
                        value_59 = value_58
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_35, value_60)
                    _stmt_stack[-1].append(value_61)
                    value_31 = value_61
                else:
                    value_62 = _Cell("undefined")
                    _stmt_stack[-1].append(value_62)
                    value_63 = _Cell(True)
                    _stmt_stack[-1].append(value_63)
                    value_64 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_62, value_63)
                    _stmt_stack[-1].append(value_64)
                    value_31 = value_64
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
            try:
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_65)
                return value_65
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1da347a946 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1da347a946(state, local_t2p_l6045_a1665afebd_0, local_t2p_l6046_04b42af016_1, local_t2p_l6047_6058ace34a_2, local_t2p_l6048_163a5f30d1_3, local_t2p_l6049_38bd0eb97f_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1da347a946"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1da347a946, unit_4232b63ffcb1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1da347a946:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1da347a946 = True
    with state._heap.frame(state, (local_t2p_l6045_a1665afebd_0, local_t2p_l6046_04b42af016_1, local_t2p_l6047_6058ace34a_2, local_t2p_l6048_163a5f30d1_3, local_t2p_l6049_38bd0eb97f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6045_a1665afebd_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6049_38bd0eb97f_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6046_04b42af016_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6047_6058ace34a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l6049_38bd0eb97f_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l6049_38bd0eb97f_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_6a484e8c9f(state, value_7, value_9, value_11, value_13, value_18, value_23)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dec9d32da6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dec9d32da6(state, local_t2p_l6074_3277fde90f_0, local_t2p_l6075_e6ee012cd4_1, local_t2p_l6076_267c96ed25_2, local_t2p_l6077_c351debd6b_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dec9d32da6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dec9d32da6, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dec9d32da6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dec9d32da6 = True
    with state._heap.frame(state, (local_t2p_l6074_3277fde90f_0, local_t2p_l6075_e6ee012cd4_1, local_t2p_l6076_267c96ed25_2, local_t2p_l6077_c351debd6b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6077_c351debd6b_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("def")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("innerType")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("_zod")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("optin")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_019cb14267 = False
def fn____npm_cache_packages_e149b34141797f1bdf_019cb14267(state, local_t2p_l6124_7c778c7912_0, local_t2p_l6125_c444ae2804_1, local_t2p_l6126_122affdbfb_2, local_t2p_l6127_7d1632a100_3, local_t2p_l6128_af49d7efe5_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_019cb14267"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_019cb14267, unit_c5fed1039dd5, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_019cb14267:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_019cb14267 = True
    with state._heap.frame(state, (local_t2p_l6124_7c778c7912_0, local_t2p_l6125_c444ae2804_1, local_t2p_l6126_122affdbfb_2, local_t2p_l6127_7d1632a100_3, local_t2p_l6128_af49d7efe5_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6124_7c778c7912_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6128_af49d7efe5_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6125_c444ae2804_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6126_122affdbfb_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l6128_af49d7efe5_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l6128_af49d7efe5_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_645a649f30(state, value_7, value_9, value_11, value_13, value_18, value_23)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7a059f8237 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7a059f8237(state, local_t2p_l6315_b21c4b366b_0, local_t2p_l6316_5761df2bf8_1, local_t2p_l6317_02b9ea91f2_2, local_t2p_l6318_7285ab0bea_3, local_t2p_l6319_9160024483_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7a059f8237"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a059f8237, unit_232313f05355, unit_31bab27ef392, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a059f8237:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a059f8237 = True
    with state._heap.frame(state, (local_t2p_l6315_b21c4b366b_0, local_t2p_l6316_5761df2bf8_1, local_t2p_l6317_02b9ea91f2_2, local_t2p_l6318_7285ab0bea_3, local_t2p_l6319_9160024483_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:89410")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("handleNonOptionalResult")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(2.0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("function handleNonOptionalResult(payload, inst) {\n    if (!payload.issues.length && payload.value === undefined) {\n        payload.issues.push({\n            code: \"invalid_type\",\n            expected: \"nonoptional\",\n            input: payload.value,\n            inst,\n        });\n    }\n    return payload;\n}")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_27ef8d809b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_12()
                    return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_27ef8d809b, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_27ef8d809b), (state, ))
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
                        value_19 = local_t2p_l6319_9160024483_4.get()
                        value_20 = _Cell(value_19)
                        value_21 = local_t2p_l6315_b21c4b366b_0.get()
                        value_22 = _Cell(value_21)
                        value_23 = _Vector([value_20, value_22], 2)
                        local_t2p_l6320_ef0e1b5193_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l6320_ef0e1b5193_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("handleNonOptionalResult")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8a53c2058f = False
def fn____npm_cache_packages_e149b34141797f1bdf_8a53c2058f(state, local_t2p_l6349_bafd3b11ac_0, local_t2p_l6350_081eef937c_1, local_t2p_l6351_9c4d87e5f5_2, local_t2p_l6352_f1cb6c3c98_3, local_t2p_l6353_2c7a30c4df_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8a53c2058f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a53c2058f, unit_27fa1200fdb8, unit_31bab27ef392, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a53c2058f:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a53c2058f = True
    with state._heap.frame(state, (local_t2p_l6349_bafd3b11ac_0, local_t2p_l6350_081eef937c_1, local_t2p_l6351_9c4d87e5f5_2, local_t2p_l6352_f1cb6c3c98_3, local_t2p_l6353_2c7a30c4df_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l6354_5303005c85_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l6354_5303005c85_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l6354_5303005c85_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "init"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l6355_2ddcd50305_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l6355_2ddcd50305_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l6354_5303005c85_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l6355_2ddcd50305_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l6356_7dbf6131b7_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l6356_7dbf6131b7_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l6356_7dbf6131b7_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l6354_5303005c85_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l6355_2ddcd50305_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l6352_f1cb6c3c98_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l6353_2c7a30c4df_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l6357_9fed5f5097_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l6357_9fed5f5097_34)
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_41 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l6358_aa16159158_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l6358_aa16159158_43)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l6358_aa16159158_43
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = "defineLazyInternal"
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_46, value_49)
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l6359_4199fbbcae_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l6359_4199fbbcae_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l6358_aa16159158_43
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l6359_4199fbbcae_50
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_53, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l6360_4da2700e68_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l6360_4da2700e68_56)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_58 = local_t2p_l6360_4da2700e68_56
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = local_t2p_l6358_aa16159158_43
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = local_t2p_l6359_4199fbbcae_50
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l6352_f1cb6c3c98_3.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = "values"
                            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell("")
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(1.0)
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell("(zod) => {\n        const v = zod.def.innerType._zod.values;\n        return v ? new Set([...v].filter((x) => x !== undefined)) : undefined;\n    }")
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(False)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(True)
                            _stmt_stack[-1].append(value_73)
                            def value_74():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_8fd5d5ee1d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_74()
                                return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_8fd5d5ee1d, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_8fd5d5ee1d), (state, ))
                            value_75 = _roots.keep(value_74())
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_69, value_70, value_71, value_72, value_73, value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _roots.keep(_Vector([value_65, value_68, value_78], 3))
                            local_t2p_l6361_b4ef647868_79 = _roots.bind(_Cell(value_79))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_81 = _roots.keep(local_t2p_l6361_b4ef647868_79)
                        value_82 = value_81
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_59, value_61, value_63, value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = value_84
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_86 = local_t2p_l6352_f1cb6c3c98_3.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell("_zod")
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_87, value_88)
                        _stmt_stack[-1].append(value_89)
                        local_t2p_l6362_b382f491e1_89 = value_89
                        _roots.scopes[-1].append(local_t2p_l6362_b382f491e1_89)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_91 = "parse"
                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
                        local_t2p_l6363_e0bed81098_92 = value_92
                        _roots.scopes[-1].append(local_t2p_l6363_e0bed81098_92)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_94 = _Cell("")
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(2.0)
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell("(payload, ctx) => {\n        const result = def.innerType._zod.run(payload, ctx);\n        if (result instanceof Promise) {\n            return result.then((result) => handleNonOptionalResult(result, inst));\n        }\n        return handleNonOptionalResult(result, inst);\n    }")
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell(False)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(True)
                            _stmt_stack[-1].append(value_98)
                            value_99 = local_t2p_l6352_f1cb6c3c98_3.get()
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = local_t2p_l6353_2c7a30c4df_4.get()
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            def value_103(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_8ad96fd7bd(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_104 = capture0.get()
                                    value_105 = _storage._copy_e18b50ad06c684(value_104, True)
                                    value_106 = _Cell(value_105)
                                    value_107 = capture1.get()
                                    value_108 = _storage._copy_e18b50ad06c684(value_107, True)
                                    value_109 = _Cell(value_108)
                                    return value_103(value_106, value_109)
                                return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_8ad96fd7bd, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_8ad96fd7bd), (state, capture0, capture1,))
                            value_110 = _roots.keep(value_103(value_100, value_102))
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_94, value_95, value_96, value_97, value_98, value_111)
                            _stmt_stack[-1].append(value_112)
                            local_t2p_l6364_ae9e73af29_112 = value_112
                            _roots.scopes[-1].append(local_t2p_l6364_ae9e73af29_112)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_114 = local_t2p_l6362_b382f491e1_89
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = local_t2p_l6363_e0bed81098_92
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = local_t2p_l6364_ae9e73af29_112
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(True)
                            _stmt_stack[-1].append(value_120)
                            value_121 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_115, value_117, value_119, value_120)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_122 = local_t2p_l6364_ae9e73af29_112
                        value_123 = value_122
                    value_124 = _roots.keep(value_123)
            except (_Return, _Thrown) as _stmt_error:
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
                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_125)
                return value_125
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fbe9f2b3a3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fbe9f2b3a3(state, local_t2p_l6382_e73bf715d7_0, local_t2p_l6383_64dbe27c07_1, local_t2p_l6384_f9aa425b9c_2, local_t2p_l6385_9dc8e923cb_3, local_t2p_l6386_4e0819fcce_4, local_t2p_l6387_39072b4057_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fbe9f2b3a3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fbe9f2b3a3, unit_05c5b9600a1d, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_6b0841f9b1e1, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fbe9f2b3a3:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fbe9f2b3a3 = True
    with state._heap.frame(state, (local_t2p_l6382_e73bf715d7_0, local_t2p_l6383_64dbe27c07_1, local_t2p_l6384_f9aa425b9c_2, local_t2p_l6385_9dc8e923cb_3, local_t2p_l6386_4e0819fcce_4, local_t2p_l6387_39072b4057_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("result")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l6388_7687dd0294_9 = value_9
                _roots.scopes[-1].append(local_t2p_l6388_7687dd0294_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l6387_39072b4057_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("direction")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = "backward"
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_15, value_18)
                value_20 = value_19
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        value_24 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("$ZodEncodeError")
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = "ZodSuccess"
                                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                                value_33 = _Cell(value_32)
                                value_34 = _Vector([value_33], 1)
                                local_t2p_l6389_0f9ab817a6_34 = _roots.bind(_Cell(value_34))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_36 = _roots.keep(local_t2p_l6389_0f9ab817a6_34)
                            value_37 = value_36
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_30, value_38)
                        _stmt_stack[-1].append(value_39)
                        raise _Thrown("_exception_e18b50ad06c684", value_39, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_40 = local_t2p_l6388_7687dd0294_9
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l6382_e73bf715d7_0.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("innerType")
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_43, value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell("_zod")
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_46, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l6390_cd84d5608f_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l6390_cd84d5608f_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l6390_cd84d5608f_48
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = "run"
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_51, value_54)
                        _stmt_stack[-1].append(value_55)
                        local_t2p_l6391_f244f55d69_55 = value_55
                        _roots.scopes[-1].append(local_t2p_l6391_f244f55d69_55)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l6390_cd84d5608f_48
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l6391_f244f55d69_55
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_58, value_60)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l6392_72c5361a04_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l6392_72c5361a04_61)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = local_t2p_l6392_72c5361a04_61
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l6390_cd84d5608f_48
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = local_t2p_l6391_f244f55d69_55
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    with _roots.heap.scope_context:
                        try:
                            value_69 = local_t2p_l6386_4e0819fcce_4.get()
                            value_70 = _Cell(value_69)
                            value_71 = local_t2p_l6387_39072b4057_5.get()
                            value_72 = _Cell(value_71)
                            value_73 = _Vector([value_70, value_72], 2)
                            local_t2p_l6393_1965959120_73 = _roots.bind(_Cell(value_73))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_75 = _roots.keep(local_t2p_l6393_1965959120_73)
                        value_76 = value_75
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_64, value_66, value_68, value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = value_78
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_80)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_82 = local_t2p_l6388_7687dd0294_9
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell("Promise")
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(True)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_86, value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_85, value_89)
                value_91 = value_90
                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_91,))
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_93)
                if value_94:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_95 = local_t2p_l6388_7687dd0294_9
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96)
                                _stmt_stack[-1].append(value_97)
                                local_t2p_l6394_fd92d99cf7_97 = value_97
                                _roots.scopes[-1].append(local_t2p_l6394_fd92d99cf7_97)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_99 = local_t2p_l6394_fd92d99cf7_97
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = "then"
                                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_100, value_103)
                                _stmt_stack[-1].append(value_104)
                                local_t2p_l6395_c0f7ede430_104 = value_104
                                _roots.scopes[-1].append(local_t2p_l6395_c0f7ede430_104)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_106 = local_t2p_l6394_fd92d99cf7_97
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = local_t2p_l6395_c0f7ede430_104
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_107, value_109)
                                _stmt_stack[-1].append(value_110)
                                local_t2p_l6396_55efd35139_110 = value_110
                                _roots.scopes[-1].append(local_t2p_l6396_55efd35139_110)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_112 = local_t2p_l6396_55efd35139_110
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l6394_fd92d99cf7_97
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = local_t2p_l6395_c0f7ede430_104
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_118 = _Cell("")
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell("(result) => {\n                payload.value = result.issues.length === 0;\n                return payload;\n            }")
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell(False)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell(True)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = local_t2p_l6386_4e0819fcce_4.get()
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    def value_125(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_cf5f93fa23(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_126 = capture0.get()
                                            value_127 = _storage._copy_e18b50ad06c684(value_126, True)
                                            value_128 = _Cell(value_127)
                                            return value_125(value_128)
                                        return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_cf5f93fa23, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_cf5f93fa23), (state, capture0,))
                                    value_129 = _roots.keep(value_125(value_124))
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_118, value_119, value_120, value_121, value_122, value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell(value_131)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = _roots.keep(_Vector([value_132], 1))
                                    local_t2p_l6397_34ee737548_133 = _roots.bind(_Cell(value_133))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_135 = _roots.keep(local_t2p_l6397_34ee737548_133)
                                value_136 = value_135
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_113, value_115, value_117, value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = value_138
                        raise _Return(value_139)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_140 = local_t2p_l6386_4e0819fcce_4.get()
                        local_t2p_l6398_639febf0e8_140 = value_140
                        _roots.scopes[-1].append(local_t2p_l6398_639febf0e8_140)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_142 = "value"
                        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
                        local_t2p_l6399_630e9ec092_143 = value_143
                        _roots.scopes[-1].append(local_t2p_l6399_630e9ec092_143)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_145 = local_t2p_l6388_7687dd0294_9
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell("issues")
                            _stmt_stack[-1].append(value_149)
                            value_150 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_148, value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = _Cell(value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = _Cell("length")
                            _stmt_stack[-1].append(value_152)
                            value_153 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_151, value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = _Cell(value_153)
                            _stmt_stack[-1].append(value_154)
                            value_155 = 0.0
                            value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_155,))
                            _stmt_stack[-1].append(value_156)
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_154, value_157)
                            value_159 = value_158
                            value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_159,))
                            _stmt_stack[-1].append(value_160)
                            local_t2p_l6400_3aea37731f_160 = value_160
                            _roots.scopes[-1].append(local_t2p_l6400_3aea37731f_160)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_162 = local_t2p_l6398_639febf0e8_140
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = local_t2p_l6399_630e9ec092_143
                            value_165 = _Cell(value_164)
                            _stmt_stack[-1].append(value_165)
                            value_166 = local_t2p_l6400_3aea37731f_160
                            value_167 = _Cell(value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = _Cell(True)
                            _stmt_stack[-1].append(value_168)
                            value_169 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_163, value_165, value_167, value_168)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_170 = local_t2p_l6400_3aea37731f_160
                        value_171 = value_170
                    value_172 = _roots.keep(value_171)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_173 = local_t2p_l6386_4e0819fcce_4.get()
                _stmt_stack[-1].append(value_173)
                raise _Return(value_173)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_174)
                raise _Return(value_174)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_398eeb7ebc = False
def fn____npm_cache_packages_e149b34141797f1bdf_398eeb7ebc(state, local_t2p_l6422_591f54e745_0, local_t2p_l6423_8e6c104431_1, local_t2p_l6424_fe1d9a9dbc_2, local_t2p_l6425_61ff743527_3, local_t2p_l6426_276ffa1285_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_398eeb7ebc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_398eeb7ebc, unit_05c5b9600a1d, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_398eeb7ebc:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_398eeb7ebc = True
    with state._heap.frame(state, (local_t2p_l6422_591f54e745_0, local_t2p_l6423_8e6c104431_1, local_t2p_l6424_fe1d9a9dbc_2, local_t2p_l6425_61ff743527_3, local_t2p_l6426_276ffa1285_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l6427_158e6c43c0_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l6427_158e6c43c0_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l6427_158e6c43c0_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "finalizeIssue"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l6428_994cb05f52_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l6428_994cb05f52_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l6427_158e6c43c0_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l6428_994cb05f52_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l6429_ba7fe5f4d1_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l6429_ba7fe5f4d1_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l6429_ba7fe5f4d1_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l6427_158e6c43c0_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l6428_994cb05f52_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l6426_276ffa1285_4.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l6422_591f54e745_0.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_33 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_34)
                                    _stmt_stack[-1].append(value_35)
                                    local_t2p_l6430_94138ad800_35 = value_35
                                    _roots.scopes[-1].append(local_t2p_l6430_94138ad800_35)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_37 = local_t2p_l6430_94138ad800_35
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = "config"
                                    value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_38, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l6431_ca77037542_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l6431_ca77037542_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l6430_94138ad800_35
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = local_t2p_l6431_ca77037542_42
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_45, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    local_t2p_l6432_94ae4c9159_48 = value_48
                                    _roots.scopes[-1].append(local_t2p_l6432_94ae4c9159_48)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_50 = local_t2p_l6432_94ae4c9159_48
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = local_t2p_l6430_94138ad800_35
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = local_t2p_l6431_ca77037542_42
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                with _roots.heap.scope_context:
                                    try:
                                        value_56 = _Vector([], 0)
                                        local_t2p_l6433_cfc64e50fb_56 = _roots.bind(_Cell(value_56))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_58 = _roots.keep(local_t2p_l6433_cfc64e50fb_56)
                                    value_59 = value_58
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_51, value_53, value_55, value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = value_61
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _roots.keep(_Vector([value_30, value_32, value_63], 3))
                            local_t2p_l6434_f511ac9efd_64 = _roots.bind(_Cell(value_64))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_66 = _roots.keep(local_t2p_l6434_f511ac9efd_64)
                        value_67 = value_66
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = value_69
                _roots.operands[0].append(value_70)
                return value_70
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_defbbc625f = False
def fn____npm_cache_packages_e149b34141797f1bdf_defbbc625f(state, local_t2p_l6452_1b66c9662e_0, local_t2p_l6453_c955e79c3e_1, local_t2p_l6454_56f9bd8438_2, local_t2p_l6455_93e9340ccf_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_defbbc625f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_defbbc625f, unit_c5fed1039dd5, unit_ed7ded5195a6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_defbbc625f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_defbbc625f = True
    with state._heap.frame(state, (local_t2p_l6452_1b66c9662e_0, local_t2p_l6453_c955e79c3e_1, local_t2p_l6454_56f9bd8438_2, local_t2p_l6455_93e9340ccf_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6455_93e9340ccf_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6452_1b66c9662e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6453_c955e79c3e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6455_93e9340ccf_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_e1bc6df090(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1d1954d2d8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1d1954d2d8(state, local_t2p_l6460_1f930e32f1_0, local_t2p_l6461_ba332a538a_1, local_t2p_l6462_783b6c91a8_2, local_t2p_l6463_8aa95d2f1b_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1d1954d2d8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d1954d2d8, unit_4232b63ffcb1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d1954d2d8:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1d1954d2d8 = True
    with state._heap.frame(state, (local_t2p_l6460_1f930e32f1_0, local_t2p_l6461_ba332a538a_1, local_t2p_l6462_783b6c91a8_2, local_t2p_l6463_8aa95d2f1b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6463_8aa95d2f1b_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6460_1f930e32f1_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6461_ba332a538a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6463_8aa95d2f1b_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_d4c59476d5(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_808c2c6700 = False
def fn____npm_cache_packages_e149b34141797f1bdf_808c2c6700(state, local_t2p_l6631_25d184094d_0, local_t2p_l6632_eb0fd42407_1, local_t2p_l6633_5dc962b70f_2, local_t2p_l6634_edf577b3a3_3, local_t2p_l6635_109bdacd54_4, local_t2p_l6636_1ddbc12240_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_808c2c6700"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_808c2c6700, unit_267b7e6535c3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_808c2c6700:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_808c2c6700 = True
    with state._heap.frame(state, (local_t2p_l6631_25d184094d_0, local_t2p_l6632_eb0fd42407_1, local_t2p_l6633_5dc962b70f_2, local_t2p_l6634_edf577b3a3_3, local_t2p_l6635_109bdacd54_4, local_t2p_l6636_1ddbc12240_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l6631_25d184094d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6632_eb0fd42407_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6636_1ddbc12240_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l6633_5dc962b70f_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l6634_edf577b3a3_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l6636_1ddbc12240_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_6a3642654a(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8c9b38ea86 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8c9b38ea86(state, local_t2p_l6637_b4f278170d_0, local_t2p_l6638_7d213eda16_1, local_t2p_l6639_336b099077_2, local_t2p_l6640_b8a4db76c5_3, local_t2p_l6641_6c9dbc84c6_4, local_t2p_l6642_31f0c89b7e_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8c9b38ea86"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c9b38ea86, unit_232313f05355, unit_31bab27ef392, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f22fe843b75e, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c9b38ea86:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c9b38ea86 = True
    with state._heap.frame(state, (local_t2p_l6637_b4f278170d_0, local_t2p_l6638_7d213eda16_1, local_t2p_l6639_336b099077_2, local_t2p_l6640_b8a4db76c5_3, local_t2p_l6641_6c9dbc84c6_4, local_t2p_l6642_31f0c89b7e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("left")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l6643_51806e7c14_9 = value_9
                _roots.scopes[-1].append(local_t2p_l6643_51806e7c14_9)
            except (_Return, _Thrown) as _stmt_error:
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
                value_11 = local_t2p_l6642_31f0c89b7e_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("direction")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = "backward"
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_15, value_18)
                value_20 = value_19
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_24 = _Cell("right")
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(False)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                            _stmt_stack[-1].append(value_26)
                            local_t2p_l6644_8922bd0a90_26 = value_26
                            _roots.scopes[-1].append(local_t2p_l6644_8922bd0a90_26)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l6644_8922bd0a90_26
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l6637_b4f278170d_0.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell("out")
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell("_zod")
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    local_t2p_l6645_7b0f1d6f7b_36 = value_36
                                    _roots.scopes[-1].append(local_t2p_l6645_7b0f1d6f7b_36)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_38 = local_t2p_l6645_7b0f1d6f7b_36
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = "run"
                                    value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_39, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    local_t2p_l6646_355ed939ee_43 = value_43
                                    _roots.scopes[-1].append(local_t2p_l6646_355ed939ee_43)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_45 = local_t2p_l6645_7b0f1d6f7b_36
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = local_t2p_l6646_355ed939ee_43
                                    value_48 = _Cell(value_47)
                                    _stmt_stack[-1].append(value_48)
                                    value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_46, value_48)
                                    _stmt_stack[-1].append(value_49)
                                    local_t2p_l6647_a0a1e320df_49 = value_49
                                    _roots.scopes[-1].append(local_t2p_l6647_a0a1e320df_49)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_51 = local_t2p_l6647_a0a1e320df_49
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = local_t2p_l6645_7b0f1d6f7b_36
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = local_t2p_l6646_355ed939ee_43
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                with _roots.heap.scope_context:
                                    try:
                                        value_57 = local_t2p_l6641_6c9dbc84c6_4.get()
                                        value_58 = _Cell(value_57)
                                        value_59 = local_t2p_l6642_31f0c89b7e_5.get()
                                        value_60 = _Cell(value_59)
                                        value_61 = _Vector([value_58, value_60], 2)
                                        local_t2p_l6648_fafbde6f70_61 = _roots.bind(_Cell(value_61))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_63 = _roots.keep(local_t2p_l6648_fafbde6f70_61)
                                    value_64 = value_63
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_52, value_54, value_56, value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = value_66
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_68)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_70 = local_t2p_l6644_8922bd0a90_26
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell("Promise")
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(True)
                            _stmt_stack[-1].append(value_75)
                            value_76 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_74, value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_73, value_77)
                            value_79 = value_78
                            value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_79,))
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_81)
                            if value_82:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_83 = local_t2p_l6644_8922bd0a90_26
                                            value_84 = _Cell(value_83)
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84)
                                            _stmt_stack[-1].append(value_85)
                                            local_t2p_l6649_73d6632e0d_85 = value_85
                                            _roots.scopes[-1].append(local_t2p_l6649_73d6632e0d_85)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_87 = local_t2p_l6649_73d6632e0d_85
                                            value_88 = _Cell(value_87)
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = "then"
                                            value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = _Cell(value_90)
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_88, value_91)
                                            _stmt_stack[-1].append(value_92)
                                            local_t2p_l6650_214ad90205_92 = value_92
                                            _roots.scopes[-1].append(local_t2p_l6650_214ad90205_92)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_94 = local_t2p_l6649_73d6632e0d_85
                                            value_95 = _Cell(value_94)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = local_t2p_l6650_214ad90205_92
                                            value_97 = _Cell(value_96)
                                            _stmt_stack[-1].append(value_97)
                                            value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_95, value_97)
                                            _stmt_stack[-1].append(value_98)
                                            local_t2p_l6651_04b37ae7a0_98 = value_98
                                            _roots.scopes[-1].append(local_t2p_l6651_04b37ae7a0_98)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_100 = local_t2p_l6651_04b37ae7a0_98
                                        value_101 = _Cell(value_100)
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = local_t2p_l6649_73d6632e0d_85
                                        value_103 = _Cell(value_102)
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = local_t2p_l6650_214ad90205_92
                                        value_105 = _Cell(value_104)
                                        _stmt_stack[-1].append(value_105)
                                        def value_106():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_107 = _Cell("")
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_108)
                                                    value_109 = _Cell("(right) => handlePipeResult(right, def.in, ctx)")
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = _Cell(False)
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = _Cell(True)
                                                    _stmt_stack[-1].append(value_111)
                                                    value_112 = local_t2p_l6637_b4f278170d_0.get()
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = _Cell(value_112)
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = local_t2p_l6642_31f0c89b7e_5.get()
                                                    _stmt_stack[-1].append(value_114)
                                                    value_115 = _Cell(value_114)
                                                    _stmt_stack[-1].append(value_115)
                                                    def value_116(capture0, capture1):
                                                        def invoke(argument2, argument3, argument4, argument5):
                                                            return unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_077b8ccc65(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                        def clone():
                                                            value_117 = capture0.get()
                                                            value_118 = _storage._copy_e18b50ad06c684(value_117, True)
                                                            value_119 = _Cell(value_118)
                                                            value_120 = capture1.get()
                                                            value_121 = _storage._copy_e18b50ad06c684(value_120, True)
                                                            value_122 = _Cell(value_121)
                                                            return value_116(value_119, value_122)
                                                        return _Function(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_077b8ccc65, invoke, clone, state._function_code(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_077b8ccc65), (state, capture0, capture1,))
                                                    value_123 = _roots.keep(value_116(value_113, value_115))
                                                    value_124 = _Cell(value_123)
                                                    _stmt_stack[-1].append(value_124)
                                                    value_125 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_107, value_108, value_109, value_110, value_111, value_124)
                                                    _stmt_stack[-1].append(value_125)
                                                    value_126 = _Cell(value_125)
                                                    _stmt_stack[-1].append(value_126)
                                                    value_127 = _roots.keep(_Vector([value_126], 1))
                                                    local_t2p_l6652_05922c53f5_127 = _roots.bind(_Cell(value_127))
                                                value_129 = _roots.keep(local_t2p_l6652_05922c53f5_127)
                                                value_130 = value_129
                                            return value_130
                                        value_131 = _roots.keep(value_106())
                                        value_132 = _Cell(value_131)
                                        _stmt_stack[-1].append(value_132)
                                        value_133 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_101, value_103, value_105, value_132)
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = value_133
                                    _roots.operands[0].append(value_134)
                                    return value_134
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            value_135 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:93727")
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell("handlePipeResult")
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell(3.0)
                            _stmt_stack[-1].append(value_137)
                            value_138 = _Cell("function handlePipeResult(left, next, ctx) {\n    // Any issue stops the pipe, so a failing refinement never feeds its transform. An unrecognized key is the exception: it describes the input's extra properties, not the value being piped, and an enclosing intersection may yet reconcile it.\n    if (left.issues.some((iss) => iss.code !== \"unrecognized_keys\")) {\n        // prevent further checks\n        left.aborted = true;\n        return left;\n    }\n    return next._zod.run({ value: left.value, issues: left.issues }, ctx);\n}")
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(True)
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell(True)
                            _stmt_stack[-1].append(value_140)
                            def value_141():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_5d8edd164e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_141()
                                return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_5d8edd164e, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_5d8edd164e), (state, ))
                            value_142 = _roots.keep(value_141())
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_135, value_136, value_137, value_138, value_139, value_140, value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_148 = local_t2p_l6644_8922bd0a90_26
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell(value_150)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = local_t2p_l6637_b4f278170d_0.get()
                                    _stmt_stack[-1].append(value_152)
                                    value_153 = _Cell(value_152)
                                    _stmt_stack[-1].append(value_153)
                                    value_154 = _Cell("in")
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_153, value_154)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = _Cell(value_155)
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = local_t2p_l6642_31f0c89b7e_5.get()
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = _Cell(value_157)
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = _roots.keep(_Vector([value_151, value_156, value_158], 3))
                                    local_t2p_l6653_4586a63925_159 = _roots.bind(_Cell(value_159))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_161 = _roots.keep(local_t2p_l6653_4586a63925_159)
                                value_162 = value_161
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell("handlePipeResult")
                            _stmt_stack[-1].append(value_164)
                            value_165 = _Cell(True)
                            _stmt_stack[-1].append(value_165)
                            value_166 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_145, value_147, value_163, value_164, value_165)
                            _stmt_stack[-1].append(value_166)
                            _roots.operands[0].append(value_166)
                            return value_166
                        except (_Return, _Thrown) as _stmt_error:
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
                value_167 = local_t2p_l6643_51806e7c14_9
                value_168 = _Cell(value_167)
                _stmt_stack[-1].append(value_168)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_169 = local_t2p_l6637_b4f278170d_0.get()
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell("in")
                        _stmt_stack[-1].append(value_171)
                        value_172 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_170, value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = _Cell("_zod")
                        _stmt_stack[-1].append(value_174)
                        value_175 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_173, value_174)
                        _stmt_stack[-1].append(value_175)
                        local_t2p_l6654_d5b783adde_175 = value_175
                        _roots.scopes[-1].append(local_t2p_l6654_d5b783adde_175)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_177 = local_t2p_l6654_d5b783adde_175
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = "run"
                        value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_179,))
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_178, value_181)
                        _stmt_stack[-1].append(value_182)
                        local_t2p_l6655_39185951e8_182 = value_182
                        _roots.scopes[-1].append(local_t2p_l6655_39185951e8_182)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_184 = local_t2p_l6654_d5b783adde_175
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = local_t2p_l6655_39185951e8_182
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_185, value_187)
                        _stmt_stack[-1].append(value_188)
                        local_t2p_l6656_1697523cec_188 = value_188
                        _roots.scopes[-1].append(local_t2p_l6656_1697523cec_188)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_190 = local_t2p_l6656_1697523cec_188
                    value_191 = _Cell(value_190)
                    _stmt_stack[-1].append(value_191)
                    value_192 = local_t2p_l6654_d5b783adde_175
                    value_193 = _Cell(value_192)
                    _stmt_stack[-1].append(value_193)
                    value_194 = local_t2p_l6655_39185951e8_182
                    value_195 = _Cell(value_194)
                    _stmt_stack[-1].append(value_195)
                    with _roots.heap.scope_context:
                        try:
                            value_196 = local_t2p_l6641_6c9dbc84c6_4.get()
                            value_197 = _Cell(value_196)
                            value_198 = local_t2p_l6642_31f0c89b7e_5.get()
                            value_199 = _Cell(value_198)
                            value_200 = _Vector([value_197, value_199], 2)
                            local_t2p_l6657_3da0c8b737_200 = _roots.bind(_Cell(value_200))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_202 = _roots.keep(local_t2p_l6657_3da0c8b737_200)
                        value_203 = value_202
                    value_204 = _Cell(value_203)
                    _stmt_stack[-1].append(value_204)
                    value_205 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_191, value_193, value_195, value_204)
                    _stmt_stack[-1].append(value_205)
                    value_206 = value_205
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_168, value_207)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_209 = local_t2p_l6643_51806e7c14_9
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                value_213 = _Cell("Promise")
                _stmt_stack[-1].append(value_213)
                value_214 = _Cell(True)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_213, value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = _Cell(value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_212, value_216)
                value_218 = value_217
                value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_218,))
                _stmt_stack[-1].append(value_219)
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_220)
                if value_221:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_222 = local_t2p_l6643_51806e7c14_9
                                value_223 = _Cell(value_222)
                                _stmt_stack[-1].append(value_223)
                                value_224 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_223)
                                _stmt_stack[-1].append(value_224)
                                local_t2p_l6658_c350bedf52_224 = value_224
                                _roots.scopes[-1].append(local_t2p_l6658_c350bedf52_224)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_226 = local_t2p_l6658_c350bedf52_224
                                value_227 = _Cell(value_226)
                                _stmt_stack[-1].append(value_227)
                                value_228 = "then"
                                value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
                                _stmt_stack[-1].append(value_229)
                                value_230 = _Cell(value_229)
                                _stmt_stack[-1].append(value_230)
                                value_231 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_227, value_230)
                                _stmt_stack[-1].append(value_231)
                                local_t2p_l6659_e402225c91_231 = value_231
                                _roots.scopes[-1].append(local_t2p_l6659_e402225c91_231)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_233 = local_t2p_l6658_c350bedf52_224
                                value_234 = _Cell(value_233)
                                _stmt_stack[-1].append(value_234)
                                value_235 = local_t2p_l6659_e402225c91_231
                                value_236 = _Cell(value_235)
                                _stmt_stack[-1].append(value_236)
                                value_237 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_234, value_236)
                                _stmt_stack[-1].append(value_237)
                                local_t2p_l6660_57194b37f9_237 = value_237
                                _roots.scopes[-1].append(local_t2p_l6660_57194b37f9_237)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_239 = local_t2p_l6660_57194b37f9_237
                            value_240 = _Cell(value_239)
                            _stmt_stack[-1].append(value_240)
                            value_241 = local_t2p_l6658_c350bedf52_224
                            value_242 = _Cell(value_241)
                            _stmt_stack[-1].append(value_242)
                            value_243 = local_t2p_l6659_e402225c91_231
                            value_244 = _Cell(value_243)
                            _stmt_stack[-1].append(value_244)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_245 = _Cell("")
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = _Cell("(left) => handlePipeResult(left, def.out, ctx)")
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = _Cell(False)
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = _Cell(True)
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = local_t2p_l6637_b4f278170d_0.get()
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = _Cell(value_250)
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = local_t2p_l6642_31f0c89b7e_5.get()
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = _Cell(value_252)
                                    _stmt_stack[-1].append(value_253)
                                    def value_254(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return fn____npm_cache_packages_e149b34141797f1bdf_808c2c6700(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_255 = capture0.get()
                                            value_256 = _storage._copy_e18b50ad06c684(value_255, True)
                                            value_257 = _Cell(value_256)
                                            value_258 = capture1.get()
                                            value_259 = _storage._copy_e18b50ad06c684(value_258, True)
                                            value_260 = _Cell(value_259)
                                            return value_254(value_257, value_260)
                                        return _Function(fn____npm_cache_packages_e149b34141797f1bdf_808c2c6700, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_808c2c6700), (state, capture0, capture1,))
                                    value_261 = _roots.keep(value_254(value_251, value_253))
                                    value_262 = _Cell(value_261)
                                    _stmt_stack[-1].append(value_262)
                                    value_263 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_245, value_246, value_247, value_248, value_249, value_262)
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = _Cell(value_263)
                                    _stmt_stack[-1].append(value_264)
                                    value_265 = _roots.keep(_Vector([value_264], 1))
                                    local_t2p_l6661_6b56c66e58_265 = _roots.bind(_Cell(value_265))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_267 = _roots.keep(local_t2p_l6661_6b56c66e58_265)
                                value_268 = value_267
                            value_269 = _Cell(value_268)
                            _stmt_stack[-1].append(value_269)
                            value_270 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_240, value_242, value_244, value_269)
                            _stmt_stack[-1].append(value_270)
                            value_271 = value_270
                        _roots.operands[0].append(value_271)
                        return value_271
                    except (_Return, _Thrown) as _stmt_error:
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
                value_272 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:93727")
                _stmt_stack[-1].append(value_272)
                value_273 = _Cell("handlePipeResult")
                _stmt_stack[-1].append(value_273)
                value_274 = _Cell(3.0)
                _stmt_stack[-1].append(value_274)
                value_275 = _Cell("function handlePipeResult(left, next, ctx) {\n    // Any issue stops the pipe, so a failing refinement never feeds its transform. An unrecognized key is the exception: it describes the input's extra properties, not the value being piped, and an enclosing intersection may yet reconcile it.\n    if (left.issues.some((iss) => iss.code !== \"unrecognized_keys\")) {\n        // prevent further checks\n        left.aborted = true;\n        return left;\n    }\n    return next._zod.run({ value: left.value, issues: left.issues }, ctx);\n}")
                _stmt_stack[-1].append(value_275)
                value_276 = _Cell(True)
                _stmt_stack[-1].append(value_276)
                value_277 = _Cell(True)
                _stmt_stack[-1].append(value_277)
                def value_278():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_5d8edd164e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_278()
                    return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_5d8edd164e, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_5d8edd164e), (state, ))
                value_279 = _roots.keep(value_278())
                value_280 = _Cell(value_279)
                _stmt_stack[-1].append(value_280)
                value_281 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_272, value_273, value_274, value_275, value_276, value_277, value_280)
                _stmt_stack[-1].append(value_281)
                value_282 = _Cell(value_281)
                _stmt_stack[-1].append(value_282)
                value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_283)
                value_284 = _Cell(value_283)
                _stmt_stack[-1].append(value_284)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_285 = local_t2p_l6643_51806e7c14_9
                        value_286 = _Cell(value_285)
                        _stmt_stack[-1].append(value_286)
                        value_287 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_286)
                        _stmt_stack[-1].append(value_287)
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = local_t2p_l6637_b4f278170d_0.get()
                        _stmt_stack[-1].append(value_289)
                        value_290 = _Cell(value_289)
                        _stmt_stack[-1].append(value_290)
                        value_291 = _Cell("out")
                        _stmt_stack[-1].append(value_291)
                        value_292 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_290, value_291)
                        _stmt_stack[-1].append(value_292)
                        value_293 = _Cell(value_292)
                        _stmt_stack[-1].append(value_293)
                        value_294 = local_t2p_l6642_31f0c89b7e_5.get()
                        _stmt_stack[-1].append(value_294)
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        value_296 = _roots.keep(_Vector([value_288, value_293, value_295], 3))
                        local_t2p_l6662_45695966bc_296 = _roots.bind(_Cell(value_296))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_298 = _roots.keep(local_t2p_l6662_45695966bc_296)
                    value_299 = value_298
                value_300 = _Cell(value_299)
                _stmt_stack[-1].append(value_300)
                value_301 = _Cell("handlePipeResult")
                _stmt_stack[-1].append(value_301)
                value_302 = _Cell(True)
                _stmt_stack[-1].append(value_302)
                value_303 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_282, value_284, value_300, value_301, value_302)
                _stmt_stack[-1].append(value_303)
                _roots.operands[0].append(value_303)
                return value_303
            except (_Return, _Thrown) as _stmt_error:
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
                value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_304)
                return value_304
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d0acdc6849 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d0acdc6849(state, local_t2p_l6798_1d89beda96_0, local_t2p_l6799_fe4a9e0b5e_1, local_t2p_l6800_c396e44ceb_2, local_t2p_l6801_ba615b8c0e_3, local_t2p_l6802_53e280e717_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d0acdc6849"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0acdc6849, unit_af5bb352bec5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0acdc6849:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0acdc6849 = True
    with state._heap.frame(state, (local_t2p_l6798_1d89beda96_0, local_t2p_l6799_fe4a9e0b5e_1, local_t2p_l6800_c396e44ceb_2, local_t2p_l6801_ba615b8c0e_3, local_t2p_l6802_53e280e717_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6798_1d89beda96_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6802_53e280e717_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6799_fe4a9e0b5e_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6800_c396e44ceb_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l6802_53e280e717_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l6802_53e280e717_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_83ea3eff46(state, value_7, value_9, value_11, value_13, value_18, value_23)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d397025be4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d397025be4(state, local_t2p_l6847_d4cb0b0844_0, local_t2p_l6848_fe46c7a976_1, local_t2p_l6849_4a55a1f446_2, local_t2p_l6850_4eb19e63ca_3, local_t2p_l6851_650b3bd10b_4, local_t2p_l6852_0b1d09b7a6_5, local_t2p_l6853_422f8b7709_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d397025be4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d397025be4, unit_c5fed1039dd5, unit_ed7ded5195a6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d397025be4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d397025be4 = True
    with state._heap.frame(state, (local_t2p_l6847_d4cb0b0844_0, local_t2p_l6848_fe46c7a976_1, local_t2p_l6849_4a55a1f446_2, local_t2p_l6850_4eb19e63ca_3, local_t2p_l6851_650b3bd10b_4, local_t2p_l6852_0b1d09b7a6_5, local_t2p_l6853_422f8b7709_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l6847_d4cb0b0844_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6848_fe46c7a976_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6849_4a55a1f446_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l6853_422f8b7709_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6850_4eb19e63ca_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l6851_650b3bd10b_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l6853_422f8b7709_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_0958bcefdb(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_01d8bfe019 = False
def fn____npm_cache_packages_e149b34141797f1bdf_01d8bfe019(state, local_t2p_l6996_4c957b6c35_0, local_t2p_l6997_37890ae0e1_1, local_t2p_l6998_1208015ff1_2, local_t2p_l6999_b5b27e38ec_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_01d8bfe019"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_01d8bfe019, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_01d8bfe019:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_01d8bfe019 = True
    with state._heap.frame(state, (local_t2p_l6996_4c957b6c35_0, local_t2p_l6997_37890ae0e1_1, local_t2p_l6998_1208015ff1_2, local_t2p_l6999_b5b27e38ec_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l7000_15d8fffae1_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l7000_15d8fffae1_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l7000_15d8fffae1_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "cleanRegex"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l7001_984a72f9a4_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l7001_984a72f9a4_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l7000_15d8fffae1_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l7001_984a72f9a4_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l7002_6da9b845d9_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l7002_6da9b845d9_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l7002_6da9b845d9_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l7000_15d8fffae1_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l7001_984a72f9a4_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        try:
                            value_28 = local_t2p_l6999_b5b27e38ec_3.get()
                            value_29 = _Cell(value_28)
                            value_30 = _Vector([value_29], 1)
                            local_t2p_l7003_dacd394b32_30 = _roots.bind(_Cell(value_30))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_32 = _roots.keep(local_t2p_l7003_dacd394b32_30)
                        value_33 = value_32
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = value_35
                _roots.operands[0].append(value_36)
                return value_36
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e250f0d686 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e250f0d686(state, local_t2p_l7120_64bbfde737_0, local_t2p_l7121_38af7748f8_1, local_t2p_l7122_31516f33cc_2, local_t2p_l7123_4a16e8de32_3, local_t2p_l7124_9f20be127c_4, local_t2p_l7125_759f156c21_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e250f0d686"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e250f0d686, unit_de618a50001c, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e250f0d686:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e250f0d686 = True
    with state._heap.frame(state, (local_t2p_l7120_64bbfde737_0, local_t2p_l7121_38af7748f8_1, local_t2p_l7122_31516f33cc_2, local_t2p_l7123_4a16e8de32_3, local_t2p_l7124_9f20be127c_4, local_t2p_l7125_759f156c21_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l7120_64bbfde737_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7121_38af7748f8_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7125_759f156c21_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l7122_31516f33cc_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l7123_4a16e8de32_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l7124_9f20be127c_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l7125_759f156c21_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_0f47f1d675(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_55c88dd1df = False
def fn____npm_cache_packages_e149b34141797f1bdf_55c88dd1df(state, local_t2p_l7217_7dc81bb82e_0, local_t2p_l7218_0fe87275ee_1, local_t2p_l7219_17965aac85_2, local_t2p_l7220_4f6a08324a_3, local_t2p_l7221_a8a3d72d4b_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_55c88dd1df"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_55c88dd1df, unit_232313f05355, unit_267b7e6535c3, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_55c88dd1df:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_55c88dd1df = True
    with state._heap.frame(state, (local_t2p_l7217_7dc81bb82e_0, local_t2p_l7218_0fe87275ee_1, local_t2p_l7219_17965aac85_2, local_t2p_l7220_4f6a08324a_3, local_t2p_l7221_a8a3d72d4b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l7221_a8a3d72d4b_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = "function"
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_11, value_14)
                value_16 = not (value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                if value_20:
                    _stmt_stack.append([])
                    try:
                        value_21 = _Cell("Error")
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(True)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        with _roots.heap.scope_context:
                            try:
                                value_25 = "implementAsync() must be called with a function"
                                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                                value_27 = _Cell(value_26)
                                value_28 = _Vector([value_27], 1)
                                local_t2p_l7222_48d0ba667d_28 = _roots.bind(_Cell(value_28))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_30 = _roots.keep(local_t2p_l7222_48d0ba667d_28)
                            value_31 = value_30
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_24, value_32)
                        _stmt_stack[-1].append(value_33)
                        raise _Thrown("_exception_e18b50ad06c684", value_33, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_34 = _Cell("Object")
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(True)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_34, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l7223_0705d3227c_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l7223_0705d3227c_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l7223_0705d3227c_36
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = "defineProperty"
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_39, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l7224_59fc93fe23_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l7224_59fc93fe23_43)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l7223_0705d3227c_36
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l7224_59fc93fe23_43
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_46, value_48)
                        _stmt_stack[-1].append(value_49)
                        local_t2p_l7225_bc64b4c100_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l7225_bc64b4c100_49)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_51 = local_t2p_l7225_bc64b4c100_49
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = local_t2p_l7223_0705d3227c_36
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = local_t2p_l7224_59fc93fe23_43
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_57 = _Cell("")
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(0.0)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell("async function (...args) {\n            const parsedArgs = inst._def.input ? await parseAsync(inst._def.input, args) : args;\n            const result = await Reflect.apply(func, this, parsedArgs);\n            if (inst._def.output) {\n                return await parseAsync(inst._def.output, result);\n            }\n            return result;\n        }")
                            _stmt_stack[-1].append(value_59)
                            value_60 = local_t2p_l7217_7dc81bb82e_0.get()
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l7221_a8a3d72d4b_4.get()
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            def value_64(capture0, capture1):
                                def invoke(argument2, argument3):
                                    return unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_9693f269b2(state, capture0, capture1, _Cell(argument2), _Cell(argument3))
                                def clone():
                                    value_65 = capture0.get()
                                    value_66 = _storage._copy_e18b50ad06c684(value_65, True)
                                    value_67 = _Cell(value_66)
                                    value_68 = capture1.get()
                                    value_69 = _storage._copy_e18b50ad06c684(value_68, True)
                                    value_70 = _Cell(value_69)
                                    return value_64(value_67, value_70)
                                return _Function(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_9693f269b2, invoke, clone, state._function_code(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_9693f269b2), (state, capture0, capture1,))
                            value_71 = _roots.keep(value_64(value_61, value_63))
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceAsyncFunction_730_dd69993756(state, value_57, value_58, value_59, value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = "_zod"
                            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_78 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_78)
                                    local_t2p_l7226_e856636b2f_78 = value_78
                                    _roots.scopes[-1].append(local_t2p_l7226_e856636b2f_78)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_80 = local_t2p_l7226_e856636b2f_78
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell("value")
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = local_t2p_l7217_7dc81bb82e_0.get()
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell("_zod")
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_84, value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_81, value_82, value_87)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_89 = local_t2p_l7226_e856636b2f_78
                                    value_90 = _Cell(value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell("enumerable")
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = False
                                    value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_92,))
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_90, value_91, value_94)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_96 = local_t2p_l7226_e856636b2f_78
                                value_97 = value_96
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _roots.keep(_Vector([value_74, value_77, value_98], 3))
                            local_t2p_l7227_efeec548d1_99 = _roots.bind(_Cell(value_99))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_101 = _roots.keep(local_t2p_l7227_efeec548d1_99)
                        value_102 = value_101
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_52, value_54, value_56, value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = value_104
                raise _Return(value_105)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_106)
                raise _Return(value_106)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f2cc447228 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f2cc447228(state, local_t2p_l7388_07310058c6_0, local_t2p_l7389_750e2f8904_1, local_t2p_l7390_22ee1b2242_2, local_t2p_l7391_3eafd1e695_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f2cc447228"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2cc447228, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2cc447228:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2cc447228 = True
    with state._heap.frame(state, (local_t2p_l7388_07310058c6_0, local_t2p_l7389_750e2f8904_1, local_t2p_l7390_22ee1b2242_2, local_t2p_l7391_3eafd1e695_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("d")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l7392_6e7fc515c2_7 = value_7
                _roots.scopes[-1].append(local_t2p_l7392_6e7fc515c2_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l7392_6e7fc515c2_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7388_07310058c6_0.get()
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
                value_14 = local_t2p_l7392_6e7fc515c2_7
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("_cachedInner")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_20)
                value_22 = not (value_21)
                value_23 = value_22
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_25)
                if value_26:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l7392_6e7fc515c2_7
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28)
                                _stmt_stack[-1].append(value_29)
                                local_t2p_l7393_555b81b06b_29 = value_29
                                _roots.scopes[-1].append(local_t2p_l7393_555b81b06b_29)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_31 = "_cachedInner"
                                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                                local_t2p_l7394_cdda8a92a5_32 = value_32
                                _roots.scopes[-1].append(local_t2p_l7394_cdda8a92a5_32)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_34 = local_t2p_l7388_07310058c6_0.get()
                                            local_t2p_l7395_7d4d3f795b_34 = value_34
                                            _roots.scopes[-1].append(local_t2p_l7395_7d4d3f795b_34)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_36 = local_t2p_l7395_7d4d3f795b_34
                                            value_37 = _Cell(value_36)
                                            _stmt_stack[-1].append(value_37)
                                            value_38 = "getter"
                                            value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
                                            _stmt_stack[-1].append(value_39)
                                            value_40 = _Cell(value_39)
                                            _stmt_stack[-1].append(value_40)
                                            value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_37, value_40)
                                            _stmt_stack[-1].append(value_41)
                                            local_t2p_l7396_ed91c41278_41 = value_41
                                            _roots.scopes[-1].append(local_t2p_l7396_ed91c41278_41)
                                        with _roots.heap.statement_context:
                                            value_43 = local_t2p_l7395_7d4d3f795b_34
                                            value_44 = _Cell(value_43)
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = local_t2p_l7396_ed91c41278_41
                                            value_46 = _Cell(value_45)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_44, value_46)
                                            _stmt_stack[-1].append(value_47)
                                            local_t2p_l7397_6c708e6d0b_47 = value_47
                                            _roots.scopes[-1].append(local_t2p_l7397_6c708e6d0b_47)
                                        value_49 = local_t2p_l7397_6c708e6d0b_47
                                        value_50 = _Cell(value_49)
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = local_t2p_l7395_7d4d3f795b_34
                                        value_52 = _Cell(value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = local_t2p_l7396_ed91c41278_41
                                        value_54 = _Cell(value_53)
                                        _stmt_stack[-1].append(value_54)
                                        def value_55():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_56 = _Vector([], 0)
                                                    local_t2p_l7398_b7680638ab_56 = _roots.bind(_Cell(value_56))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_58 = _roots.keep(local_t2p_l7398_b7680638ab_56)
                                                value_59 = value_58
                                            return value_59
                                        value_60 = _roots.keep(value_55())
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_50, value_52, value_54, value_61)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = value_62
                                    local_t2p_l7399_965f31cfbd_63 = value_63
                                    _roots.scopes[-1].append(local_t2p_l7399_965f31cfbd_63)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_65 = local_t2p_l7393_555b81b06b_29
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = local_t2p_l7394_cdda8a92a5_32
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = local_t2p_l7399_965f31cfbd_63
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(True)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_66, value_68, value_70, value_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_73 = local_t2p_l7399_965f31cfbd_63
                                value_74 = value_73
                            value_75 = _roots.keep(value_74)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_76 = local_t2p_l7392_6e7fc515c2_7
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell("_cachedInner")
                _stmt_stack[-1].append(value_80)
                value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_79, value_80)
                _stmt_stack[-1].append(value_81)
                _roots.operands[0].append(value_81)
                return value_81
            except (_Return, _Thrown) as _stmt_error:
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
                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_82)
                return value_82
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_db90328293 = False
def fn____npm_cache_packages_e149b34141797f1bdf_db90328293(state, local_t2p_l7415_630ac058fd_0, local_t2p_l7416_bf08c81af1_1, local_t2p_l7417_8692db9f5a_2, local_t2p_l7418_76129464d7_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_db90328293"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_db90328293, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_db90328293:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_db90328293 = True
    with state._heap.frame(state, (local_t2p_l7415_630ac058fd_0, local_t2p_l7416_bf08c81af1_1, local_t2p_l7417_8692db9f5a_2, local_t2p_l7418_76129464d7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l7418_76129464d7_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("innerType")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l7419_6b7430a388_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l7419_6b7430a388_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_10 = local_t2p_l7419_6b7430a388_8
                    value_11 = value_10.tag
                    value_12 = value_11 == 0
                    value_13 = value_12
                    if not value_12:
                        value_14 = local_t2p_l7419_6b7430a388_8
                        value_15 = value_14.tag
                        value_16 = value_15 == 1
                        value_13 = value_16
                    if value_13:
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_18)
                        value_17 = value_18
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l7419_6b7430a388_8
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell("_zod")
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l7420_ace4a7eed5_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l7420_ace4a7eed5_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l7420_ace4a7eed5_22
                            value_25 = value_24.tag
                            value_26 = value_25 == 0
                            value_27 = value_26
                            if not value_26:
                                value_28 = local_t2p_l7420_ace4a7eed5_22
                                value_29 = value_28.tag
                                value_30 = value_29 == 1
                                value_27 = value_30
                            if value_27:
                                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_32)
                                value_31 = value_32
                            else:
                                value_33 = local_t2p_l7420_ace4a7eed5_22
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell("propValues")
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                                _stmt_stack[-1].append(value_36)
                                value_31 = value_36
                            value_37 = _roots.keep(value_31)
                        value_17 = value_37
                    value_38 = _roots.keep(value_17)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_98a597ab32 = False
def fn____npm_cache_packages_e149b34141797f1bdf_98a597ab32(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_98a597ab32"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_98a597ab32, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_98a597ab32:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_98a597ab32 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_fd38b440ea.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_40cfd435d2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_40cfd435d2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_40cfd435d2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_40cfd435d2, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_40cfd435d2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_40cfd435d2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodEmail")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0e392fd93e = False
def fn____npm_cache_packages_e149b34141797f1bdf_0e392fd93e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0e392fd93e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e392fd93e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e392fd93e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e392fd93e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("URL_UNPARSEABLE")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0f8a2d5a94 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0f8a2d5a94(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0f8a2d5a94"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f8a2d5a94, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f8a2d5a94:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f8a2d5a94 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodCIDRv6")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5cfe426410 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5cfe426410(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5cfe426410"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5cfe426410, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5cfe426410:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5cfe426410 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodE164")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d68cfb3917 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d68cfb3917(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d68cfb3917"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d68cfb3917, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d68cfb3917:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d68cfb3917 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodBoolean")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9752be2c2e = False
def fn____npm_cache_packages_e149b34141797f1bdf_9752be2c2e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9752be2c2e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9752be2c2e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9752be2c2e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9752be2c2e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodPrefault")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_26519bfe57 = False
def fn____npm_cache_packages_e149b34141797f1bdf_26519bfe57(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_26519bfe57"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_26519bfe57, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_26519bfe57:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_26519bfe57 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodTemplateLiteral")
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
