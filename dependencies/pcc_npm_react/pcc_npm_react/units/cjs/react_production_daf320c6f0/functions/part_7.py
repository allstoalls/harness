# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_react._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_react import _values as _storage
_linked_fn____npm_cache_packages_40d85676dee7ae0556_5fd732493e = False
def fn____npm_cache_packages_40d85676dee7ae0556_5fd732493e(state) -> None:
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_5fd732493e"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_5fd732493e, unit_1c7fff275bdd, unit_1f271f698ddc
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_5fd732493e:
        from pcc_npm_react.units.cjs import react_production_daf320c6f0 as unit_1c7fff275bdd
        from pcc_node_runtime.runtime.units.runtime_source.commonjs_843e2d6de5.functions import part_f as unit_1f271f698ddc
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_5fd732493e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_40d85676dee7ae0556_69ced0467b.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_1f271f698ddc.fn_t2p_rt_commonjs_ts_jsCommonJsRequire_650_ef80759165(state, value_2)
                _stmt_stack[-1].append(value_3)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_e4cae660a6 = False
def fn____npm_cache_packages_40d85676dee7ae0556_e4cae660a6(state, local_t2p_l69366_e620eb51a0_0, local_t2p_l69367_4ac4a7fb1b_1, local_t2p_l69368_f47b3c23ad_2, local_t2p_l69369_d05cbff485_3, local_t2p_l69370_b8b16fde81_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_e4cae660a6"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_e4cae660a6, unit_1f9095525dce, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e6652cdee45c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_e4cae660a6:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_d as unit_1f9095525dce
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_e4cae660a6 = True
    with state._heap.frame(state, (local_t2p_l69366_e620eb51a0_0, local_t2p_l69367_4ac4a7fb1b_1, local_t2p_l69368_f47b3c23ad_2, local_t2p_l69369_d05cbff485_3, local_t2p_l69370_b8b16fde81_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("key")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l69371_2686dfdd67_8 = value_8
                _roots.scopes[-1].append(local_t2p_l69371_2686dfdd67_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l69371_2686dfdd67_8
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
                value_15 = _Cell("escaperLookup")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l69372_d5ab49beeb_17 = value_17
                _roots.scopes[-1].append(local_t2p_l69372_d5ab49beeb_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l69372_d5ab49beeb_17
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l69371_2686dfdd67_8
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l69370_b8b16fde81_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_25, value_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l69372_d5ab49beeb_17
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l69373_ebd0b294b1_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l69373_ebd0b294b1_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l69373_ebd0b294b1_32
                        value_35 = _storage._copy_722c8d56560652(value_34, False)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("=")
                        _stmt_stack[-1].append(value_37)
                        value_38 = "=0"
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_36, value_37, value_40)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l69373_ebd0b294b1_32
                        value_43 = _storage._copy_722c8d56560652(value_42, False)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(":")
                        _stmt_stack[-1].append(value_45)
                        value_46 = "=2"
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_44, value_45, value_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_50 = local_t2p_l69373_ebd0b294b1_32
                    value_51 = _storage._copy_722c8d56560652(value_50, False)
                    _stmt_stack[-1].append(value_51)
                    value_52 = value_51
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_31, value_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = "$"
                value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l69371_2686dfdd67_8
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell("key")
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_59, value_60)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l69374_8de0ce62f4_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l69374_8de0ce62f4_61)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_63 = local_t2p_l69374_8de0ce62f4_61
                        value_64 = _storage._copy_722c8d56560652(value_63, False)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = "replace"
                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_65, value_68)
                        _stmt_stack[-1].append(value_69)
                        local_t2p_l69375_68ed4ed1d4_69 = value_69
                        _roots.scopes[-1].append(local_t2p_l69375_68ed4ed1d4_69)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_71 = local_t2p_l69374_8de0ce62f4_61
                        value_72 = _storage._copy_722c8d56560652(value_71, False)
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l69375_68ed4ed1d4_69
                        value_75 = _storage._copy_722c8d56560652(value_74, False)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_73, value_76)
                        _stmt_stack[-1].append(value_77)
                        local_t2p_l69376_839cf561d3_77 = value_77
                        _roots.scopes[-1].append(local_t2p_l69376_839cf561d3_77)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_79 = local_t2p_l69376_839cf561d3_77
                    value_80 = _storage._copy_722c8d56560652(value_79, False)
                    _stmt_stack[-1].append(value_80)
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = local_t2p_l69374_8de0ce62f4_61
                    value_83 = _storage._copy_722c8d56560652(value_82, False)
                    _stmt_stack[-1].append(value_83)
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = local_t2p_l69375_68ed4ed1d4_69
                    value_86 = _storage._copy_722c8d56560652(value_85, False)
                    _stmt_stack[-1].append(value_86)
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_88 = _Cell("/[=:]/g")
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell("")
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(1.0)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell("")
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(True)
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(True)
                            _stmt_stack[-1].append(value_95)
                            value_96 = local_t2p_l69372_d5ab49beeb_17
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            def value_98(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_7b299069c7(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_99 = capture0.get()
                                    value_100 = _Cell(value_99)
                                    return value_98(value_100)
                                return _Function(unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_7b299069c7, invoke, clone, state._function_code(unit_1f9095525dce.fn____npm_cache_packages_40d85676dee7ae0556_7b299069c7), (state, capture0,))
                            value_101 = _roots.keep(value_98(value_97))
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_91, value_92, value_93, value_94, value_95, value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _roots.keep(_Vector([value_90, value_104], 2))
                            local_t2p_l69377_2c332e1d61_105 = _roots.bind(_Cell(value_105))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_107 = _roots.keep(local_t2p_l69377_2c332e1d61_105)
                        value_108 = value_107
                    value_109 = _Cell(value_108)
                    _stmt_stack[-1].append(value_109)
                    value_110 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_81, value_84, value_87, value_109)
                    _stmt_stack[-1].append(value_110)
                    value_111 = value_110
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_57, value_112)
                _stmt_stack[-1].append(value_113)
                _roots.operands[0].append(value_113)
                return value_113
            except (_Return, _Thrown) as _stmt_error:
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
                value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_114)
                return value_114
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_f7152743b1 = False
def fn____npm_cache_packages_40d85676dee7ae0556_f7152743b1(state, local_t2p_l69440_6b2c887dbd_0, local_t2p_l69441_1e974dceb0_1, local_t2p_l69442_d9cc232a15_2, local_t2p_l69443_c236ae7ab8_3, local_t2p_l69444_b207be7e14_4, local_t2p_l69445_87b791f3c4_5):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_f7152743b1"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_f7152743b1, unit_1dc316610b36, unit_4d89f1d7a209, unit_51fda80c043a, unit_737c6804da56, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_f7152743b1:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_c as unit_1dc316610b36
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_5 as unit_737c6804da56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_f7152743b1 = True
    with state._heap.frame(state, (local_t2p_l69440_6b2c887dbd_0, local_t2p_l69441_1e974dceb0_1, local_t2p_l69442_d9cc232a15_2, local_t2p_l69443_c236ae7ab8_3, local_t2p_l69444_b207be7e14_4, local_t2p_l69445_87b791f3c4_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("thenable")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l69446_bf7698eaee_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l69446_bf7698eaee_9.get()
                _stmt_stack[-1].append(value_11)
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
                value_16 = local_t2p_l69446_bf7698eaee_9.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l69445_87b791f3c4_5.get()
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l69446_bf7698eaee_9.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("thenable")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("status")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_26, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l69447_aae0581ecb_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l69447_aae0581ecb_28)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l69448_17be0f8839_29 = 3
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_31 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_33 = local_t2p_l69448_17be0f8839_29
                                    value_34 = value_33 == 3
                                    value_35 = value_34
                                    if value_34:
                                        value_36 = local_t2p_l69447_aae0581ecb_28
                                        value_37 = _storage._copy_722c8d56560652(value_36, False)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = "fulfilled"
                                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _storage._equal_722c8d56560652(value_37, value_39)
                                        value_35 = value_40
                                    if value_35:
                                        def value_41():
                                            nonlocal local_t2p_l69448_17be0f8839_29
                                            try:
                                                local_t2p_l69448_17be0f8839_29 = 0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_41()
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
                                    value_42 = local_t2p_l69448_17be0f8839_29
                                    value_43 = value_42 == 3
                                    value_44 = value_43
                                    if value_43:
                                        value_45 = local_t2p_l69447_aae0581ecb_28
                                        value_46 = _storage._copy_722c8d56560652(value_45, False)
                                        _stmt_stack[-1].append(value_46)
                                        value_47 = "rejected"
                                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = _storage._equal_722c8d56560652(value_46, value_48)
                                        value_44 = value_49
                                    if value_44:
                                        def value_50():
                                            nonlocal local_t2p_l69448_17be0f8839_29
                                            try:
                                                local_t2p_l69448_17be0f8839_29 = 1
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_50()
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
                                    value_51 = local_t2p_l69448_17be0f8839_29
                                    value_52 = value_51 == 3
                                    if value_52:
                                        def value_53():
                                            nonlocal local_t2p_l69448_17be0f8839_29
                                            try:
                                                local_t2p_l69448_17be0f8839_29 = 2
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_53()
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
                                    value_54 = local_t2p_l69448_17be0f8839_29
                                    value_55 = value_54 <= 0
                                    if value_55:
                                        def value_56():
                                            nonlocal local_t2p_l69448_17be0f8839_29
                                            _stmt_stack.append([])
                                            try:
                                                value_57 = local_t2p_l69446_bf7698eaee_9.get()
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = _Cell(value_57)
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = _Cell("thenable")
                                                _stmt_stack[-1].append(value_59)
                                                value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_58, value_59)
                                                _stmt_stack[-1].append(value_60)
                                                value_61 = _Cell(value_60)
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = _Cell("value")
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_61, value_62)
                                                _stmt_stack[-1].append(value_63)
                                                raise _Return(value_63)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_56()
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
                                    value_64 = local_t2p_l69448_17be0f8839_29
                                    value_65 = value_64 <= 1
                                    if value_65:
                                        def value_66():
                                            nonlocal local_t2p_l69448_17be0f8839_29
                                            _stmt_stack.append([])
                                            try:
                                                value_67 = local_t2p_l69446_bf7698eaee_9.get()
                                                _stmt_stack[-1].append(value_67)
                                                value_68 = _Cell(value_67)
                                                _stmt_stack[-1].append(value_68)
                                                value_69 = _Cell("thenable")
                                                _stmt_stack[-1].append(value_69)
                                                value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_68, value_69)
                                                _stmt_stack[-1].append(value_70)
                                                value_71 = _Cell(value_70)
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = _Cell("reason")
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_71, value_72)
                                                _stmt_stack[-1].append(value_73)
                                                raise _Thrown("_exception_722c8d56560652", value_73, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_66()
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
                                    value_74 = local_t2p_l69448_17be0f8839_29
                                    value_75 = value_74 <= 2
                                    if value_75:
                                        def value_76():
                                            nonlocal local_t2p_l69448_17be0f8839_29
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_77 = "string"
                                                                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                                                                _stmt_stack[-1].append(value_78)
                                                                value_79 = _Cell(value_78)
                                                                _stmt_stack[-1].append(value_79)
                                                                value_80 = local_t2p_l69446_bf7698eaee_9.get()
                                                                _stmt_stack[-1].append(value_80)
                                                                value_81 = _Cell(value_80)
                                                                _stmt_stack[-1].append(value_81)
                                                                value_82 = _Cell("thenable")
                                                                _stmt_stack[-1].append(value_82)
                                                                value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_81, value_82)
                                                                _stmt_stack[-1].append(value_83)
                                                                value_84 = _Cell(value_83)
                                                                _stmt_stack[-1].append(value_84)
                                                                value_85 = _Cell("status")
                                                                _stmt_stack[-1].append(value_85)
                                                                value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_84, value_85)
                                                                _stmt_stack[-1].append(value_86)
                                                                value_87 = _Cell(value_86)
                                                                _stmt_stack[-1].append(value_87)
                                                                value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_87)
                                                                value_89 = value_88
                                                                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                                                                _stmt_stack[-1].append(value_90)
                                                                value_91 = _Cell(value_90)
                                                                _stmt_stack[-1].append(value_91)
                                                                value_92 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_79, value_91)
                                                                value_93 = value_92
                                                                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_93,))
                                                                _stmt_stack[-1].append(value_94)
                                                                value_95 = _Cell(value_94)
                                                                _stmt_stack[-1].append(value_95)
                                                                value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_95)
                                                                if value_96:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_98 = local_t2p_l69446_bf7698eaee_9.get()
                                                                            _stmt_stack[-1].append(value_98)
                                                                            value_99 = _Cell(value_98)
                                                                            _stmt_stack[-1].append(value_99)
                                                                            value_100 = _Cell("thenable")
                                                                            _stmt_stack[-1].append(value_100)
                                                                            value_101 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_99, value_100)
                                                                            _stmt_stack[-1].append(value_101)
                                                                            local_t2p_l69449_4af63c58c2_101 = value_101
                                                                            _roots.scopes[-1].append(local_t2p_l69449_4af63c58c2_101)
                                                                        with _roots.heap.statement_context:
                                                                            value_103 = local_t2p_l69449_4af63c58c2_101
                                                                            value_104 = _storage._copy_722c8d56560652(value_103, False)
                                                                            _stmt_stack[-1].append(value_104)
                                                                            value_105 = _Cell(value_104)
                                                                            _stmt_stack[-1].append(value_105)
                                                                            value_106 = "then"
                                                                            value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                                                                            _stmt_stack[-1].append(value_107)
                                                                            value_108 = _Cell(value_107)
                                                                            _stmt_stack[-1].append(value_108)
                                                                            value_109 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_105, value_108)
                                                                            _stmt_stack[-1].append(value_109)
                                                                            local_t2p_l69450_f11802a6cb_109 = value_109
                                                                            _roots.scopes[-1].append(local_t2p_l69450_f11802a6cb_109)
                                                                        with _roots.heap.statement_context:
                                                                            value_111 = local_t2p_l69449_4af63c58c2_101
                                                                            value_112 = _storage._copy_722c8d56560652(value_111, False)
                                                                            _stmt_stack[-1].append(value_112)
                                                                            value_113 = _Cell(value_112)
                                                                            _stmt_stack[-1].append(value_113)
                                                                            value_114 = local_t2p_l69450_f11802a6cb_109
                                                                            value_115 = _storage._copy_722c8d56560652(value_114, False)
                                                                            _stmt_stack[-1].append(value_115)
                                                                            value_116 = _Cell(value_115)
                                                                            _stmt_stack[-1].append(value_116)
                                                                            value_117 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_113, value_116)
                                                                            _stmt_stack[-1].append(value_117)
                                                                            local_t2p_l69451_863f25a34f_117 = value_117
                                                                            _roots.scopes[-1].append(local_t2p_l69451_863f25a34f_117)
                                                                        value_119 = local_t2p_l69451_863f25a34f_117
                                                                        value_120 = _storage._copy_722c8d56560652(value_119, False)
                                                                        _stmt_stack[-1].append(value_120)
                                                                        value_121 = _Cell(value_120)
                                                                        _stmt_stack[-1].append(value_121)
                                                                        value_122 = local_t2p_l69449_4af63c58c2_101
                                                                        value_123 = _storage._copy_722c8d56560652(value_122, False)
                                                                        _stmt_stack[-1].append(value_123)
                                                                        value_124 = _Cell(value_123)
                                                                        _stmt_stack[-1].append(value_124)
                                                                        value_125 = local_t2p_l69450_f11802a6cb_109
                                                                        value_126 = _storage._copy_722c8d56560652(value_125, False)
                                                                        _stmt_stack[-1].append(value_126)
                                                                        value_127 = _Cell(value_126)
                                                                        _stmt_stack[-1].append(value_127)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_128 = local_t2p_l69440_6b2c887dbd_0.get()
                                                                                _stmt_stack[-1].append(value_128)
                                                                                value_129 = _Cell(value_128)
                                                                                _stmt_stack[-1].append(value_129)
                                                                                value_130 = _Cell("noop")
                                                                                _stmt_stack[-1].append(value_130)
                                                                                value_131 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_129, value_130)
                                                                                _stmt_stack[-1].append(value_131)
                                                                                value_132 = _Cell(value_131)
                                                                                _stmt_stack[-1].append(value_132)
                                                                                value_133 = local_t2p_l69440_6b2c887dbd_0.get()
                                                                                _stmt_stack[-1].append(value_133)
                                                                                value_134 = _Cell(value_133)
                                                                                _stmt_stack[-1].append(value_134)
                                                                                value_135 = _Cell("noop")
                                                                                _stmt_stack[-1].append(value_135)
                                                                                value_136 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_134, value_135)
                                                                                _stmt_stack[-1].append(value_136)
                                                                                value_137 = _Cell(value_136)
                                                                                _stmt_stack[-1].append(value_137)
                                                                                value_138 = _roots.keep(_Vector([value_132, value_137], 2))
                                                                                local_t2p_l69452_b555e55d5b_138 = _roots.bind(_Cell(value_138))
                                                                            value_140 = _roots.keep(local_t2p_l69452_b555e55d5b_138)
                                                                            value_141 = value_140
                                                                        value_142 = _Cell(value_141)
                                                                        _stmt_stack[-1].append(value_142)
                                                                        value_143 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_121, value_124, value_127, value_142)
                                                                        _stmt_stack[-1].append(value_143)
                                                                        value_144 = value_143
                                                                    value_97 = value_144
                                                                else:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_145 = local_t2p_l69446_bf7698eaee_9.get()
                                                                                    _stmt_stack[-1].append(value_145)
                                                                                    value_146 = _Cell(value_145)
                                                                                    _stmt_stack[-1].append(value_146)
                                                                                    value_147 = _Cell("thenable")
                                                                                    _stmt_stack[-1].append(value_147)
                                                                                    value_148 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_146, value_147)
                                                                                    _stmt_stack[-1].append(value_148)
                                                                                    local_t2p_l69453_d57ab269e0_148 = value_148
                                                                                    _roots.scopes[-1].append(local_t2p_l69453_d57ab269e0_148)
                                                                                try:
                                                                                    value_150 = "status"
                                                                                    value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
                                                                                    local_t2p_l69454_839c993b34_151 = value_151
                                                                                    _roots.scopes[-1].append(local_t2p_l69454_839c993b34_151)
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_153 = "pending"
                                                                                        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                                                                                        local_t2p_l69455_770a4574fb_154 = value_154
                                                                                        _roots.scopes[-1].append(local_t2p_l69455_770a4574fb_154)
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    with _roots.heap.statement_context:
                                                                                        value_156 = local_t2p_l69453_d57ab269e0_148
                                                                                        value_157 = _storage._copy_722c8d56560652(value_156, False)
                                                                                        _stmt_stack[-1].append(value_157)
                                                                                        value_158 = _Cell(value_157)
                                                                                        _stmt_stack[-1].append(value_158)
                                                                                        value_159 = local_t2p_l69454_839c993b34_151
                                                                                        value_160 = _storage._copy_722c8d56560652(value_159, False)
                                                                                        _stmt_stack[-1].append(value_160)
                                                                                        value_161 = _Cell(value_160)
                                                                                        _stmt_stack[-1].append(value_161)
                                                                                        value_162 = local_t2p_l69455_770a4574fb_154
                                                                                        value_163 = _storage._copy_722c8d56560652(value_162, False)
                                                                                        _stmt_stack[-1].append(value_163)
                                                                                        value_164 = _Cell(value_163)
                                                                                        _stmt_stack[-1].append(value_164)
                                                                                        value_165 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_165)
                                                                                        value_166 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_158, value_161, value_164, value_165)
                                                                                    value_167 = local_t2p_l69455_770a4574fb_154
                                                                                    value_168 = _storage._copy_722c8d56560652(value_167, False)
                                                                                    _stmt_stack[-1].append(value_168)
                                                                                    value_169 = value_168
                                                                                value_170 = _roots.keep(value_169)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_171 = local_t2p_l69446_bf7698eaee_9.get()
                                                                                _stmt_stack[-1].append(value_171)
                                                                                value_172 = _Cell(value_171)
                                                                                _stmt_stack[-1].append(value_172)
                                                                                value_173 = _Cell("thenable")
                                                                                _stmt_stack[-1].append(value_173)
                                                                                value_174 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_172, value_173)
                                                                                _stmt_stack[-1].append(value_174)
                                                                                local_t2p_l69456_65ec1fa960_174 = value_174
                                                                                _roots.scopes[-1].append(local_t2p_l69456_65ec1fa960_174)
                                                                            with _roots.heap.statement_context:
                                                                                value_176 = local_t2p_l69456_65ec1fa960_174
                                                                                value_177 = _storage._copy_722c8d56560652(value_176, False)
                                                                                _stmt_stack[-1].append(value_177)
                                                                                value_178 = _Cell(value_177)
                                                                                _stmt_stack[-1].append(value_178)
                                                                                value_179 = "then"
                                                                                value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_179,))
                                                                                _stmt_stack[-1].append(value_180)
                                                                                value_181 = _Cell(value_180)
                                                                                _stmt_stack[-1].append(value_181)
                                                                                value_182 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_178, value_181)
                                                                                _stmt_stack[-1].append(value_182)
                                                                                local_t2p_l69457_f48058eae2_182 = value_182
                                                                                _roots.scopes[-1].append(local_t2p_l69457_f48058eae2_182)
                                                                            with _roots.heap.statement_context:
                                                                                value_184 = local_t2p_l69456_65ec1fa960_174
                                                                                value_185 = _storage._copy_722c8d56560652(value_184, False)
                                                                                _stmt_stack[-1].append(value_185)
                                                                                value_186 = _Cell(value_185)
                                                                                _stmt_stack[-1].append(value_186)
                                                                                value_187 = local_t2p_l69457_f48058eae2_182
                                                                                value_188 = _storage._copy_722c8d56560652(value_187, False)
                                                                                _stmt_stack[-1].append(value_188)
                                                                                value_189 = _Cell(value_188)
                                                                                _stmt_stack[-1].append(value_189)
                                                                                value_190 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_186, value_189)
                                                                                _stmt_stack[-1].append(value_190)
                                                                                local_t2p_l69458_4afcbe7f17_190 = value_190
                                                                                _roots.scopes[-1].append(local_t2p_l69458_4afcbe7f17_190)
                                                                            value_192 = local_t2p_l69458_4afcbe7f17_190
                                                                            value_193 = _storage._copy_722c8d56560652(value_192, False)
                                                                            _stmt_stack[-1].append(value_193)
                                                                            value_194 = _Cell(value_193)
                                                                            _stmt_stack[-1].append(value_194)
                                                                            value_195 = local_t2p_l69456_65ec1fa960_174
                                                                            value_196 = _storage._copy_722c8d56560652(value_195, False)
                                                                            _stmt_stack[-1].append(value_196)
                                                                            value_197 = _Cell(value_196)
                                                                            _stmt_stack[-1].append(value_197)
                                                                            value_198 = local_t2p_l69457_f48058eae2_182
                                                                            value_199 = _storage._copy_722c8d56560652(value_198, False)
                                                                            _stmt_stack[-1].append(value_199)
                                                                            value_200 = _Cell(value_199)
                                                                            _stmt_stack[-1].append(value_200)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_201 = _Cell("")
                                                                                    _stmt_stack[-1].append(value_201)
                                                                                    value_202 = _Cell(1.0)
                                                                                    _stmt_stack[-1].append(value_202)
                                                                                    value_203 = _Cell("")
                                                                                    _stmt_stack[-1].append(value_203)
                                                                                    value_204 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_204)
                                                                                    value_205 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_205)
                                                                                    value_206 = local_t2p_l69446_bf7698eaee_9.get()
                                                                                    _stmt_stack[-1].append(value_206)
                                                                                    value_207 = _Cell(value_206)
                                                                                    _stmt_stack[-1].append(value_207)
                                                                                    def value_208(capture0):
                                                                                        def invoke(argument1, argument2, argument3, argument4):
                                                                                            return unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_dfa4e96ee2(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                                        def clone():
                                                                                            value_209 = capture0.get()
                                                                                            value_210 = _Cell(value_209)
                                                                                            return value_208(value_210)
                                                                                        return _Function(unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_dfa4e96ee2, invoke, clone, state._function_code(unit_1dc316610b36.fn____npm_cache_packages_40d85676dee7ae0556_dfa4e96ee2), (state, capture0,))
                                                                                    value_211 = _roots.keep(value_208(value_207))
                                                                                    value_212 = _Cell(value_211)
                                                                                    _stmt_stack[-1].append(value_212)
                                                                                    value_213 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_201, value_202, value_203, value_204, value_205, value_212)
                                                                                    _stmt_stack[-1].append(value_213)
                                                                                    value_214 = _Cell(value_213)
                                                                                    _stmt_stack[-1].append(value_214)
                                                                                    value_215 = _Cell("")
                                                                                    _stmt_stack[-1].append(value_215)
                                                                                    value_216 = _Cell(1.0)
                                                                                    _stmt_stack[-1].append(value_216)
                                                                                    value_217 = _Cell("")
                                                                                    _stmt_stack[-1].append(value_217)
                                                                                    value_218 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_218)
                                                                                    value_219 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_219)
                                                                                    value_220 = local_t2p_l69446_bf7698eaee_9.get()
                                                                                    _stmt_stack[-1].append(value_220)
                                                                                    value_221 = _Cell(value_220)
                                                                                    _stmt_stack[-1].append(value_221)
                                                                                    def value_222(capture0):
                                                                                        def invoke(argument1, argument2, argument3, argument4):
                                                                                            return unit_737c6804da56.fn____npm_cache_packages_40d85676dee7ae0556_a6425ebabd(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                                        def clone():
                                                                                            value_223 = capture0.get()
                                                                                            value_224 = _Cell(value_223)
                                                                                            return value_222(value_224)
                                                                                        return _Function(unit_737c6804da56.fn____npm_cache_packages_40d85676dee7ae0556_a6425ebabd, invoke, clone, state._function_code(unit_737c6804da56.fn____npm_cache_packages_40d85676dee7ae0556_a6425ebabd), (state, capture0,))
                                                                                    value_225 = _roots.keep(value_222(value_221))
                                                                                    value_226 = _Cell(value_225)
                                                                                    _stmt_stack[-1].append(value_226)
                                                                                    value_227 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, value_215, value_216, value_217, value_218, value_219, value_226)
                                                                                    _stmt_stack[-1].append(value_227)
                                                                                    value_228 = _Cell(value_227)
                                                                                    _stmt_stack[-1].append(value_228)
                                                                                    value_229 = _roots.keep(_Vector([value_214, value_228], 2))
                                                                                    local_t2p_l69459_53c4c97317_229 = _roots.bind(_Cell(value_229))
                                                                                value_231 = _roots.keep(local_t2p_l69459_53c4c97317_229)
                                                                                value_232 = value_231
                                                                            value_233 = _Cell(value_232)
                                                                            _stmt_stack[-1].append(value_233)
                                                                            value_234 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_194, value_197, value_200, value_233)
                                                                            _stmt_stack[-1].append(value_234)
                                                                            value_235 = value_234
                                                                        value_236 = _roots.keep(value_235)
                                                                    value_97 = value_236
                                                            value_237 = local_t2p_l69446_bf7698eaee_9.get()
                                                            _stmt_stack[-1].append(value_237)
                                                            value_238 = _Cell(value_237)
                                                            _stmt_stack[-1].append(value_238)
                                                            value_239 = _Cell("thenable")
                                                            _stmt_stack[-1].append(value_239)
                                                            value_240 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_238, value_239)
                                                            _stmt_stack[-1].append(value_240)
                                                            value_241 = _Cell(value_240)
                                                            _stmt_stack[-1].append(value_241)
                                                            value_242 = _Cell("status")
                                                            _stmt_stack[-1].append(value_242)
                                                            value_243 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_241, value_242)
                                                            _stmt_stack[-1].append(value_243)
                                                            value_244 = value_243
                                                        local_t2p_l69460_28add9fa74_244 = value_244
                                                        _roots.scopes[-1].append(local_t2p_l69460_28add9fa74_244)
                                                    try:
                                                        local_t2p_l69461_99a61588ae_245 = 2
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_247 = None
                                                        try:
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_249 = local_t2p_l69461_99a61588ae_245
                                                                    value_250 = value_249 == 2
                                                                    value_251 = value_250
                                                                    if value_250:
                                                                        value_252 = local_t2p_l69460_28add9fa74_244
                                                                        value_253 = _storage._copy_722c8d56560652(value_252, False)
                                                                        _stmt_stack[-1].append(value_253)
                                                                        value_254 = "fulfilled"
                                                                        value_255 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_254,))
                                                                        _stmt_stack[-1].append(value_255)
                                                                        value_256 = _storage._equal_722c8d56560652(value_253, value_255)
                                                                        value_251 = value_256
                                                                    if value_251:
                                                                        try:
                                                                            local_t2p_l69461_99a61588ae_245 = 0
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_257 = local_t2p_l69461_99a61588ae_245
                                                                    value_258 = value_257 == 2
                                                                    value_259 = value_258
                                                                    if value_258:
                                                                        value_260 = local_t2p_l69460_28add9fa74_244
                                                                        value_261 = _storage._copy_722c8d56560652(value_260, False)
                                                                        _stmt_stack[-1].append(value_261)
                                                                        value_262 = "rejected"
                                                                        value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_262,))
                                                                        _stmt_stack[-1].append(value_263)
                                                                        value_264 = _storage._equal_722c8d56560652(value_261, value_263)
                                                                        value_259 = value_264
                                                                    if value_259:
                                                                        try:
                                                                            local_t2p_l69461_99a61588ae_245 = 1
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_265 = local_t2p_l69461_99a61588ae_245
                                                                    value_266 = value_265 <= 0
                                                                    if value_266:
                                                                        with _roots.heap.statement_context:
                                                                            value_267 = local_t2p_l69446_bf7698eaee_9.get()
                                                                            _stmt_stack[-1].append(value_267)
                                                                            value_268 = _Cell(value_267)
                                                                            _stmt_stack[-1].append(value_268)
                                                                            value_269 = _Cell("thenable")
                                                                            _stmt_stack[-1].append(value_269)
                                                                            value_270 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_268, value_269)
                                                                            _stmt_stack[-1].append(value_270)
                                                                            value_271 = _Cell(value_270)
                                                                            _stmt_stack[-1].append(value_271)
                                                                            value_272 = _Cell("value")
                                                                            _stmt_stack[-1].append(value_272)
                                                                            value_273 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_271, value_272)
                                                                            _stmt_stack[-1].append(value_273)
                                                                            raise _Return(value_273)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_274 = local_t2p_l69461_99a61588ae_245
                                                                    value_275 = value_274 <= 1
                                                                    if value_275:
                                                                        with _roots.heap.statement_context:
                                                                            value_276 = local_t2p_l69446_bf7698eaee_9.get()
                                                                            _stmt_stack[-1].append(value_276)
                                                                            value_277 = _Cell(value_276)
                                                                            _stmt_stack[-1].append(value_277)
                                                                            value_278 = _Cell("thenable")
                                                                            _stmt_stack[-1].append(value_278)
                                                                            value_279 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_277, value_278)
                                                                            _stmt_stack[-1].append(value_279)
                                                                            value_280 = _Cell(value_279)
                                                                            _stmt_stack[-1].append(value_280)
                                                                            value_281 = _Cell("reason")
                                                                            _stmt_stack[-1].append(value_281)
                                                                            value_282 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_280, value_281)
                                                                            _stmt_stack[-1].append(value_282)
                                                                            raise _Thrown("_exception_722c8d56560652", value_282, True)
                                                                    else:
                                                                        pass
                                                            except _Thrown as value_248:
                                                                if value_248.type_key == "_exception_d38cf40447c443":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l69462_38ad7af7cd_282 = _roots.bind(_Cell(value_248.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_248:
                                                            value_247 = value_248
                                                        if not isinstance(value_247, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_247):
                                                                    pass
                                                            except BaseException as value_248:
                                                                value_247 = value_248
                                                        if value_247 is not None:
                                                            raise value_247
                                        value_76()
                                    else:
                                        pass
                            except _Thrown as value_32:
                                if value_32.type_key == "_exception_79a3dbb1437a0f":
                                    with _roots.heap.scope_context:
                                        local_t2p_l69463_e43db769b0_283 = _roots.bind(_Cell(value_32.value))
                                else:
                                    raise
                        except BaseException as value_32:
                            value_31 = value_32
                        if not isinstance(value_31, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_31):
                                    pass
                            except BaseException as value_32:
                                value_31 = value_32
                        if value_31 is not None:
                            raise value_31
            _stmt_stack.append([])
            try:
                value_285 = local_t2p_l69446_bf7698eaee_9.get()
                _stmt_stack[-1].append(value_285)
                value_286 = _Cell(value_285)
                _stmt_stack[-1].append(value_286)
                value_287 = _Cell("thenable")
                _stmt_stack[-1].append(value_287)
                value_288 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_286, value_287)
                _stmt_stack[-1].append(value_288)
                raise _Thrown("_exception_722c8d56560652", value_288, True)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_289)
                raise _Return(value_289)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_aa0cbd4d8f = False
def fn____npm_cache_packages_40d85676dee7ae0556_aa0cbd4d8f(state, local_t2p_l69609_9872b35d0d_0, local_t2p_l69610_bd02b3f5c1_1, local_t2p_l69611_3c93d33541_2, local_t2p_l69612_6826bb8ca3_3, local_t2p_l69613_beb37ec7fe_4, local_t2p_l69614_b29c3eff9a_5, local_t2p_l69615_0122042f81_6, local_t2p_l69616_4a92f63885_7):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_aa0cbd4d8f"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_aa0cbd4d8f, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_aa0cbd4d8f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_aa0cbd4d8f = True
    with state._heap.frame(state, (local_t2p_l69609_9872b35d0d_0, local_t2p_l69610_bd02b3f5c1_1, local_t2p_l69611_3c93d33541_2, local_t2p_l69612_6826bb8ca3_3, local_t2p_l69613_beb37ec7fe_4, local_t2p_l69614_b29c3eff9a_5, local_t2p_l69615_0122042f81_6, local_t2p_l69616_4a92f63885_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("child")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l69617_ed8466ee89_11 = value_11
                _roots.scopes[-1].append(local_t2p_l69617_ed8466ee89_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l69617_ed8466ee89_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l69617_ed8466ee89_11
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l69616_4a92f63885_7.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _storage._copy_722c8d56560652(value_20, False)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_19, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_24 = local_t2p_l69609_9872b35d0d_0.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("func")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l69618_74652f0946_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l69618_74652f0946_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l69618_74652f0946_27
                        value_30 = _storage._copy_722c8d56560652(value_29, False)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = "call"
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_31, value_34)
                        _stmt_stack[-1].append(value_35)
                        local_t2p_l69619_24cce6a8d8_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l69619_24cce6a8d8_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l69618_74652f0946_27
                        value_38 = _storage._copy_722c8d56560652(value_37, False)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l69619_24cce6a8d8_35
                        value_41 = _storage._copy_722c8d56560652(value_40, False)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_39, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l69620_9f70e167ba_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l69620_9f70e167ba_43)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = local_t2p_l69620_9f70e167ba_43
                    value_46 = _storage._copy_722c8d56560652(value_45, False)
                    _stmt_stack[-1].append(value_46)
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = local_t2p_l69618_74652f0946_27
                    value_49 = _storage._copy_722c8d56560652(value_48, False)
                    _stmt_stack[-1].append(value_49)
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = local_t2p_l69619_24cce6a8d8_35
                    value_52 = _storage._copy_722c8d56560652(value_51, False)
                    _stmt_stack[-1].append(value_52)
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_54 = local_t2p_l69610_bd02b3f5c1_1.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell("context")
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_55, value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l69617_ed8466ee89_11
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell("child")
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_60, value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_64 = local_t2p_l69611_3c93d33541_2.get()
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell("count")
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_65, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_68)
                                    _stmt_stack[-1].append(value_69)
                                    local_t2p_l69621_22da423451_69 = value_69
                                    _roots.scopes[-1].append(local_t2p_l69621_22da423451_69)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_71 = local_t2p_l69621_22da423451_69
                                    value_72 = _storage._copy_722c8d56560652(value_71, False)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_73, value_74)
                                    _stmt_stack[-1].append(value_75)
                                    local_t2p_l69622_01c5562a1d_75 = value_75
                                    _roots.scopes[-1].append(local_t2p_l69622_01c5562a1d_75)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_77 = local_t2p_l69611_3c93d33541_2.get()
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = local_t2p_l69622_01c5562a1d_75
                                    value_80 = _storage._copy_722c8d56560652(value_79, False)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_78, value_81)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_83 = local_t2p_l69621_22da423451_69
                                value_84 = _storage._copy_722c8d56560652(value_83, False)
                                _stmt_stack[-1].append(value_84)
                                value_85 = value_84
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _roots.keep(_Vector([value_58, value_63, value_86], 3))
                            local_t2p_l69623_4789e7e2b7_87 = _roots.bind(_Cell(value_87))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_89 = _roots.keep(local_t2p_l69623_4789e7e2b7_87)
                        value_90 = value_89
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_47, value_50, value_53, value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = value_92
                _roots.operands[0].append(value_93)
                return value_93
            except (_Return, _Thrown) as _stmt_error:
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
                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_94)
                return value_94
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_5317827067 = False
def fn____npm_cache_packages_40d85676dee7ae0556_5317827067(state, local_t2p_l69843_14a94103c0_0, local_t2p_l69844_d9a5b72f43_1, local_t2p_l69845_893a66463a_2, local_t2p_l69846_ed31b997c5_3, local_t2p_l69847_921b6bed2c_4, local_t2p_l69848_af1dcc4a34_5):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_5317827067"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_5317827067, unit_51fda80c043a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_5317827067:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_5317827067 = True
    with state._heap.frame(state, (local_t2p_l69843_14a94103c0_0, local_t2p_l69844_d9a5b72f43_1, local_t2p_l69845_893a66463a_2, local_t2p_l69846_ed31b997c5_3, local_t2p_l69847_921b6bed2c_4, local_t2p_l69848_af1dcc4a34_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("partialState")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l69849_30179e3e56_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l69849_30179e3e56_9.get()
                _stmt_stack[-1].append(value_11)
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
                value_16 = _Cell("callback")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l69850_80dd6ee975_18 = value_18
                _roots.scopes[-1].append(local_t2p_l69850_80dd6ee975_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l69850_80dd6ee975_18
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l69849_30179e3e56_9.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l69847_921b6bed2c_4.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _storage._copy_722c8d56560652(value_27, False)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_26, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l69850_80dd6ee975_18
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l69848_af1dcc4a34_5.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _storage._copy_722c8d56560652(value_33, False)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_32, value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_37 = "object"
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l69849_30179e3e56_9.get()
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell("partialState")
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_41, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_44)
                        value_46 = value_45
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_39, value_48)
                        value_50 = not (value_49)
                        value_51 = value_50
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l69851_6681952c55_52 = _roots.bind(_Cell(value_52))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_54 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_54:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_55 = local_t2p_l69851_6681952c55_52.get()
                                    _stmt_stack[-1].append(value_55)
                                    value_56 = _storage._copy_722c8d56560652(value_55, False)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_57)
                                    if value_58:
                                        def value_59():
                                            with _roots.heap.statement_context:
                                                value_60 = "function"
                                                value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = _Cell(value_61)
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = local_t2p_l69849_30179e3e56_9.get()
                                                _stmt_stack[-1].append(value_63)
                                                value_64 = _Cell(value_63)
                                                _stmt_stack[-1].append(value_64)
                                                value_65 = _Cell("partialState")
                                                _stmt_stack[-1].append(value_65)
                                                value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_64, value_65)
                                                _stmt_stack[-1].append(value_66)
                                                value_67 = _Cell(value_66)
                                                _stmt_stack[-1].append(value_67)
                                                value_68 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_67)
                                                value_69 = value_68
                                                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                                                _stmt_stack[-1].append(value_70)
                                                value_71 = _Cell(value_70)
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_62, value_71)
                                                value_73 = not (value_72)
                                                value_74 = value_73
                                                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
                                                _stmt_stack[-1].append(value_75)
                                                local_t2p_l69851_6681952c55_52.value = _storage._store_722c8d56560652(local_t2p_l69851_6681952c55_52.value, value_75)
                                        value_59()
                                    else:
                                        def value_76():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_76()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_77 = local_t2p_l69851_6681952c55_52.get()
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _storage._copy_722c8d56560652(value_77, False)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_79)
                                    if value_80:
                                        def value_81():
                                            with _roots.heap.statement_context:
                                                value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                _stmt_stack[-1].append(value_82)
                                                value_83 = _Cell(value_82)
                                                _stmt_stack[-1].append(value_83)
                                                value_84 = local_t2p_l69849_30179e3e56_9.get()
                                                _stmt_stack[-1].append(value_84)
                                                value_85 = _Cell(value_84)
                                                _stmt_stack[-1].append(value_85)
                                                value_86 = _Cell("partialState")
                                                _stmt_stack[-1].append(value_86)
                                                value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_85, value_86)
                                                _stmt_stack[-1].append(value_87)
                                                value_88 = _Cell(value_87)
                                                _stmt_stack[-1].append(value_88)
                                                value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_83, value_88)
                                                value_90 = not (value_89)
                                                value_91 = value_90
                                                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_91,))
                                                _stmt_stack[-1].append(value_92)
                                                local_t2p_l69851_6681952c55_52.value = _storage._store_722c8d56560652(local_t2p_l69851_6681952c55_52.value, value_92)
                                        value_81()
                                    else:
                                        def value_93():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_93()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                    value_94 = local_t2p_l69851_6681952c55_52.get()
                    _stmt_stack[-1].append(value_94)
                    value_95 = _storage._copy_722c8d56560652(value_94, False)
                    _stmt_stack[-1].append(value_95)
                    value_96 = value_95
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_97)
                if value_98:
                    _stmt_stack.append([])
                    try:
                        value_99 = _Cell("Error")
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(True)
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_99, value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        with _roots.heap.scope_context:
                            try:
                                value_105 = "takes an object of state variables to update or a function which returns an object of state variables."
                                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                                value_107 = _Cell(value_106)
                                value_108 = _Vector([value_107], 1)
                                local_t2p_l69852_f7cf2099c7_108 = _roots.bind(_Cell(value_108))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_110 = _roots.keep(local_t2p_l69852_f7cf2099c7_108)
                            value_111 = value_110
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell("Error")
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(True)
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_102, value_104, value_112, value_113, value_114)
                        _stmt_stack[-1].append(value_115)
                        raise _Thrown("_exception_722c8d56560652", value_115, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_116 = local_t2p_l69846_ed31b997c5_3.get()
                        _stmt_stack[-1].append(value_116)
                        value_117 = _storage._copy_722c8d56560652(value_116, False)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell("updater")
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_118, value_119)
                        _stmt_stack[-1].append(value_120)
                        local_t2p_l69853_661fb8e453_120 = value_120
                        _roots.scopes[-1].append(local_t2p_l69853_661fb8e453_120)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_122 = local_t2p_l69853_661fb8e453_120
                        value_123 = _storage._copy_722c8d56560652(value_122, False)
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = "enqueueSetState"
                        value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_124, value_127)
                        _stmt_stack[-1].append(value_128)
                        local_t2p_l69854_42a70db600_128 = value_128
                        _roots.scopes[-1].append(local_t2p_l69854_42a70db600_128)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_130 = local_t2p_l69853_661fb8e453_120
                        value_131 = _storage._copy_722c8d56560652(value_130, False)
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = local_t2p_l69854_42a70db600_128
                        value_134 = _storage._copy_722c8d56560652(value_133, False)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_132, value_135)
                        _stmt_stack[-1].append(value_136)
                        local_t2p_l69855_9c79a8be04_136 = value_136
                        _roots.scopes[-1].append(local_t2p_l69855_9c79a8be04_136)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_138 = local_t2p_l69855_9c79a8be04_136
                    value_139 = _storage._copy_722c8d56560652(value_138, False)
                    _stmt_stack[-1].append(value_139)
                    value_140 = _Cell(value_139)
                    _stmt_stack[-1].append(value_140)
                    value_141 = local_t2p_l69853_661fb8e453_120
                    value_142 = _storage._copy_722c8d56560652(value_141, False)
                    _stmt_stack[-1].append(value_142)
                    value_143 = _Cell(value_142)
                    _stmt_stack[-1].append(value_143)
                    value_144 = local_t2p_l69854_42a70db600_128
                    value_145 = _storage._copy_722c8d56560652(value_144, False)
                    _stmt_stack[-1].append(value_145)
                    value_146 = _Cell(value_145)
                    _stmt_stack[-1].append(value_146)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_147 = local_t2p_l69846_ed31b997c5_3.get()
                            _stmt_stack[-1].append(value_147)
                            value_148 = _storage._copy_722c8d56560652(value_147, False)
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = local_t2p_l69849_30179e3e56_9.get()
                            _stmt_stack[-1].append(value_150)
                            value_151 = _Cell(value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = _Cell("partialState")
                            _stmt_stack[-1].append(value_152)
                            value_153 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_151, value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = _Cell(value_153)
                            _stmt_stack[-1].append(value_154)
                            value_155 = local_t2p_l69850_80dd6ee975_18
                            value_156 = _Cell(value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = _Cell("callback")
                            _stmt_stack[-1].append(value_157)
                            value_158 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_156, value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = _Cell(value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = "setState"
                            value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = _roots.keep(_Vector([value_149, value_154, value_159, value_162], 4))
                            local_t2p_l69856_5ff9c2f315_163 = _roots.bind(_Cell(value_163))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_165 = _roots.keep(local_t2p_l69856_5ff9c2f315_163)
                        value_166 = value_165
                    value_167 = _Cell(value_166)
                    _stmt_stack[-1].append(value_167)
                    value_168 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_140, value_143, value_146, value_167)
                    _stmt_stack[-1].append(value_168)
                    value_169 = value_168
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_170)
                raise _Return(value_170)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_e2a3868402 = False
def fn____npm_cache_packages_40d85676dee7ae0556_e2a3868402(state, local_t2p_l69875_a919ad2e46_0, local_t2p_l69876_584e2c6f9f_1, local_t2p_l69877_d2c7f3559f_2, local_t2p_l69878_e2b9587543_3, local_t2p_l69879_68c91ce2f2_4):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_e2a3868402"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_e2a3868402, unit_232313f05355, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_e2a3868402:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_e2a3868402 = True
    with state._heap.frame(state, (local_t2p_l69875_a919ad2e46_0, local_t2p_l69876_584e2c6f9f_1, local_t2p_l69877_d2c7f3559f_2, local_t2p_l69878_e2b9587543_3, local_t2p_l69879_68c91ce2f2_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("error")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l69880_772a757630_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l69880_772a757630_8.get()
                _stmt_stack[-1].append(value_10)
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
                value_15 = _Cell("event")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l69881_c70f522320_17 = value_17
                _roots.scopes[-1].append(local_t2p_l69881_c70f522320_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l69881_c70f522320_17
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l69880_772a757630_8.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l69879_68c91ce2f2_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _storage._copy_722c8d56560652(value_26, False)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_25, value_28)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_30 = "object"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell("window")
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(True)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__e49f88207d(state, value_33, value_34)
                        value_36 = value_35
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_32, value_38)
                        value_40 = value_39
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_40,))
                        _stmt_stack[-1].append(value_41)
                        local_t2p_l69882_934faad0f7_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l69882_934faad0f7_41)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = local_t2p_l69882_934faad0f7_41
                    value_44 = _storage._copy_722c8d56560652(value_43, False)
                    _stmt_stack[-1].append(value_44)
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_45)
                    if value_46:
                        value_48 = "function"
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell("window")
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(True)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_51, value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell("ErrorEvent")
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_54, value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_57)
                        value_59 = value_58
                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_50, value_61)
                        value_63 = value_62
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_63,))
                        _stmt_stack[-1].append(value_64)
                        value_47 = value_64
                    else:
                        value_65 = local_t2p_l69882_934faad0f7_41
                        value_66 = _storage._copy_722c8d56560652(value_65, False)
                        _stmt_stack[-1].append(value_66)
                        value_47 = value_66
                    value_67 = _roots.keep(value_47)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_68)
                if value_69:
                    with _roots.heap.statement_context:
                        value_70 = local_t2p_l69881_c70f522320_17
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell("window")
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(True)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_72, value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell("ErrorEvent")
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_75, value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                value_79 = "error"
                                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_82 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
                                        _stmt_stack[-1].append(value_82)
                                        local_t2p_l69883_184b5251a1_82 = value_82
                                        _roots.scopes[-1].append(local_t2p_l69883_184b5251a1_82)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_84 = local_t2p_l69883_184b5251a1_82
                                        value_85 = _storage._copy_722c8d56560652(value_84, False)
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = _Cell(value_85)
                                        _stmt_stack[-1].append(value_86)
                                        value_87 = _Cell("bubbles")
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = 0.0
                                        value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_88,))
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = _Cell(value_89)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_90)
                                        value_92 = not (value_91)
                                        value_93 = value_92
                                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_93,))
                                        _stmt_stack[-1].append(value_94)
                                        value_95 = _Cell(value_94)
                                        _stmt_stack[-1].append(value_95)
                                        value_96 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_86, value_87, value_95)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_97 = local_t2p_l69883_184b5251a1_82
                                        value_98 = _storage._copy_722c8d56560652(value_97, False)
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = _Cell(value_98)
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = _Cell("cancelable")
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = 0.0
                                        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_101,))
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = _Cell(value_102)
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_103)
                                        value_105 = not (value_104)
                                        value_106 = value_105
                                        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_106,))
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = _Cell(value_107)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_99, value_100, value_108)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_110 = local_t2p_l69883_184b5251a1_82
                                        value_111 = _storage._copy_722c8d56560652(value_110, False)
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = _Cell(value_111)
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = _Cell("message")
                                        _stmt_stack[-1].append(value_113)
                                        def value_114():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_115 = "object"
                                                    value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                                                    _stmt_stack[-1].append(value_116)
                                                    value_117 = _Cell(value_116)
                                                    _stmt_stack[-1].append(value_117)
                                                    value_118 = local_t2p_l69880_772a757630_8.get()
                                                    _stmt_stack[-1].append(value_118)
                                                    value_119 = _Cell(value_118)
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = _Cell("error")
                                                    _stmt_stack[-1].append(value_120)
                                                    value_121 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_119, value_120)
                                                    _stmt_stack[-1].append(value_121)
                                                    value_122 = _Cell(value_121)
                                                    _stmt_stack[-1].append(value_122)
                                                    value_123 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_122)
                                                    value_124 = value_123
                                                    value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
                                                    _stmt_stack[-1].append(value_125)
                                                    value_126 = _Cell(value_125)
                                                    _stmt_stack[-1].append(value_126)
                                                    value_127 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_117, value_126)
                                                    value_128 = value_127
                                                    value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_128,))
                                                    _stmt_stack[-1].append(value_129)
                                                    local_t2p_l69884_8fe3ed0b3f_129 = _roots.bind(_Cell(value_129))
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                            value_131 = True
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_131:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_132 = local_t2p_l69884_8fe3ed0b3f_129.get()
                                                                _stmt_stack[-1].append(value_132)
                                                                value_133 = _storage._copy_722c8d56560652(value_132, False)
                                                                _stmt_stack[-1].append(value_133)
                                                                value_134 = _Cell(value_133)
                                                                _stmt_stack[-1].append(value_134)
                                                                value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_134)
                                                                if value_135:
                                                                    with _roots.heap.statement_context:
                                                                        value_136 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                        _stmt_stack[-1].append(value_136)
                                                                        value_137 = _Cell(value_136)
                                                                        _stmt_stack[-1].append(value_137)
                                                                        value_138 = local_t2p_l69880_772a757630_8.get()
                                                                        _stmt_stack[-1].append(value_138)
                                                                        value_139 = _Cell(value_138)
                                                                        _stmt_stack[-1].append(value_139)
                                                                        value_140 = _Cell("error")
                                                                        _stmt_stack[-1].append(value_140)
                                                                        value_141 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_139, value_140)
                                                                        _stmt_stack[-1].append(value_141)
                                                                        value_142 = _Cell(value_141)
                                                                        _stmt_stack[-1].append(value_142)
                                                                        value_143 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_137, value_142)
                                                                        value_144 = not (value_143)
                                                                        value_145 = value_144
                                                                        value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_145,))
                                                                        _stmt_stack[-1].append(value_146)
                                                                        local_t2p_l69884_8fe3ed0b3f_129.value = _storage._store_722c8d56560652(local_t2p_l69884_8fe3ed0b3f_129.value, value_146)
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
                                                            with _roots.heap.statement_context:
                                                                value_147 = local_t2p_l69884_8fe3ed0b3f_129.get()
                                                                _stmt_stack[-1].append(value_147)
                                                                value_148 = _storage._copy_722c8d56560652(value_147, False)
                                                                _stmt_stack[-1].append(value_148)
                                                                value_149 = _Cell(value_148)
                                                                _stmt_stack[-1].append(value_149)
                                                                value_150 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_149)
                                                                if value_150:
                                                                    with _roots.heap.statement_context:
                                                                        value_151 = "string"
                                                                        value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
                                                                        _stmt_stack[-1].append(value_152)
                                                                        value_153 = _Cell(value_152)
                                                                        _stmt_stack[-1].append(value_153)
                                                                        value_154 = local_t2p_l69880_772a757630_8.get()
                                                                        _stmt_stack[-1].append(value_154)
                                                                        value_155 = _Cell(value_154)
                                                                        _stmt_stack[-1].append(value_155)
                                                                        value_156 = _Cell("error")
                                                                        _stmt_stack[-1].append(value_156)
                                                                        value_157 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_155, value_156)
                                                                        _stmt_stack[-1].append(value_157)
                                                                        value_158 = _Cell(value_157)
                                                                        _stmt_stack[-1].append(value_158)
                                                                        value_159 = _Cell("message")
                                                                        _stmt_stack[-1].append(value_159)
                                                                        value_160 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_158, value_159)
                                                                        _stmt_stack[-1].append(value_160)
                                                                        value_161 = _Cell(value_160)
                                                                        _stmt_stack[-1].append(value_161)
                                                                        value_162 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_161)
                                                                        value_163 = value_162
                                                                        value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
                                                                        _stmt_stack[-1].append(value_164)
                                                                        value_165 = _Cell(value_164)
                                                                        _stmt_stack[-1].append(value_165)
                                                                        value_166 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_153, value_165)
                                                                        value_167 = value_166
                                                                        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_167,))
                                                                        _stmt_stack[-1].append(value_168)
                                                                        local_t2p_l69884_8fe3ed0b3f_129.value = _storage._store_722c8d56560652(local_t2p_l69884_8fe3ed0b3f_129.value, value_168)
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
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
                                                value_169 = local_t2p_l69884_8fe3ed0b3f_129.get()
                                                _stmt_stack[-1].append(value_169)
                                                value_170 = _storage._copy_722c8d56560652(value_169, False)
                                                _stmt_stack[-1].append(value_170)
                                                value_171 = value_170
                                            return value_171
                                        value_172 = _roots.keep(value_114())
                                        value_173 = _Cell(value_172)
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_173)
                                        if value_174:
                                            value_176 = _Cell("String")
                                            _stmt_stack[-1].append(value_176)
                                            value_177 = _Cell(True)
                                            _stmt_stack[-1].append(value_177)
                                            value_178 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_176, value_177)
                                            _stmt_stack[-1].append(value_178)
                                            value_179 = _Cell(value_178)
                                            _stmt_stack[-1].append(value_179)
                                            value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_180)
                                            value_181 = _Cell(value_180)
                                            _stmt_stack[-1].append(value_181)
                                            def value_182():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_183 = local_t2p_l69880_772a757630_8.get()
                                                        _stmt_stack[-1].append(value_183)
                                                        value_184 = _Cell(value_183)
                                                        _stmt_stack[-1].append(value_184)
                                                        value_185 = _Cell("error")
                                                        _stmt_stack[-1].append(value_185)
                                                        value_186 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_184, value_185)
                                                        _stmt_stack[-1].append(value_186)
                                                        value_187 = _Cell(value_186)
                                                        _stmt_stack[-1].append(value_187)
                                                        value_188 = _Cell("message")
                                                        _stmt_stack[-1].append(value_188)
                                                        value_189 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_187, value_188)
                                                        _stmt_stack[-1].append(value_189)
                                                        value_190 = _Cell(value_189)
                                                        _stmt_stack[-1].append(value_190)
                                                        value_191 = _roots.keep(_Vector([value_190], 1))
                                                        local_t2p_l69885_9387d7ec8e_191 = _roots.bind(_Cell(value_191))
                                                    value_193 = _roots.keep(local_t2p_l69885_9387d7ec8e_191)
                                                    value_194 = value_193
                                                return value_194
                                            value_195 = _roots.keep(value_182())
                                            value_196 = _Cell(value_195)
                                            _stmt_stack[-1].append(value_196)
                                            value_197 = _Cell("String")
                                            _stmt_stack[-1].append(value_197)
                                            value_198 = _Cell(True)
                                            _stmt_stack[-1].append(value_198)
                                            value_199 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_179, value_181, value_196, value_197, value_198)
                                            _stmt_stack[-1].append(value_199)
                                            value_175 = value_199
                                        else:
                                            value_200 = _Cell("String")
                                            _stmt_stack[-1].append(value_200)
                                            value_201 = _Cell(True)
                                            _stmt_stack[-1].append(value_201)
                                            value_202 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_200, value_201)
                                            _stmt_stack[-1].append(value_202)
                                            value_203 = _Cell(value_202)
                                            _stmt_stack[-1].append(value_203)
                                            value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_204)
                                            value_205 = _Cell(value_204)
                                            _stmt_stack[-1].append(value_205)
                                            def value_206():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_207 = local_t2p_l69880_772a757630_8.get()
                                                        _stmt_stack[-1].append(value_207)
                                                        value_208 = _Cell(value_207)
                                                        _stmt_stack[-1].append(value_208)
                                                        value_209 = _Cell("error")
                                                        _stmt_stack[-1].append(value_209)
                                                        value_210 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_208, value_209)
                                                        _stmt_stack[-1].append(value_210)
                                                        value_211 = _Cell(value_210)
                                                        _stmt_stack[-1].append(value_211)
                                                        value_212 = _roots.keep(_Vector([value_211], 1))
                                                        local_t2p_l69886_a4e2a36edb_212 = _roots.bind(_Cell(value_212))
                                                    value_214 = _roots.keep(local_t2p_l69886_a4e2a36edb_212)
                                                    value_215 = value_214
                                                return value_215
                                            value_216 = _roots.keep(value_206())
                                            value_217 = _Cell(value_216)
                                            _stmt_stack[-1].append(value_217)
                                            value_218 = _Cell("String")
                                            _stmt_stack[-1].append(value_218)
                                            value_219 = _Cell(True)
                                            _stmt_stack[-1].append(value_219)
                                            value_220 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_203, value_205, value_217, value_218, value_219)
                                            _stmt_stack[-1].append(value_220)
                                            value_175 = value_220
                                        value_221 = _Cell(value_175)
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_112, value_113, value_221)
                                    _stmt_stack.append([])
                                    try:
                                        value_223 = local_t2p_l69883_184b5251a1_82
                                        value_224 = _storage._copy_722c8d56560652(value_223, False)
                                        _stmt_stack[-1].append(value_224)
                                        value_225 = _Cell(value_224)
                                        _stmt_stack[-1].append(value_225)
                                        value_226 = _Cell("error")
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = local_t2p_l69880_772a757630_8.get()
                                        _stmt_stack[-1].append(value_227)
                                        value_228 = _Cell(value_227)
                                        _stmt_stack[-1].append(value_228)
                                        value_229 = _Cell("error")
                                        _stmt_stack[-1].append(value_229)
                                        value_230 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_228, value_229)
                                        _stmt_stack[-1].append(value_230)
                                        value_231 = _Cell(value_230)
                                        _stmt_stack[-1].append(value_231)
                                        value_232 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_225, value_226, value_231)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_233 = local_t2p_l69883_184b5251a1_82
                                    value_234 = _storage._copy_722c8d56560652(value_233, False)
                                    _stmt_stack[-1].append(value_234)
                                    value_235 = value_234
                                value_236 = _Cell(value_235)
                                _stmt_stack[-1].append(value_236)
                                value_237 = _roots.keep(_Vector([value_81, value_236], 2))
                                local_t2p_l69887_a53e26ddea_237 = _roots.bind(_Cell(value_237))
                            value_239 = _roots.keep(local_t2p_l69887_a53e26ddea_237)
                            value_240 = value_239
                        value_241 = _Cell(value_240)
                        _stmt_stack[-1].append(value_241)
                        value_242 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_78, value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = _Cell(value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_71, value_243)
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_245 = _Cell("window")
                                _stmt_stack[-1].append(value_245)
                                value_246 = _Cell(True)
                                _stmt_stack[-1].append(value_246)
                                value_247 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_245, value_246)
                                _stmt_stack[-1].append(value_247)
                                local_t2p_l69888_c19bb663f6_247 = value_247
                                _roots.scopes[-1].append(local_t2p_l69888_c19bb663f6_247)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_249 = local_t2p_l69888_c19bb663f6_247
                                value_250 = _storage._copy_722c8d56560652(value_249, False)
                                _stmt_stack[-1].append(value_250)
                                value_251 = _Cell(value_250)
                                _stmt_stack[-1].append(value_251)
                                value_252 = "dispatchEvent"
                                value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_252,))
                                _stmt_stack[-1].append(value_253)
                                value_254 = _Cell(value_253)
                                _stmt_stack[-1].append(value_254)
                                value_255 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_251, value_254)
                                _stmt_stack[-1].append(value_255)
                                local_t2p_l69889_98ce02adc7_255 = value_255
                                _roots.scopes[-1].append(local_t2p_l69889_98ce02adc7_255)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_257 = local_t2p_l69888_c19bb663f6_247
                                value_258 = _storage._copy_722c8d56560652(value_257, False)
                                _stmt_stack[-1].append(value_258)
                                value_259 = _Cell(value_258)
                                _stmt_stack[-1].append(value_259)
                                value_260 = local_t2p_l69889_98ce02adc7_255
                                value_261 = _storage._copy_722c8d56560652(value_260, False)
                                _stmt_stack[-1].append(value_261)
                                value_262 = _Cell(value_261)
                                _stmt_stack[-1].append(value_262)
                                value_263 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_259, value_262)
                                _stmt_stack[-1].append(value_263)
                                local_t2p_l69890_71ea7c81f4_263 = value_263
                                _roots.scopes[-1].append(local_t2p_l69890_71ea7c81f4_263)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_265 = local_t2p_l69890_71ea7c81f4_263
                            value_266 = _storage._copy_722c8d56560652(value_265, False)
                            _stmt_stack[-1].append(value_266)
                            value_267 = _Cell(value_266)
                            _stmt_stack[-1].append(value_267)
                            value_268 = local_t2p_l69888_c19bb663f6_247
                            value_269 = _storage._copy_722c8d56560652(value_268, False)
                            _stmt_stack[-1].append(value_269)
                            value_270 = _Cell(value_269)
                            _stmt_stack[-1].append(value_270)
                            value_271 = local_t2p_l69889_98ce02adc7_255
                            value_272 = _storage._copy_722c8d56560652(value_271, False)
                            _stmt_stack[-1].append(value_272)
                            value_273 = _Cell(value_272)
                            _stmt_stack[-1].append(value_273)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_274 = local_t2p_l69881_c70f522320_17
                                    value_275 = _Cell(value_274)
                                    _stmt_stack[-1].append(value_275)
                                    value_276 = _Cell("event")
                                    _stmt_stack[-1].append(value_276)
                                    value_277 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_275, value_276)
                                    _stmt_stack[-1].append(value_277)
                                    value_278 = _Cell(value_277)
                                    _stmt_stack[-1].append(value_278)
                                    value_279 = _roots.keep(_Vector([value_278], 1))
                                    local_t2p_l69891_5d46be97a4_279 = _roots.bind(_Cell(value_279))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_281 = _roots.keep(local_t2p_l69891_5d46be97a4_279)
                                value_282 = value_281
                            value_283 = _Cell(value_282)
                            _stmt_stack[-1].append(value_283)
                            value_284 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_267, value_270, value_273, value_283)
                            _stmt_stack[-1].append(value_284)
                            value_285 = value_284
                        value_286 = _Cell(value_285)
                        _stmt_stack[-1].append(value_286)
                        value_287 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_286)
                        value_288 = not (value_287)
                        value_289 = value_288
                        value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_289,))
                        _stmt_stack[-1].append(value_290)
                        value_291 = _Cell(value_290)
                        _stmt_stack[-1].append(value_291)
                        value_292 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_291)
                        if value_292:
                            try:
                                value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _roots.operands[0].append(value_293)
                                return value_293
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
                else:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_294 = "object"
                                value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_294,))
                                _stmt_stack[-1].append(value_295)
                                value_296 = _Cell(value_295)
                                _stmt_stack[-1].append(value_296)
                                value_297 = _Cell("process")
                                _stmt_stack[-1].append(value_297)
                                value_298 = _Cell(True)
                                _stmt_stack[-1].append(value_298)
                                value_299 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__e49f88207d(state, value_297, value_298)
                                value_300 = value_299
                                value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_300,))
                                _stmt_stack[-1].append(value_301)
                                value_302 = _Cell(value_301)
                                _stmt_stack[-1].append(value_302)
                                value_303 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_296, value_302)
                                value_304 = value_303
                                value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_304,))
                                _stmt_stack[-1].append(value_305)
                                local_t2p_l69892_c7dca576c2_305 = value_305
                                _roots.scopes[-1].append(local_t2p_l69892_c7dca576c2_305)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_307 = local_t2p_l69892_c7dca576c2_305
                            value_308 = _storage._copy_722c8d56560652(value_307, False)
                            _stmt_stack[-1].append(value_308)
                            value_309 = _Cell(value_308)
                            _stmt_stack[-1].append(value_309)
                            value_310 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_309)
                            if value_310:
                                value_312 = "function"
                                value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_312,))
                                _stmt_stack[-1].append(value_313)
                                value_314 = _Cell(value_313)
                                _stmt_stack[-1].append(value_314)
                                value_315 = _Cell("process")
                                _stmt_stack[-1].append(value_315)
                                value_316 = _Cell(True)
                                _stmt_stack[-1].append(value_316)
                                value_317 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_315, value_316)
                                _stmt_stack[-1].append(value_317)
                                value_318 = _Cell(value_317)
                                _stmt_stack[-1].append(value_318)
                                value_319 = _Cell("emit")
                                _stmt_stack[-1].append(value_319)
                                value_320 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_318, value_319)
                                _stmt_stack[-1].append(value_320)
                                value_321 = _Cell(value_320)
                                _stmt_stack[-1].append(value_321)
                                value_322 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_321)
                                value_323 = value_322
                                value_324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_323,))
                                _stmt_stack[-1].append(value_324)
                                value_325 = _Cell(value_324)
                                _stmt_stack[-1].append(value_325)
                                value_326 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_314, value_325)
                                value_327 = value_326
                                value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_327,))
                                _stmt_stack[-1].append(value_328)
                                value_311 = value_328
                            else:
                                value_329 = local_t2p_l69892_c7dca576c2_305
                                value_330 = _storage._copy_722c8d56560652(value_329, False)
                                _stmt_stack[-1].append(value_330)
                                value_311 = value_330
                            value_331 = _roots.keep(value_311)
                        value_332 = _Cell(value_331)
                        _stmt_stack[-1].append(value_332)
                        value_333 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_332)
                        if value_333:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_334 = _Cell("process")
                                        _stmt_stack[-1].append(value_334)
                                        value_335 = _Cell(True)
                                        _stmt_stack[-1].append(value_335)
                                        value_336 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_334, value_335)
                                        _stmt_stack[-1].append(value_336)
                                        local_t2p_l69893_f1cfaffdac_336 = value_336
                                        _roots.scopes[-1].append(local_t2p_l69893_f1cfaffdac_336)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_338 = local_t2p_l69893_f1cfaffdac_336
                                        value_339 = _storage._copy_722c8d56560652(value_338, False)
                                        _stmt_stack[-1].append(value_339)
                                        value_340 = _Cell(value_339)
                                        _stmt_stack[-1].append(value_340)
                                        value_341 = "emit"
                                        value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_341,))
                                        _stmt_stack[-1].append(value_342)
                                        value_343 = _Cell(value_342)
                                        _stmt_stack[-1].append(value_343)
                                        value_344 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_340, value_343)
                                        _stmt_stack[-1].append(value_344)
                                        local_t2p_l69894_e08bcd271c_344 = value_344
                                        _roots.scopes[-1].append(local_t2p_l69894_e08bcd271c_344)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_346 = local_t2p_l69893_f1cfaffdac_336
                                        value_347 = _storage._copy_722c8d56560652(value_346, False)
                                        _stmt_stack[-1].append(value_347)
                                        value_348 = _Cell(value_347)
                                        _stmt_stack[-1].append(value_348)
                                        value_349 = local_t2p_l69894_e08bcd271c_344
                                        value_350 = _storage._copy_722c8d56560652(value_349, False)
                                        _stmt_stack[-1].append(value_350)
                                        value_351 = _Cell(value_350)
                                        _stmt_stack[-1].append(value_351)
                                        value_352 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_348, value_351)
                                        _stmt_stack[-1].append(value_352)
                                        local_t2p_l69895_8f42bc9004_352 = value_352
                                        _roots.scopes[-1].append(local_t2p_l69895_8f42bc9004_352)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_354 = local_t2p_l69895_8f42bc9004_352
                                    value_355 = _storage._copy_722c8d56560652(value_354, False)
                                    _stmt_stack[-1].append(value_355)
                                    value_356 = _Cell(value_355)
                                    _stmt_stack[-1].append(value_356)
                                    value_357 = local_t2p_l69893_f1cfaffdac_336
                                    value_358 = _storage._copy_722c8d56560652(value_357, False)
                                    _stmt_stack[-1].append(value_358)
                                    value_359 = _Cell(value_358)
                                    _stmt_stack[-1].append(value_359)
                                    value_360 = local_t2p_l69894_e08bcd271c_344
                                    value_361 = _storage._copy_722c8d56560652(value_360, False)
                                    _stmt_stack[-1].append(value_361)
                                    value_362 = _Cell(value_361)
                                    _stmt_stack[-1].append(value_362)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_363 = "uncaughtException"
                                            value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_363,))
                                            _stmt_stack[-1].append(value_364)
                                            value_365 = _Cell(value_364)
                                            _stmt_stack[-1].append(value_365)
                                            value_366 = local_t2p_l69880_772a757630_8.get()
                                            _stmt_stack[-1].append(value_366)
                                            value_367 = _Cell(value_366)
                                            _stmt_stack[-1].append(value_367)
                                            value_368 = _Cell("error")
                                            _stmt_stack[-1].append(value_368)
                                            value_369 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_367, value_368)
                                            _stmt_stack[-1].append(value_369)
                                            value_370 = _Cell(value_369)
                                            _stmt_stack[-1].append(value_370)
                                            value_371 = _roots.keep(_Vector([value_365, value_370], 2))
                                            local_t2p_l69896_607161881e_371 = _roots.bind(_Cell(value_371))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_373 = _roots.keep(local_t2p_l69896_607161881e_371)
                                        value_374 = value_373
                                    value_375 = _Cell(value_374)
                                    _stmt_stack[-1].append(value_375)
                                    value_376 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_356, value_359, value_362, value_375)
                                    _stmt_stack[-1].append(value_376)
                                    value_377 = value_376
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _roots.operands[0].append(value_378)
                                return value_378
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
                    _stmt_stack.append([])
                    try:
                        value_379 = _Cell("console")
                        _stmt_stack[-1].append(value_379)
                        value_380 = _Cell(True)
                        _stmt_stack[-1].append(value_380)
                        value_381 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_39_1a52f8e818(state, value_379, value_380)
                        _stmt_stack[-1].append(value_381)
                        local_t2p_l69897_d289a64d1e_381 = value_381
                        _roots.scopes[-1].append(local_t2p_l69897_d289a64d1e_381)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_383 = local_t2p_l69897_d289a64d1e_381
                        value_384 = _storage._copy_722c8d56560652(value_383, False)
                        _stmt_stack[-1].append(value_384)
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        value_386 = "error"
                        value_387 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_386,))
                        _stmt_stack[-1].append(value_387)
                        value_388 = _Cell(value_387)
                        _stmt_stack[-1].append(value_388)
                        value_389 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_385, value_388)
                        _stmt_stack[-1].append(value_389)
                        local_t2p_l69898_12436ccaf5_389 = value_389
                        _roots.scopes[-1].append(local_t2p_l69898_12436ccaf5_389)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_391 = local_t2p_l69897_d289a64d1e_381
                        value_392 = _storage._copy_722c8d56560652(value_391, False)
                        _stmt_stack[-1].append(value_392)
                        value_393 = _Cell(value_392)
                        _stmt_stack[-1].append(value_393)
                        value_394 = local_t2p_l69898_12436ccaf5_389
                        value_395 = _storage._copy_722c8d56560652(value_394, False)
                        _stmt_stack[-1].append(value_395)
                        value_396 = _Cell(value_395)
                        _stmt_stack[-1].append(value_396)
                        value_397 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_393, value_396)
                        _stmt_stack[-1].append(value_397)
                        local_t2p_l69899_7296e57bf1_397 = value_397
                        _roots.scopes[-1].append(local_t2p_l69899_7296e57bf1_397)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_399 = local_t2p_l69899_7296e57bf1_397
                    value_400 = _storage._copy_722c8d56560652(value_399, False)
                    _stmt_stack[-1].append(value_400)
                    value_401 = _Cell(value_400)
                    _stmt_stack[-1].append(value_401)
                    value_402 = local_t2p_l69897_d289a64d1e_381
                    value_403 = _storage._copy_722c8d56560652(value_402, False)
                    _stmt_stack[-1].append(value_403)
                    value_404 = _Cell(value_403)
                    _stmt_stack[-1].append(value_404)
                    value_405 = local_t2p_l69898_12436ccaf5_389
                    value_406 = _storage._copy_722c8d56560652(value_405, False)
                    _stmt_stack[-1].append(value_406)
                    value_407 = _Cell(value_406)
                    _stmt_stack[-1].append(value_407)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_408 = local_t2p_l69880_772a757630_8.get()
                            _stmt_stack[-1].append(value_408)
                            value_409 = _Cell(value_408)
                            _stmt_stack[-1].append(value_409)
                            value_410 = _Cell("error")
                            _stmt_stack[-1].append(value_410)
                            value_411 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_409, value_410)
                            _stmt_stack[-1].append(value_411)
                            value_412 = _Cell(value_411)
                            _stmt_stack[-1].append(value_412)
                            value_413 = _roots.keep(_Vector([value_412], 1))
                            local_t2p_l69900_82af6e132c_413 = _roots.bind(_Cell(value_413))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_415 = _roots.keep(local_t2p_l69900_82af6e132c_413)
                        value_416 = value_415
                    value_417 = _Cell(value_416)
                    _stmt_stack[-1].append(value_417)
                    value_418 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_401, value_404, value_407, value_417)
                    _stmt_stack[-1].append(value_418)
                    value_419 = value_418
            except (_Return, _Thrown) as _stmt_error:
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
                value_420 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_420)
                return value_420
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_40d85676dee7ae0556_327ae5c872 = False
def fn____npm_cache_packages_40d85676dee7ae0556_327ae5c872(state, local_t2p_l70184_c4b014f02f_0, local_t2p_l70185_3f40b9bd80_1, local_t2p_l70186_a279517600_2, local_t2p_l70187_d897a519c1_3, local_t2p_l70188_ea13532ef4_4, local_t2p_l70189_e769aefac2_5):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_327ae5c872"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_327ae5c872, unit_51fda80c043a, unit_cd40dbf1a1a1
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_327ae5c872:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_6 as unit_cd40dbf1a1a1
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_327ae5c872 = True
    with state._heap.frame(state, (local_t2p_l70184_c4b014f02f_0, local_t2p_l70185_3f40b9bd80_1, local_t2p_l70186_a279517600_2, local_t2p_l70187_d897a519c1_3, local_t2p_l70188_ea13532ef4_4, local_t2p_l70189_e769aefac2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l70184_c4b014f02f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l70185_3f40b9bd80_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l70189_e769aefac2_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l70186_a279517600_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l70187_d897a519c1_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _storage._copy_722c8d56560652(value_16, False)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l70188_ea13532ef4_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _storage._copy_722c8d56560652(value_19, False)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l70189_e769aefac2_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l70189_e769aefac2_5.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(1.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l70189_e769aefac2_5.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(2.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_cd40dbf1a1a1.fn____npm_cache_packages_40d85676dee7ae0556_2e40949366(state, value_8, value_10, value_12, value_15, value_18, value_21, value_26, value_31, value_36)
                _stmt_stack[-1].append(value_37)
                _roots.operands[0].append(value_37)
                return value_37
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_40d85676dee7ae0556_910dbe9b46 = False
def fn____npm_cache_packages_40d85676dee7ae0556_910dbe9b46(state, local_t2p_l70195_3edb611e21_0, local_t2p_l70196_066a6cc47b_1, local_t2p_l70197_0bfc9d7769_2, local_t2p_l70198_ef64e3147d_3):
    "Generated function: fn____npm_cache_packages_40d85676dee7ae0556_910dbe9b46"
    global _linked_fn____npm_cache_packages_40d85676dee7ae0556_910dbe9b46, unit_3a0f796b655e
    if not _linked_fn____npm_cache_packages_40d85676dee7ae0556_910dbe9b46:
        from pcc_npm_react.units.cjs.react_production_daf320c6f0.functions import part_1 as unit_3a0f796b655e
        _linked_fn____npm_cache_packages_40d85676dee7ae0556_910dbe9b46 = True
    with state._heap.frame(state, (local_t2p_l70195_3edb611e21_0, local_t2p_l70196_066a6cc47b_1, local_t2p_l70197_0bfc9d7769_2, local_t2p_l70198_ef64e3147d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l70198_ef64e3147d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l70195_3edb611e21_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _storage._copy_722c8d56560652(value_7, False)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l70196_066a6cc47b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _storage._copy_722c8d56560652(value_10, False)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l70197_0bfc9d7769_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _storage._copy_722c8d56560652(value_13, False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_3a0f796b655e.fn____npm_cache_packages_40d85676dee7ae0556_563f762255(state, value_6, value_9, value_12, value_15)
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
